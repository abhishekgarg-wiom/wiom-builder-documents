---
name: architecture
description: Use this skill when scaffolding or reviewing any WIOM microservice — defines the mandatory Spring Boot 4.0.5 parent, Java 21 compiler settings, and standardized Dockerfile for deployment.
version: 1.0.0
---

## CRITICAL RULES — Read Before Generating

1. **Dockerfile MUST be two-stage** — a `FROM maven:3.9-eclipse-temurin-21 AS build` stage followed by a `FROM amazoncorretto:21.0.2-alpine3.19` runtime stage. A single-stage build is always wrong.
2. **Runtime image MUST be `amazoncorretto:21.0.2-alpine3.19`** — no other base image is permitted. `eclipse-temurin`, `openjdk`, `amazoncorretto:21-alpine`, or any variant without the exact tag `21.0.2-alpine3.19` will be rejected.
3. **Datadog agent MUST be included** — the line `ADD https://dtdg.co/latest-java-tracer dd-java-agent.jar` and the `-javaagent:/app/dd-java-agent.jar` flag in ENTRYPOINT are mandatory in every Dockerfile. Omitting them silently disables all production observability.
4. **JAR copy MUST use wildcard** — `COPY --from=build /app/target/*.jar app.jar`. Never hardcode the JAR name (e.g., `csp-compensation-service-0.0.1-SNAPSHOT.jar`).
5. **ENVIRONMENT build arg MUST be present** — `ARG ENVIRONMENT` and `ENV ENVIRONMENT=$ENVIRONMENT` are required so the correct Spring profile is activated at runtime.

---

# Skill: Architecture Standards

## 1. Spring Boot Parent

Every WIOM microservice `pom.xml` **must** declare the following parent. No other Spring Boot version is permitted.

```xml
<parent>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-parent</artifactId>
    <version>4.0.5</version>
    <relativePath/>
</parent>
```

---

## 2. Java Version

All services compile and run on **Java 21**. Set the following properties in `pom.xml`:

```xml
<properties>
    <java.version>21</java.version>
    <maven.compiler.source>21</maven.compiler.source>
    <maven.compiler.target>21</maven.compiler.target>
    <!-- Managed by Spring Boot 4.0.5 BOM — override only if needed -->
    <testcontainers.version>1.20.4</testcontainers.version>
    <!-- Spring Cloud AWS 4.0.0+ — required for Spring Boot 4.x / Spring Framework 7.x -->
    <spring-cloud-aws.version>4.0.0</spring-cloud-aws.version>
    <!-- AWS SDK v2 scheduler — not managed by Spring Boot BOM -->
    <awssdk.version>2.42.20</awssdk.version>
</properties>
```

- Use Java 21 language features freely: records, sealed interfaces, pattern matching, virtual threads.
- Do **not** set `--release` flags that target an earlier version.

---

## 2a. Service identity (`artifactId` and `spring.application.name`)

**Canonical (greenfield):** Maven `<artifactId>`, `spring.application.name`, and the **service directory name** under `services/` must all match **`csp-<name_from_os>-service`** — kebab-case, suffix **`-service`** only (no `-svc`, `-srv`, `-app`, no OS-name abbreviations). Derive `<name_from_os>` from the LOCKED OS service title. All three identifiers must be identical.

**Grandfathered / transitional:** Repositories that shipped before this rule may keep legacy identifiers until a planned rename. Treat mismatches as **documented technical debt** (team ADR, README, or platform inventory) — not as permission to invent new non-canonical names for **new** services.

---

## 3. Dockerfile

Every service ships with a `Dockerfile` at the repository root. Use the two-stage build below exactly.

### Why You Must Not Deviate

