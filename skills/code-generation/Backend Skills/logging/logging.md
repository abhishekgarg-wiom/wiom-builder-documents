---
name: logging1
description: Implement enterprise logging with distributed correlation tracking, PII-safe business data masking, AOP performance monitoring, and structured Logback configuration with separate audit/security/performance streams
---

# Logging Skill

Use this skill when setting up enterprise logging: correlation context, safe business data logging, performance monitoring, and Logback structured configuration.

## Java Logging Patterns

```java
// ============================================================================
// Correlation Context Management
// ============================================================================

/**
 * Correlation ID management for distributed tracing across microservices
 */
@Component
public class CorrelationContextManager {

    private static final Logger log = LoggerFactory.getLogger(CorrelationContextManager.class);
    private static final String CORRELATION_ID_KEY = "correlationId";
    private static final String USER_ID_KEY = "userId";
    private static final String TRACE_ID_KEY = "traceId";
    private static final String SERVICE_NAME_KEY = "serviceName";

    @Value("${spring.application.name:unknown-service}")
    private String serviceName;

    /**
     * Initialize correlation context for incoming requests
     */
    public void initializeContext(String correlationId, String userId) {
        MDC.put(CORRELATION_ID_KEY, correlationId != null ? correlationId : UUID.randomUUID().toString());
        MDC.put(SERVICE_NAME_KEY, serviceName);
        if (userId != null) {
            MDC.put(USER_ID_KEY, maskUserId(userId));
        }

        String traceId = generateTraceId();
        MDC.put(TRACE_ID_KEY, traceId);

        log.debug("LOG_CORRELATION_CONTEXT_INITIALIZED: correlationId={} traceId={}",
                 getCorrelationId(), traceId);
    }

    /**
     * Clear correlation context at end of request
     */
    public void clearContext() {
        String correlationId = getCorrelationId();
        log.debug("LOG_CORRELATION_CONTEXT_CLEARED: correlationId={}", correlationId);
        MDC.clear();
    }

    public String getCorrelationId() {
        return MDC.get(CORRELATION_ID_KEY);
    }

    public String getTraceId() {
        return MDC.get(TRACE_ID_KEY);
    }

    /**
     * Execute operation with correlation context
     */
    public <T> T executeWithContext(String correlationId, String userId, Supplier<T> operation) {
        try {
            initializeContext(correlationId, userId);
            return operation.get();
        } finally {
            clearContext();
        }
    }

    private String generateTraceId() {
        return serviceName + "-" + System.currentTimeMillis() + "-" +
               Integer.toHexString(ThreadLocalRandom.current().nextInt());
    }

    private String maskUserId(String userId) {
        if (userId == null || userId.length() <= 4) {
            return "***";
        }
        return userId.substring(0, 2) + "***" + userId.substring(userId.length() - 2);
    }
}

/**
 * Servlet filter for HTTP request correlation context
 */
@Component
public class CorrelationFilter implements Filter {

    private static final String CORRELATION_ID_HEADER = "X-Correlation-ID";
    private static final String USER_ID_HEADER = "X-User-ID";

    private final CorrelationContextManager correlationManager;

    public CorrelationFilter(CorrelationContextManager correlationManager) {
        this.correlationManager = correlationManager;
    }

    @Override
    public void doFilter(ServletRequest request, ServletResponse response, FilterChain chain)
            throws IOException, ServletException {

        HttpServletRequest httpRequest = (HttpServletRequest) request;
        HttpServletResponse httpResponse = (HttpServletResponse) response;

        String correlationId = httpRequest.getHeader(CORRELATION_ID_HEADER);
        String userId = httpRequest.getHeader(USER_ID_HEADER);

        try {
            correlationManager.initializeContext(correlationId, userId);
            httpResponse.setHeader(CORRELATION_ID_HEADER, correlationManager.getCorrelationId());
            chain.doFilter(request, response);
        } finally {
            correlationManager.clearContext();
        }
    }
}

// ============================================================================
// Safe Business Data Logging
// ============================================================================

/**
 * Safe logging utility for business data with PII protection
 */
@Component
public class SafeBusinessLogger {

    private static final Logger log = LoggerFactory.getLogger(SafeBusinessLogger.class);
    private static final Set<String> SENSITIVE_FIELDS = Set.of(
        "password", "ssn", "creditCard", "bankAccount", "email", "phone"
    );

    /**
     * Log business operation with safe data masking
     */
    public void logBusinessOperation(String operation, String entityType, String entityId,
                                   Map<String, Object> businessData) {
        Map<String, Object> safeData = maskSensitiveData(businessData);

        log.info("LOG_BUSINESS_OPERATION: operation={} entityType={} entityId={} data={} correlationId={}",
                operation, entityType, entityId, safeData, getCurrentCorrelationId());
    }

    /**
     * Log state transition with before/after states
     */
    public void logStateTransition(String entityType, String entityId,
                                 String fromState, String toState, String reason) {
        log.info("LOG_STATE_TRANSITION: entityType={} entityId={} fromState={} toState={} reason={} correlationId={}",
                entityType, entityId, fromState, toState, reason, getCurrentCorrelationId());
    }

    /**
     * Log audit trail for compliance
     */
    public void logAuditTrail(String action, String entityType, String entityId,
                            String userId, Map<String, Object> changes) {
        Map<String, Object> safeChanges = maskSensitiveData(changes);

        log.info("LOG_AUDIT_TRAIL: action={} entityType={} entityId={} userId={} changes={} timestamp={} correlationId={}",
                action, entityType, entityId, maskUserId(userId), safeChanges, Instant.now(), getCurrentCorrelationId());
    }

    /**
     * Log user action for security monitoring
     */
    public void logUserAction(String action, String userId, String resource,
                            String outcome, Map<String, Object> metadata) {
        Map<String, Object> safeMetadata = maskSensitiveData(metadata);

        log.info("LOG_USER_ACTION: action={} userId={} resource={} outcome={} metadata={} correlationId={}",
                action, maskUserId(userId), resource, outcome, safeMetadata, getCurrentCorrelationId());
    }

    /**
     * Mask sensitive data fields
     */
    public Map<String, Object> maskSensitiveData(Map<String, Object> data) {
        if (data == null) return null;

        Map<String, Object> masked = new HashMap<>();
        for (Map.Entry<String, Object> entry : data.entrySet()) {
            String key = entry.getKey().toLowerCase();
            Object value = entry.getValue();

            if (SENSITIVE_FIELDS.contains(key) || containsSensitiveKeyword(key)) {
                masked.put(entry.getKey(), maskValue(value));
            } else {
                masked.put(entry.getKey(), value);
            }
        }
        return masked;
    }

    private boolean containsSensitiveKeyword(String key) {
        return SENSITIVE_FIELDS.stream().anyMatch(key::contains);
    }

    private Object maskValue(Object value) {
        if (value == null) return null;
        if (value instanceof String) {
            String str = (String) value;
            if (str.length() <= 4) return "***";
            return str.substring(0, 2) + "***" + str.substring(str.length() - 2);
        }
        return "***";
    }

    private String maskUserId(String userId) {
        if (userId == null || userId.length() <= 4) return "***";
        return userId.substring(0, 2) + "***" + userId.substring(userId.length() - 2);
    }

    private String getCurrentCorrelationId() {
        return MDC.get("correlationId");
    }
}

// ============================================================================
// Performance Logging
// ============================================================================

/**
 * Performance logging with method timing and database query monitoring
 */
@Component
@Aspect
public class PerformanceLogger {

    private static final Logger log = LoggerFactory.getLogger(PerformanceLogger.class);

    /**
     * Log method execution time for annotated methods
     */
    @Around("@annotation(timed)")
    public Object logExecutionTime(ProceedingJoinPoint joinPoint, Timed timed) throws Throwable {
        String methodName = joinPoint.getSignature().getName();
        String className = joinPoint.getTarget().getClass().getSimpleName();

        long startTime = System.currentTimeMillis();
        String correlationId = MDC.get("correlationId");

        try {
            log.debug("LOG_METHOD_START: class={} method={} correlationId={}",
                     className, methodName, correlationId);

            Object result = joinPoint.proceed();

            long executionTime = System.currentTimeMillis() - startTime;

            if (executionTime > timed.warnThresholdMs()) {
                log.warn("LOG_METHOD_SLOW: class={} method={} executionTimeMs={} thresholdMs={} correlationId={}",
                        className, methodName, executionTime, timed.warnThresholdMs(), correlationId);
            } else {
                log.info("LOG_METHOD_COMPLETED: class={} method={} executionTimeMs={} correlationId={}",
                        className, methodName, executionTime, correlationId);
            }

            return result;

        } catch (Throwable ex) {
            long executionTime = System.currentTimeMillis() - startTime;
            log.error("LOG_METHOD_ERROR: class={} method={} executionTimeMs={} error={} correlationId={}",
                     className, methodName, executionTime, ex.getMessage(), correlationId, ex);
            throw ex;
        }
    }

    /**
     * Log database query performance
     */
    public void logDatabaseQuery(String query, long executionTimeMs, int resultCount) {
        String correlationId = MDC.get("correlationId");

        if (executionTimeMs > 1000) {
            log.warn("LOG_DATABASE_SLOW_QUERY: query={} executionTimeMs={} resultCount={} correlationId={}",
                    maskQuery(query), executionTimeMs, resultCount, correlationId);
        } else {
            log.debug("LOG_DATABASE_QUERY: query={} executionTimeMs={} resultCount={} correlationId={}",
                     maskQuery(query), executionTimeMs, resultCount, correlationId);
        }
    }

    /**
     * Log external service call performance
     */
    public void logExternalServiceCall(String serviceName, String endpoint,
                                     long executionTimeMs, int httpStatus) {
        String correlationId = MDC.get("correlationId");

        if (httpStatus >= 400) {
            log.error("LOG_EXTERNAL_SERVICE_ERROR: service={} endpoint={} httpStatus={} executionTimeMs={} correlationId={}",
                     serviceName, endpoint, httpStatus, executionTimeMs, correlationId);
        } else if (executionTimeMs > 5000) {
            log.warn("LOG_EXTERNAL_SERVICE_SLOW: service={} endpoint={} executionTimeMs={} httpStatus={} correlationId={}",
                    serviceName, endpoint, executionTimeMs, httpStatus, correlationId);
        } else {
            log.info("LOG_EXTERNAL_SERVICE_CALL: service={} endpoint={} executionTimeMs={} httpStatus={} correlationId={}",
                    serviceName, endpoint, executionTimeMs, httpStatus, correlationId);
        }
    }

    private String maskQuery(String query) {
        return query.replaceAll("'[^']*'", "'***'")
                   .replaceAll("\"[^\"]*\"", "\"***\"")
                   .replaceAll("VALUES\\s*\\([^)]+\\)", "VALUES (***)")
                   .trim();
    }
}

/**
 * Custom annotation for method timing
 */
@Target(ElementType.METHOD)
@Retention(RetentionPolicy.RUNTIME)
public @interface Timed {
    long warnThresholdMs() default 1000;
}

// ============================================================================
// Error Context Logging
// ============================================================================

/**
 * Enhanced error logging with business context
 */
@Component
public class ErrorContextLogger {

    private static final Logger log = LoggerFactory.getLogger(ErrorContextLogger.class);

    /**
     * Log error with full business context
     */
    public void logErrorWithContext(String operation, Exception error, Map<String, Object> businessContext) {
        String correlationId = MDC.get("correlationId");
        String errorId = UUID.randomUUID().toString();

        Map<String, Object> errorContext = new HashMap<>();
        errorContext.put("errorId", errorId);
        errorContext.put("operation", operation);
        errorContext.put("errorType", error.getClass().getSimpleName());
        errorContext.put("errorMessage", error.getMessage());
        errorContext.put("correlationId", correlationId);
        errorContext.put("timestamp", Instant.now());
        errorContext.put("serviceName", MDC.get("serviceName"));
        errorContext.put("traceId", MDC.get("traceId"));

        if (businessContext != null) {
            SafeBusinessLogger safeLogger = new SafeBusinessLogger();
            errorContext.put("businessContext", safeLogger.maskSensitiveData(businessContext));
        }

        log.error("LOG_ERROR_WITH_CONTEXT: context={}", errorContext, error);

        if (isCriticalError(error)) {
            logCriticalErrorAlert(errorId, operation, error, correlationId);
        }
    }

    /**
     * Log validation error with field details
     */
    public void logValidationError(String operation, List<FieldError> fieldErrors, Object invalidObject) {
        String correlationId = MDC.get("correlationId");

        Map<String, Object> validationContext = new HashMap<>();
        validationContext.put("operation", operation);
        validationContext.put("correlationId", correlationId);
        validationContext.put("objectType", invalidObject.getClass().getSimpleName());
        validationContext.put("fieldErrors", fieldErrors.stream()
            .collect(Collectors.toMap(FieldError::getField, FieldError::getDefaultMessage)));

        log.warn("LOG_VALIDATION_ERROR: context={}", validationContext);
    }

    /**
     * Log integration error with retry context
     */
    public void logIntegrationError(String integration, String operation, Exception error,
                                  int attemptNumber, int maxAttempts) {
        String correlationId = MDC.get("correlationId");

        Map<String, Object> integrationContext = new HashMap<>();
        integrationContext.put("integration", integration);
        integrationContext.put("operation", operation);
        integrationContext.put("attemptNumber", attemptNumber);
        integrationContext.put("maxAttempts", maxAttempts);
        integrationContext.put("willRetry", attemptNumber < maxAttempts);
        integrationContext.put("correlationId", correlationId);

        log.error("LOG_INTEGRATION_ERROR: context={}", integrationContext, error);
    }

    private boolean isCriticalError(Exception error) {
        return error instanceof OutOfMemoryError ||
               error instanceof SecurityException ||
               error instanceof DataIntegrityViolationException ||
               (error.getMessage() != null && error.getMessage().contains("CRITICAL"));
    }

    private void logCriticalErrorAlert(String errorId, String operation, Exception error, String correlationId) {
        Map<String, Object> alert = new HashMap<>();
        alert.put("alertType", "CRITICAL_ERROR");
        alert.put("errorId", errorId);
        alert.put("operation", operation);
        alert.put("errorType", error.getClass().getSimpleName());
        alert.put("correlationId", correlationId);
        alert.put("serviceName", MDC.get("serviceName"));
        alert.put("timestamp", Instant.now());

        log.error("LOG_CRITICAL_ERROR_ALERT: alert={}", alert);
    }
}
```

