---
name: logging
description: Use this skill when the user asks to add structured logging, configure Logback, add logstash-logback-encoder, or set up JSON/line logging to a Spring Boot service in the WIOM platform.
version: 1.0.0
---

## CRITICAL RULES — Read Before Generating

1. **Use `logback-spring.xml`, not `logback.xml`** — Spring Boot uses `logback-spring.xml` for profile-aware configuration. If `logback.xml` exists alongside it, delete it.
2. **Copy the `logback-spring.xml` content exactly** — do not add, remove, or reorder providers. The `<mdc/>` double-entry (one with `fieldName`, one without) is intentional and must not be deduplicated.
3. **`logstash-logback-encoder` version must be `8.0`** — other versions may have incompatible provider APIs with Spring Boot 4.x.
4. **Staging and prod profiles use `JSON_CONSOLE_APPENDER`; local and dev use `LINE_CONSOLE_APPENDER`** — the `springProfile` conditions in the template enforce this. Do not reverse them.
5. **Never remove `dd.trace_id` / `dd.span_id` from the `LINE_CONSOLE_APPENDER` pattern** — these fields are essential for correlating local logs with Datadog traces during development.

# WIOM Structured Logging Setup

Use this skill whenever adding structured JSON logging to a Spring Boot service in the WIOM platform.
Do NOT modify any existing business logic. Only make the changes described below.

---

## 1. Add dependencies to pom.xml

In the `<dependencies>` section, add:

```xml
<dependency>
    <groupId>net.logstash.logback</groupId>
    <artifactId>logstash-logback-encoder</artifactId>
    <version>8.0</version>
</dependency>
<dependency>
    <groupId>ch.qos.logback</groupId>
    <artifactId>logback-classic</artifactId>
</dependency>
```

---

## 2. Create src/main/resources/logback-spring.xml

Create the file with the following content exactly — do NOT modify it:

<!-- COPY EXACTLY — do not substitute, reorder, or omit lines -->
```xml
<?xml version="1.0" encoding="UTF-8"?>
<configuration>
    <appender name="JSON_CONSOLE_APPENDER" class="ch.qos.logback.core.ConsoleAppender">
        <encoder class="net.logstash.logback.encoder.LoggingEventCompositeJsonEncoder">
            <providers>
                <timestamp>
                    <fieldName>timestamp</fieldName>
                    <timeZone>Etc/UTC</timeZone>
                    <pattern>yyyy-MM-dd'T'HH:mm:ss.SSSX</pattern>
                </timestamp>
                <callerData>
                    <classFieldName>class</classFieldName>
                    <methodFieldName>method</methodFieldName>
                    <fileFieldName>file</fileFieldName>
                    <lineFieldName>line</lineFieldName>
                </callerData>
                <loggerName>
                    <fieldName>logger</fieldName>
                </loggerName>
                <threadName>
                    <fieldName>thread</fieldName>
                </threadName>
                <logLevel>
                    <fieldName>level</fieldName>
                </logLevel>
                <message/>
                <mdc>
                    <fieldName>mdc</fieldName>
                </mdc>
                <mdc/>
                <stackTrace>
                    <fieldName>exception</fieldName>
                </stackTrace>
            </providers>
        </encoder>
    </appender>

    <appender name="LINE_CONSOLE_APPENDER" class="ch.qos.logback.core.ConsoleAppender">
        <layout class="ch.qos.logback.classic.PatternLayout">
            <Pattern>
                %d{yyyy-MM-dd HH:mm:ss} %-5p %c{1} %L [%M] - %m%n dd.trace_id: %X{dd.trace_id} dd.span_id:
                %X{dd.span_id}
            </Pattern>
        </layout>
    </appender>

    <springProfile name="!local &amp; !dev">
        <root level="INFO" additivity="false">
            <appender-ref ref="JSON_CONSOLE_APPENDER"/>
        </root>
    </springProfile>
    <springProfile name="local | dev">
        <root level="INFO" additivity="false">
            <appender-ref ref="LINE_CONSOLE_APPENDER"/>
        </root>
    </springProfile>
</configuration>
```

- Staging and prod profiles emit **structured JSON** via `LoggingEventCompositeJsonEncoder` — consumed by Datadog/ELK.
- The `local` and `dev` profiles emit **human-readable lines** including `dd.trace_id` and `dd.span_id` for local and developer debugging.

---

## 3. Remove conflicting logging config (if present)

- If `src/main/resources/logback.xml` exists, **delete it** — Spring Boot uses `logback-spring.xml` for profile-aware config.
- If `application.yml` contains a `logging.config` key pointing elsewhere, remove that key.

---

## Verification Checklist

After making all changes, verify:

- [BLOCKER] `src/main/resources/logback-spring.xml` exists — not `logback.xml`. If `logback.xml` exists, delete it.
- [BLOCKER] `logstash-logback-encoder` version is exactly `8.0` — other versions have incompatible API changes.
- [BLOCKER] `springProfile` conditions are correct: staging/prod use `JSON_CONSOLE_APPENDER`; local/dev use `LINE_CONSOLE_APPENDER`. Reversing them causes prod logs to be human-readable text instead of structured JSON.
- [ ] `pom.xml` has `logstash-logback-encoder` version `8.0`
- [ ] `pom.xml` has `logback-classic`
- [ ] `src/main/resources/logback-spring.xml` exists with the exact content above
- [ ] No `logback.xml` exists alongside `logback-spring.xml`
- [ ] `mvn compile` passes
- [ ] Running with `-Dspring.profiles.active=local` or `-Dspring.profiles.active=dev` produces line-format output
- [ ] Running with staging or prod profile produces JSON output

---

## Platform Notes

- **Datadog tracing**: `dd.trace_id` and `dd.span_id` are MDC keys injected by the Datadog Java agent. They appear in both appenders automatically when the agent is attached — no extra code needed.
- **callerData**: Enables `class`, `method`, `file`, and `line` fields in JSON logs. This has a small performance cost; it is intentional for this platform.
- **MDC fields**: The `<mdc/>` provider (without `fieldName`) flattens all MDC entries as top-level JSON fields in addition to the nested `mdc` object — both are intentional for query flexibility.