- **Build stage caches shared libs**: the `COPY shared-libs/csp-auth-service` step installs the platform auth shared library into the local Maven repo before building the service. A single-stage build skips this step and fails to resolve the dependency.
- **`amazoncorretto:21.0.2-alpine3.19` is the only org-approved JRE**: the organization's security team has approved and pinned this image for its CVE posture, size, and AWS compatibility. Any other image (eclipse-temurin, openjdk, corretto without the exact tag) fails the container image policy scan.
- **Datadog agent is mandatory for all production observability**: without `dd-java-agent.jar` attached, APM traces, distributed trace IDs, and Datadog metrics are silently absent. There is no fallback — a Dockerfile without the agent produces a service that is invisible to the on-call team.

### Negative Examples — What NOT to Do

```dockerfile
# WRONG: wrong base image — eclipse-temurin is not org-approved
FROM eclipse-temurin:21-jre-jammy

# WRONG: single-stage build — no "AS build" first stage, shared libs not installed
FROM amazoncorretto:21.0.2-alpine3.19
COPY target/my-service.jar app.jar

# WRONG: hardcoded JAR name — breaks when version changes
COPY --from=build /app/target/csp-compensation-service-0.0.1-SNAPSHOT.jar app.jar

# WRONG: Datadog agent omitted — all prod observability silently broken
ENTRYPOINT ["java", "-jar", "app.jar"]
```

<!-- COPY EXACTLY — do not substitute, reorder, or omit lines -->
```dockerfile
# Stage 1: Build the application using Maven
FROM maven:3.9-eclipse-temurin-21 AS build

# Set the working directory
WORKDIR /app

# Build context is services/ — copy shared libs and install into local Maven repo
COPY shared-libs/csp-auth-service shared-libs/csp-auth-service
RUN mvn -f shared-libs/csp-auth-service/pom.xml clean install -DskipTests -q


# Build the service
COPY {service-name}/pom.xml .
RUN mvn dependency:go-offline -q

COPY {service-name}/src ./src
RUN mvn clean package -DskipTests -q

# Stage 2: Run the application with a minimal JDK 21 runtime
FROM amazoncorretto:21.0.2-alpine3.19

# Set the working directory
WORKDIR /app

# Download the Datadog Java Agent
ADD https://dtdg.co/latest-java-tracer dd-java-agent.jar

# Copy the built JAR file from the builder stage
COPY --from=build /app/target/*.jar app.jar
ARG ACTIVE_PROFILE

# Expose the port the app runs on
EXPOSE 8080

ARG ENVIRONMENT
ENV ENVIRONMENT=$ENVIRONMENT

# Run the application with Datadog Java Agent
ENTRYPOINT ["java", \
    "-javaagent:/app/dd-java-agent.jar", \
    "-Ddd.trace.enabled=true", \
    "-Ddd.logs.injection=true", \
    "-Dspring.profiles.active=${ENVIRONMENT}", \
    "-jar", "app.jar"]
```

### Dockerfile rules

| Rule | Requirement |
|------|-------------|
| Base image (build) | `maven:3.9-eclipse-temurin-21` |
| Base image (runtime) | `amazoncorretto:21.0.2-alpine3.19` |
| Shared libs | `wiom-event-framework` must be built and installed before the service |
| Datadog agent | Always included via `ADD https://dtdg.co/latest-java-tracer dd-java-agent.jar` |
| Tests in Docker build | Skip with `-DskipTests` — tests run in CI, not image build |
| Exposed port | `8080` (standard for all WIOM services) |
| JAR location | `target/*.jar` copied to `app.jar` |
| Active profile | Passed via `ENVIRONMENT` build arg → `spring.profiles.active` |
| Service name placeholder | Replace `{service-name}` with the actual service directory name (e.g., `compensation-svc`) |

---

## 4. Mandatory Dependencies

Every WIOM microservice `pom.xml` **must** declare the following dependencies.

### Namastack Outbox

```xml
<dependency>
    <groupId>io.namastack</groupId>
    <artifactId>namastack-outbox-starter-jdbc</artifactId>
    <version>${namastack-outbox.version}</version>
</dependency>
```

Declare the version property alongside the other managed versions:

```xml
<properties>
    <namastack-outbox.version>1.3.1</namastack-outbox.version>
</properties>
```