## Logback Structured Configuration

```xml
<!-- structured-logging-config.xml — Production-ready Logback configuration -->
<configuration>

    <springProfile name="local,dev">
        <property name="LOG_LEVEL" value="DEBUG"/>
        <property name="LOG_FORMAT" value="CONSOLE"/>
        <property name="LOG_FILE_ENABLED" value="false"/>
    </springProfile>

    <springProfile name="staging,prod">
        <property name="LOG_LEVEL" value="INFO"/>
        <property name="LOG_FORMAT" value="JSON"/>
        <property name="LOG_FILE_ENABLED" value="true"/>
    </springProfile>

    <property name="LOG_FILE_PATH" value="${LOG_PATH:-./logs}"/>
    <property name="SERVICE_NAME" value="${spring.application.name:-unknown-service}"/>
    <property name="MAX_FILE_SIZE" value="100MB"/>
    <property name="MAX_HISTORY" value="30"/>

    <!-- Console Appender (Development) -->
    <appender name="CONSOLE" class="ch.qos.logback.core.ConsoleAppender">
        <filter class="ch.qos.logback.classic.filter.ThresholdFilter">
            <level>DEBUG</level>
        </filter>
        <encoder>
            <pattern>
                %d{yyyy-MM-dd HH:mm:ss.SSS} [%thread] %-5level [%X{correlationId:-NO_CORRELATION}] [%X{userId:-NO_USER}] %logger{36} - %msg%n
            </pattern>
        </encoder>
    </appender>

    <!-- JSON File Appender (Production) — 30d retention, 10GB cap -->
    <appender name="JSON_FILE" class="ch.qos.logback.core.rolling.RollingFileAppender">
        <file>${LOG_FILE_PATH}/${SERVICE_NAME}.json</file>
        <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
            <fileNamePattern>${LOG_FILE_PATH}/${SERVICE_NAME}.%d{yyyy-MM-dd}.%i.json.gz</fileNamePattern>
            <maxFileSize>${MAX_FILE_SIZE}</maxFileSize>
            <maxHistory>${MAX_HISTORY}</maxHistory>
            <totalSizeCap>10GB</totalSizeCap>
        </rollingPolicy>
        <encoder class="net.logstash.logback.encoder.LoggingEventCompositeJsonEncoder">
            <providers>
                <timestamp><timeZone>UTC</timeZone><pattern>yyyy-MM-dd'T'HH:mm:ss.SSS'Z'</pattern></timestamp>
                <version/><logLevel/><logger/><message/><mdc/><arguments/><stackTrace/>
                <pattern>
                    <pattern>
                        {
                        "service": "${SERVICE_NAME}",
                        "environment": "${ENVIRONMENT:-unknown}",
                        "correlationId": "%X{correlationId:-NO_CORRELATION}",
                        "traceId": "%X{traceId:-NO_TRACE}",
                        "userId": "%X{userId:-NO_USER}",
                        "thread": "%thread"
                        }
                    </pattern>
                </pattern>
            </providers>
        </encoder>
    </appender>

    <!-- Audit Log — 90d retention, 50GB cap — filters LOG_AUDIT_TRAIL and LOG_BUSINESS_OPERATION -->
    <appender name="AUDIT_FILE" class="ch.qos.logback.core.rolling.RollingFileAppender">
        <file>${LOG_FILE_PATH}/${SERVICE_NAME}-audit.json</file>
        <filter class="ch.qos.logback.core.filter.EvaluatorFilter">
            <evaluator class="ch.qos.logback.classic.boolex.GEventEvaluator">
                <expression>return message.contains("LOG_AUDIT_TRAIL") || message.contains("LOG_BUSINESS_OPERATION")</expression>
            </evaluator>
            <OnMismatch>DENY</OnMismatch>
            <OnMatch>ACCEPT</OnMatch>
        </filter>
        <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
            <fileNamePattern>${LOG_FILE_PATH}/${SERVICE_NAME}-audit.%d{yyyy-MM-dd}.%i.json.gz</fileNamePattern>
            <maxHistory>90</maxHistory>
            <totalSizeCap>50GB</totalSizeCap>
        </rollingPolicy>
        <encoder class="net.logstash.logback.encoder.LoggingEventCompositeJsonEncoder">
            <providers>
                <timestamp><timeZone>UTC</timeZone></timestamp>
                <pattern>
                    <pattern>{"logType": "AUDIT", "service": "${SERVICE_NAME}", "correlationId": "%X{correlationId}", "userId": "%X{userId}", "message": "%message"}</pattern>
                </pattern>
            </providers>
        </encoder>
    </appender>

    <!-- Security Log — 180d retention, 100GB cap — filters LOG_USER_ACTION, SECURITY, AUTHENTICATION -->
    <appender name="SECURITY_FILE" class="ch.qos.logback.core.rolling.RollingFileAppender">
        <file>${LOG_FILE_PATH}/${SERVICE_NAME}-security.json</file>
        <filter class="ch.qos.logback.core.filter.EvaluatorFilter">
            <evaluator class="ch.qos.logback.classic.boolex.GEventEvaluator">
                <expression>return message.contains("LOG_USER_ACTION") || message.contains("SECURITY") || message.contains("AUTHENTICATION")</expression>
            </evaluator>
            <OnMismatch>DENY</OnMismatch>
            <OnMatch>ACCEPT</OnMatch>
        </filter>
        <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
            <fileNamePattern>${LOG_FILE_PATH}/${SERVICE_NAME}-security.%d{yyyy-MM-dd}.%i.json.gz</fileNamePattern>
            <maxHistory>180</maxHistory>
            <totalSizeCap>100GB</totalSizeCap>
        </rollingPolicy>
        <encoder class="net.logstash.logback.encoder.LoggingEventCompositeJsonEncoder">
            <providers>
                <timestamp><timeZone>UTC</timeZone></timestamp>
                <pattern>
                    <pattern>{"logType": "SECURITY", "service": "${SERVICE_NAME}", "correlationId": "%X{correlationId}", "userId": "%X{userId}", "sourceIP": "%X{sourceIP}", "userAgent": "%X{userAgent}", "message": "%message"}</pattern>
                </pattern>
            </providers>
        </encoder>
    </appender>

    <!-- Performance Log — 30d retention, 20GB cap — filters LOG_METHOD_, LOG_DATABASE_, LOG_EXTERNAL_SERVICE_ -->
    <appender name="PERFORMANCE_FILE" class="ch.qos.logback.core.rolling.RollingFileAppender">
        <file>${LOG_FILE_PATH}/${SERVICE_NAME}-performance.json</file>
        <filter class="ch.qos.logback.core.filter.EvaluatorFilter">
            <evaluator class="ch.qos.logback.classic.boolex.GEventEvaluator">
                <expression>return message.contains("LOG_METHOD_") || message.contains("LOG_DATABASE_") || message.contains("LOG_EXTERNAL_SERVICE_")</expression>
            </evaluator>
            <OnMismatch>DENY</OnMismatch>
            <OnMatch>ACCEPT</OnMatch>
        </filter>
        <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
            <fileNamePattern>${LOG_FILE_PATH}/${SERVICE_NAME}-performance.%d{yyyy-MM-dd}.%i.json.gz</fileNamePattern>
            <maxHistory>${MAX_HISTORY}</maxHistory>
            <totalSizeCap>20GB</totalSizeCap>
        </rollingPolicy>
        <encoder class="net.logstash.logback.encoder.LoggingEventCompositeJsonEncoder">
            <providers>
                <timestamp><timeZone>UTC</timeZone></timestamp>
                <pattern>
                    <pattern>{"logType": "PERFORMANCE", "service": "${SERVICE_NAME}", "correlationId": "%X{correlationId}", "message": "%message"}</pattern>
                </pattern>
            </providers>
        </encoder>
    </appender>

    <!-- Error Log — 60d retention, 30GB cap — ThresholdFilter ERROR -->
    <appender name="ERROR_FILE" class="ch.qos.logback.core.rolling.RollingFileAppender">
        <file>${LOG_FILE_PATH}/${SERVICE_NAME}-errors.json</file>
        <filter class="ch.qos.logback.classic.filter.ThresholdFilter">
            <level>ERROR</level>
        </filter>
        <rollingPolicy class="ch.qos.logback.core.rolling.TimeBasedRollingPolicy">
            <fileNamePattern>${LOG_FILE_PATH}/${SERVICE_NAME}-errors.%d{yyyy-MM-dd}.%i.json.gz</fileNamePattern>
            <maxHistory>60</maxHistory>
            <totalSizeCap>30GB</totalSizeCap>
        </rollingPolicy>
        <encoder class="net.logstash.logback.encoder.LoggingEventCompositeJsonEncoder">
            <providers>
                <timestamp><timeZone>UTC</timeZone></timestamp>
                <logLevel/><logger/><message/><stackTrace/><mdc/>
                <pattern>
                    <pattern>{"logType": "ERROR", "service": "${SERVICE_NAME}", "environment": "${ENVIRONMENT:-unknown}", "correlationId": "%X{correlationId}", "traceId": "%X{traceId}", "alertLevel": "HIGH"}</pattern>
                </pattern>
            </providers>
        </encoder>
    </appender>

    <!-- Async wrappers for high throughput -->
    <appender name="ASYNC_JSON" class="ch.qos.logback.classic.AsyncAppender">
        <queueSize>1024</queueSize>
        <discardingThreshold>0</discardingThreshold>
        <includeCallerData>false</includeCallerData>
        <appender-ref ref="JSON_FILE"/>
    </appender>

    <appender name="ASYNC_AUDIT" class="ch.qos.logback.classic.AsyncAppender">
        <queueSize>512</queueSize>
        <discardingThreshold>0</discardingThreshold>
        <includeCallerData>false</includeCallerData>
        <appender-ref ref="AUDIT_FILE"/>
    </appender>

    <appender name="ASYNC_SECURITY" class="ch.qos.logback.classic.AsyncAppender">
        <queueSize>512</queueSize>
        <discardingThreshold>0</discardingThreshold>
        <includeCallerData>false</includeCallerData>
        <appender-ref ref="SECURITY_FILE"/>
    </appender>

    <appender name="ASYNC_PERFORMANCE" class="ch.qos.logback.classic.AsyncAppender">
        <queueSize>256</queueSize>
        <discardingThreshold>20</discardingThreshold>
        <includeCallerData>false</includeCallerData>
        <appender-ref ref="PERFORMANCE_FILE"/>
    </appender>

    <!-- Logger Configurations -->
    <logger name="com.example" level="${LOG_LEVEL}" additivity="false">
        <springProfile name="local,dev">
            <appender-ref ref="CONSOLE"/>
        </springProfile>
        <springProfile name="staging,prod">
            <appender-ref ref="ASYNC_JSON"/>
            <appender-ref ref="ASYNC_AUDIT"/>
            <appender-ref ref="ASYNC_SECURITY"/>
            <appender-ref ref="ASYNC_PERFORMANCE"/>
            <appender-ref ref="ERROR_FILE"/>
        </springProfile>
    </logger>

    <logger name="org.springframework" level="WARN"/>
    <logger name="org.springframework.web" level="INFO"/>
    <logger name="org.springframework.security" level="INFO"/>
    <logger name="org.hibernate.SQL" level="DEBUG"/>
    <logger name="com.zaxxer.hikari" level="INFO"/>
    <logger name="org.flywaydb" level="INFO"/>

    <root level="INFO">
        <springProfile name="local,dev">
            <appender-ref ref="CONSOLE"/>
        </springProfile>
        <springProfile name="staging,prod">
            <appender-ref ref="ASYNC_JSON"/>
            <appender-ref ref="ERROR_FILE"/>
        </springProfile>
    </root>

</configuration>
```