- Version **1.3.1** is the current release, compatible with Spring Boot 4.x / Spring Framework 7.x.
- Provides the `Outbox` bean for transactional outbox scheduling (`outbox.schedule(event, partitionKey)`).
- Auto-creates the `outbox_records` table — **never** create it in Flyway migrations.
- Requires `@EnableScheduling` on the main application class for automatic outbox polling.

### PostgreSQL Driver

```xml
<dependency>
    <groupId>org.postgresql</groupId>
    <artifactId>postgresql</artifactId>
    <scope>runtime</scope>
</dependency>
```

### Flyway Migration

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-flyway</artifactId>
</dependency>
<dependency>
    <groupId>org.flywaydb</groupId>
    <artifactId>flyway-database-postgresql</artifactId>
</dependency>
```

Flyway migrations must be placed in `src/main/resources/db/migration/` and follow the naming convention `V{version}__{description}.sql` (e.g., `V001__create_wallet_states.sql`).

Whenever `flyway-core` is added, the following **must** also be present in `application.yml` under the `spring` key:

**Without Namastack** (`namastack-outbox-starter-jdbc` absent):

```yaml
spring:
  flyway:
    enabled: true
    locations: classpath:db/migration
    validate-on-migrate: true
    schemas: ${POSTGRES_DB_NAME}
```

**With Namastack** (`namastack-outbox-starter-jdbc` present):

```yaml
spring:
  flyway:
    enabled: true
    locations: classpath:db/migration
    validate-on-migrate: true
    schemas: ${POSTGRES_DB_NAME}
    baseline-on-migrate: true
    baseline-version: 1
```

Namastack registers its own internal migration at version `1`. Setting `baseline-version: 1` tells Flyway to treat that version as the baseline so it does not attempt to re-run it. **This is the only permitted reason to use these settings on a fresh database.** Do NOT include `baseline-on-migrate` or `baseline-version` when Namastack is absent — on a plain fresh DB these settings can mask migration failures by silently skipping scripts that should have run.


### Testing

Add the Testcontainers BOM to `<dependencyManagement>` so all modules inherit version alignment:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.testcontainers</groupId>
            <artifactId>testcontainers-bom</artifactId>
            <version>${testcontainers.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>io.awspring.cloud</groupId>
            <artifactId>spring-cloud-aws-dependencies</artifactId>
            <version>${spring-cloud-aws.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>
```

Then declare the test-scoped dependencies (no version needed — resolved from BOM):

```xml
<!-- Testing -->
<dependency>
    <groupId>org.testcontainers</groupId>
    <artifactId>postgresql</artifactId>
    <version>${testcontainers.version}</version>
    <scope>test</scope>
</dependency>
<dependency>
    <groupId>org.testcontainers</groupId>
    <artifactId>junit-jupiter</artifactId>
    <version>${testcontainers.version}</version>
    <scope>test</scope>
</dependency>
```

### Spring Boot 4.x Integration Test Client

`TestRestTemplate` was **removed** from Spring Boot 4.x. Use `RestTestClient` instead:

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-webmvc-test</artifactId>
    <scope>test</scope>
</dependency>
```

- Import: `org.springframework.test.web.servlet.client.RestTestClient` (from Spring Framework 7 `spring-test` module).
- **Do NOT** use `org.springframework.boot.test.web.client.TestRestTemplate` — the class no longer exists in Spring Boot 4.x.
- Bind to `WebApplicationContext` for `@SpringBootTest` integration tests:
  ```java
  @Autowired WebApplicationContext context;
  RestTestClient client = RestTestClient.bindToApplicationContext(context).build();
  ```
- Fluent API: `client.get().uri("/path").exchange().expectStatus().isOk().expectBody(String.class).isEqualTo("...");`

### AWS Parameter Store

```xml
<dependency>
    <groupId>io.awspring.cloud</groupId>
    <artifactId>spring-cloud-aws-starter-parameter-store</artifactId>
</dependency>
```

Version is resolved from the `spring-cloud-aws-dependencies` BOM (`${spring-cloud-aws.version}` = `3.2.0`). No version needed on the dependency itself.

### Springdoc OpenAPI

```xml
<dependency>
    <groupId>org.springdoc</groupId>
    <artifactId>springdoc-openapi-starter-webmvc-ui</artifactId>
    <version>${springdoc.version}</version>
</dependency>
```

Declare the version property alongside the other managed versions:

```xml
<properties>
    <springdoc.version>2.8.6</springdoc.version>
</properties>
```

- GroupId is **`org.springdoc`** (not `io.springdoc`).
- Provides auto-generated OpenAPI 3.x spec at `/api-docs` and Swagger UI at `/swagger-ui.html`.
- Required by the `api-docs` skill — every controller method must have `@Operation` annotations, and this dependency is what processes them.
- Companion YAML config (`springdoc.api-docs.path`, `springdoc.swagger-ui.path`) must be present in `application.yml` (see `config` skill §6).

### Build Plugins

```xml
<build>
    <pluginManagement>
        <plugins>
            <!-- Spring Boot Maven Plugin -->
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
                <version>${spring-boot.version}</version>
                <executions>
                    <execution>
                        <goals><goal>repackage</goal></goals>
                    </execution>
                </executions>
            </plugin>

            <!-- Surefire - Unit Tests -->
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-surefire-plugin</artifactId>
                <version>${maven-surefire-plugin.version}</version>
                <configuration>
                    <includes>
                        <include>**/*Test.java</include>
                        <include>**/*Tests.java</include>
                    </includes>
                </configuration>
            </plugin>

            <!-- JaCoCo - Code Coverage -->
            <plugin>
                <groupId>org.jacoco</groupId>
                <artifactId>jacoco-maven-plugin</artifactId>
                <version>${jacoco-maven-plugin.version}</version>
                <executions>
                    <execution>
                        <goals><goal>prepare-agent</goal></goals>
                    </execution>
                    <execution>
                        <id>report</id>
                        <phase>test</phase>
                        <goals><goal>report</goal></goals>
                    </execution>
                </executions>
            </plugin>

            <!-- Failsafe - Integration Tests -->
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-failsafe-plugin</artifactId>
                <version>3.1.2</version>
                <configuration>
                    <includes>
                        <include>**/*IT.java</include>
                        <include>**/*IntegrationTest.java</include>
                    </includes>
                </configuration>
                <executions>
                    <execution>
                        <goals>
                            <goal>integration-test</goal>
                            <goal>verify</goal>
                        </goals>
                    </execution>
                </executions>
            </plugin>
        </plugins>
    </pluginManagement>

    <plugins>
        <plugin>
            <groupId>org.jacoco</groupId>
            <artifactId>jacoco-maven-plugin</artifactId>
        </plugin>
    </plugins>
</build>
```

- Unit tests (`*Test.java`, `*Tests.java`) run via Surefire during `test` phase
- Integration tests (`*IT.java`, `*IntegrationTest.java`) run via Failsafe during `integration-test` phase
- JaCoCo is always active — `prepare-agent` instruments bytecode, `report` generates coverage output

### Maven Profiles

```xml
<profiles>
    <profile>
        <id>local</id>
        <activation><activeByDefault>true</activeByDefault></activation>
        <properties><spring.profiles.active>local</spring.profiles.active></properties>
    </profile>

    <profile>
        <id>integration-tests</id>
        <build>
            <plugins>
                <plugin>
                    <groupId>org.apache.maven.plugins</groupId>
                    <artifactId>maven-failsafe-plugin</artifactId>
                </plugin>
            </plugins>
        </build>
    </profile>

    <profile>
        <id>production</id>
        <properties><spring.profiles.active>prod</spring.profiles.active></properties>
        <build>
            <plugins>
                <plugin>
                    <groupId>org.apache.maven.plugins</groupId>
                    <artifactId>maven-surefire-plugin</artifactId>
                    <configuration><skipTests>true</skipTests></configuration>
                </plugin>
            </plugins>
        </build>
    </profile>