## Usage Scenarios

**Distributed request tracing**:
```java
correlationManager.executeWithContext(correlationId, userId, () -> {
    businessService.processOrder(orderId);
    paymentService.processPayment(paymentId);
    return inventoryService.reserveItems(items);
});
// All logs share the same correlationId
```

**PII-safe business logging**:
```java
Map<String, Object> userData = Map.of(
    "email", "user@example.com",  // Will be masked
    "action", "profile_update"    // Safe to log
);
safeLogger.logUserAction("PROFILE_UPDATE", userId, "user-profile", "SUCCESS", userData);
// Logs: email=us***@e***.com, action=profile_update
```

**Performance monitoring**:
```java
@Timed(warnThresholdMs = 500)
public OrderResult processOrder(Order order) {
    // Execution time automatically logged; slow methods trigger warnings
    return orderProcessor.process(order);
}
```

**Production error debugging**:
```java
Map<String, Object> context = Map.of(
    "orderId", orderId,
    "customerId", customerId,
    "retryAttempt", 3
);
errorLogger.logErrorWithContext("ORDER_PROCESSING", exception, context);
```

## Log Analysis Queries (Elasticsearch)

```bash
# Find all logs for a correlation ID
GET /logs/_search { "query": { "term": { "correlationId": "abc-123" } } }

# Find slow operations
GET /logs/_search { "query": { "bool": { "must": [
  { "term": { "logType": "PERFORMANCE" } },
  { "wildcard": { "message": "*LOG_DATABASE_SLOW_QUERY*" } }
]}}}

# Find security events for a user
GET /logs/_search { "query": { "bool": { "must": [
  { "term": { "logType": "SECURITY" } },
  { "term": { "userId": "user123" } }
]}}, "sort": [{ "timestamp": "desc" }]}

# Critical error alerting (last 5 minutes)
GET /logs/_search { "query": { "bool": { "must": [
  { "term": { "alertLevel": "HIGH" } },
  { "range": { "timestamp": { "gte": "now-5m" } } }
]}}}
```

## Key Principles

- **Structured `LOG_*` prefixes** — `LOG_BUSINESS_OPERATION`, `LOG_STATE_TRANSITION`, `LOG_AUDIT_TRAIL`, `LOG_USER_ACTION`, `LOG_METHOD_SLOW`, `LOG_DATABASE_SLOW_QUERY` — consistent prefix enables grep/search
- **MDC for correlation** — always populate `correlationId`, `userId`, `traceId` via `CorrelationContextManager`
- **Separate streams** — audit (90d), security (180d), performance (30d), error (60d) — different retention per compliance need
- **Async appenders** — queue sizes 256–1024; `discardingThreshold=0` for audit/security ensures no drops
- **Mask before log** — `SafeBusinessLogger.maskSensitiveData()` for all maps containing user data
- **Never log sensitive data raw** — passwords, SSNs, credit cards, email addresses must be masked