</profiles>
```

- `local` — active by default, sets `spring.profiles.active=local`
- `integration-tests` — activates Failsafe; run with `mvn verify -P integration-tests`
- `production` — sets `spring.profiles.active=prod`, skips unit tests for production builds

---

## Verification Checklist

> For every item below: read the exact file named, find the exact string/pattern, and confirm it is present (or absent where stated). Do not assume — check the file.

**Project Structure & POM**
- [ ] **`pom.xml` — parent version**: open `pom.xml`, find `<parent>`, confirm `<artifactId>spring-boot-starter-parent</artifactId>` and `<version>4.0.5</version>` are present. Any other version is a blocker.
- [ ] **`pom.xml` — Java version**: confirm `<java.version>21</java.version>`, `<maven.compiler.source>21</maven.compiler.source>`, and `<maven.compiler.target>21</maven.compiler.target>` are all present under `<properties>`.
- [ ] **`pom.xml` — database deps**: confirm `<artifactId>postgresql</artifactId>`, `<artifactId>spring-boot-starter-flyway</artifactId>`, and `<artifactId>flyway-database-postgresql</artifactId>` are all present as `<dependency>` entries.
- [ ] **`pom.xml` — Namastack**: confirm `<artifactId>namastack-outbox-starter-jdbc</artifactId>` with `<version>1.3.1</version>` is present.
- [ ] **`pom.xml` — auth SDK**: confirm `<artifactId>csp-auth-service</artifactId>` with `<groupId>com.wiom</groupId>` is present both as a `<dependency>` and as an `<annotationProcessorPath>` inside `maven-compiler-plugin`.
- [ ] **`pom.xml` — Spring Cloud AWS**: confirm `<spring-cloud-aws.version>` is `4.0.0` or higher. If it is `3.x`, raise error — incompatible with Spring Boot 4.x.
- [ ] **`pom.xml` — service name**: confirm `<artifactId>` matches the pattern `csp-<name_from_os>-service` exactly — no `-svc`, `-srv`, or `-app` suffix, no OS-name abbreviation — **unless** this module is a **documented grandfathered** service; then record as debt, not a pass failure for unrelated work.
- [ ] **Directory name**: confirm the service folder under `services/` matches `<artifactId>` exactly (e.g. `services/csp-asset-custody-service`). A mismatch between folder name and `artifactId` is a blocker for greenfield services.

**Dockerfile**
- [ ] **`Dockerfile` exists**: confirm file exists at the service root.
- [ ] **Two-stage build**: confirm it has two `FROM` stages (build and runtime).
- [ ] **Runtime image**: confirm the runtime stage uses `FROM amazoncorretto:21.0.2-alpine3.19`.
- [ ] **Datadog agent**: confirm `dd-java-agent.jar` is downloaded and referenced in the `ENTRYPOINT`.
- [ ] **Build context**: confirm shared libs are copied and built before the service.

**Application Configuration**
- [ ] **`application.yml` — spring.application.name**: open `src/main/resources/application.yml`, confirm `spring.application.name` matches `csp-<name_from_os>-service` **or** matches a **grandfathered** name (documented debt).
- [ ] **`application.yml` — flyway block**: confirm all required keys are present under `spring.flyway`: `schemas`, `enabled`, `locations`, `validate-on-migrate`.
- [ ] **`application.yml` — flyway baseline (Namastack present)**: if `namastack-outbox-starter-jdbc` is in `pom.xml`, confirm `spring.flyway.baseline-on-migrate: true` and `spring.flyway.baseline-version: 1` are set.
- [ ] **`application.yml` — flyway baseline (Namastack absent)**: if `namastack-outbox-starter-jdbc` is NOT in `pom.xml`, confirm neither `baseline-on-migrate` nor `baseline-version` appears in any YAML file.
- [ ] **`application.yml` — no hardcoded secrets**: grep all YAML files for any literal that looks like a password, token, API key, or private key string (not `${...}` references). Any match is a blocker.

**Environment Profiles**
- [ ] **YAML profiles**: confirm files `application-local.yml`, `application-dev.yml`, `application-staging.yml`, `application-prod.yml` all exist under `src/main/resources/`.
- [ ] **Local profile**: confirm `application-local.yml` has `spring.config.activate.on-profile: local` and `cloud.aws.parameterstore.enabled: false`.

**Package Structure**
- [ ] **Main application class**: confirm `<ServiceName>Application.java` is directly under the service **Java root package** (not nested arbitrarily).
- [ ] **Package structure — all 4 top-level packages exist**: **greenfield:** confirm `api/`, `application/`, `domain/`, `infrastructure/` (with `persistence/`, `messaging/`, `config/`, `clients/`) exist under the service Java root. **legacy:** if the tree differs, confirm an **ArchUnit** test or written exception documents allowed layout.

---

## Anomalies — Agent must raise error if

- [BLOCKER] `Dockerfile` runtime image is not `amazoncorretto:21.0.2-alpine3.19` — no other image is permitted.
- [BLOCKER] `Dockerfile` uses a single-stage build (no separation of build and runtime layers) — single-stage breaks shared-lib caching and image policy.
- [BLOCKER] `Dockerfile` is missing the Datadog Java agent setup (`dd-java-agent.jar`) — omitting it silently disables all production observability.
- `pom.xml` parent version is not `4.0.5`.
- `java.version` property is not `21`.
- `Dockerfile` is absent from the service root.
- `maven.compiler.source` or `maven.compiler.target` is set to a value other than `21`.
- `org.postgresql:postgresql` dependency is absent.
- `org.flywaydb:flyway-core` dependency is absent.
- Flyway migrations are not placed in `src/main/resources/db/migration/`.
- `spring.flyway` block is absent or incomplete when `flyway-core` is on the classpath — must include `schemas`, `enabled`, `locations`, `validateOnMigrate`, and `validateMigrationNaming`.
- `spring-cloud-aws.version` is below `4.0.0` — Spring Boot 4.x requires Spring Cloud AWS 4.0.0+. Versions 3.x are incompatible.
- `springdoc-openapi-starter-webmvc-ui` dependency is absent from `pom.xml` — required for OpenAPI spec generation and Swagger UI.
- `springdoc-openapi-starter-webmvc-ui` groupId is `io.springdoc` instead of `org.springdoc` — wrong Maven coordinates will fail dependency resolution.
- `spring.flyway.baseline-on-migrate` or `spring.flyway.baseline-version` is present in any YAML profile **and** `namastack-outbox-starter-jdbc` is absent from `pom.xml` — these settings are only permitted when Namastack is a dependency (baseline-version must be `1`) or when migrating a pre-existing database with no `flyway_schema_history` table.
- `namastack-outbox-starter-jdbc` is present in `pom.xml` **and** `spring.flyway.baseline-on-migrate: true` / `spring.flyway.baseline-version: 1` are absent from `application.yml` — Namastack registers its own migration at version 1; omitting these settings will cause a Flyway checksum conflict on startup.
- Any test class imports `org.springframework.boot.test.web.client.TestRestTemplate` — this class was removed in Spring Boot 4.x. Use `org.springframework.test.web.servlet.client.RestTestClient` with `spring-boot-starter-webmvc-test` dependency instead.
- `spring-boot-starter-webmvc-test` is absent from `pom.xml` with `<scope>test</scope>` when any integration test uses `RestTestClient`.
- Production code injects `RestClient.Builder` or defines `RestClient` beans from the auto-configured builder **and** `spring-boot-starter-restclient` is absent from `pom.xml` — Spring Boot 4.x does not register `RestClient.Builder` without this starter; `spring-boot-starter-web` alone is insufficient.
