---
name: testing
description: Implement comprehensive testing strategy with unit tests (Mockito), repository integration tests (TestContainers + real PostgreSQL), full application integration tests, performance tests, and test data builders
---

## CRITICAL RULES — Read Before Generating

1. **`TestRestTemplate` was removed in Spring Boot 4.x** — use `RestTestClient` from `org.springframework.test.web.servlet.client.RestTestClient`. Any import of `org.springframework.boot.test.web.client.TestRestTemplate` is a compile blocker.
2. **Repository integration tests must use TestContainers with real PostgreSQL** — never H2. H2 does not support JSONB, partial indexes, or `TIMESTAMP WITH TIME ZONE`, causing silent test-pass / prod-fail divergence.
3. **Tests are co-generated with production code — not as a separate pass** — every `*ServiceImpl.java`, `*Guards.java`, `*StateMachine.java`, and `*Controller.java` must have its paired test file in the same deliverable. A production file without its test is always a blocker.
4. **Test assertions must come from the OS/PRD spec** — never from reading the generated code and writing tests that validate it. Spec-derived tests catch implementation drift; code-derived tests hide bugs.
5. **Integration tests must NOT have `@Transactional` at the class level** — class-level `@Transactional` causes all DB changes to roll back between requests and masks real isolation behaviour.

# Testing Skill

Use this skill when setting up a multi-layer testing strategy: unit, integration, end-to-end, and performance tests.

**Co-generation rule (applies at every pass, not just Pass 8):** Unit tests for service implementations and guard classes must be generated in the same pass as the production code — see CLAUDE.md **Test Co-Generation Protocol.** Pass 8 adds integration tests, repository tests, performance tests, and test data builders on top of the unit tests that already exist from earlier passes.

## Complete Testing Template

```java
/**
 * Comprehensive Testing Strategy Template
 *
 * Covers: unit tests, repository integration tests (TestContainers),
 * full application integration tests, and performance tests.
 */

// ============================================================================
// Base Test Configuration
// ============================================================================

/**
 * Abstract base class for all tests with common setup and utilities
 */
@ExtendWith(MockitoExtension.class)
public abstract class BaseTestTemplate {

    protected final ObjectMapper objectMapper = new ObjectMapper();
    protected final Clock fixedClock = Clock.fixed(Instant.parse("2023-12-01T10:00:00Z"), ZoneOffset.UTC);

    @BeforeEach
    void setUpBase() {
        objectMapper.registerModule(new JavaTimeModule());
        objectMapper.disable(SerializationFeature.WRITE_DATES_AS_TIMESTAMPS);
    }

    protected String toJson(Object obj) throws Exception {
        return objectMapper.writeValueAsString(obj);
    }

    protected <T> T fromJson(String json, Class<T> clazz) throws Exception {
        return objectMapper.readValue(json, clazz);
    }

    protected UUID randomUuid() {
        return UUID.randomUUID();
    }

    protected Instant fixedInstant() {
        return Instant.now(fixedClock);
    }
}

// ============================================================================
// Unit Testing Patterns
// ============================================================================

/**
 * Service Layer Unit Test Template
 * Tests business logic in isolation with mocked dependencies
 */
class ServiceUnitTestTemplate extends BaseTestTemplate {

    @Mock
    private EntityRepository entityRepository;

    @Mock
    private ExternalService externalService;

    @Mock
    private EventPublisher eventPublisher;

    @InjectMocks
    private BusinessService businessService;

    @Test
    @DisplayName("Should process valid business operation successfully")
    void shouldProcessValidOperation() {
        // Given - Test data setup
        UUID entityId = randomUuid();
        Entity mockEntity = createMockEntity(entityId);
        BusinessRequest request = createValidRequest();

        // When - Mock setup
        when(entityRepository.findById(entityId)).thenReturn(Optional.of(mockEntity));
        when(externalService.validate(any())).thenReturn(true);

        // Then - Execute and verify
        BusinessResult result = businessService.processOperation(entityId, request);

        assertThat(result).isNotNull();
        assertThat(result.isSuccessful()).isTrue();
        assertThat(result.getEntityId()).isEqualTo(entityId);

        verify(entityRepository).findById(entityId);
        verify(externalService).validate(request);
        verify(eventPublisher).publishEvent(any(BusinessProcessedEvent.class));
    }

    @Test
    @DisplayName("Should handle entity not found gracefully")
    void shouldHandleEntityNotFound() {
        // Given
        UUID nonExistentId = randomUuid();
        BusinessRequest request = createValidRequest();

        // When
        when(entityRepository.findById(nonExistentId)).thenReturn(Optional.empty());

        // Then
        assertThrows(EntityNotFoundException.class, () -> {
            businessService.processOperation(nonExistentId, request);
        });

        verify(entityRepository).findById(nonExistentId);
        verifyNoInteractions(externalService, eventPublisher);
    }

    @Test
    @DisplayName("Should handle validation failures")
    void shouldHandleValidationFailures() {
        // Given
        UUID entityId = randomUuid();
        Entity mockEntity = createMockEntity(entityId);
        BusinessRequest invalidRequest = createInvalidRequest();

        // When
        when(entityRepository.findById(entityId)).thenReturn(Optional.of(mockEntity));
        when(externalService.validate(invalidRequest)).thenReturn(false);

        // Then
        BusinessResult result = businessService.processOperation(entityId, invalidRequest);

        assertThat(result.isSuccessful()).isFalse();
        assertThat(result.getErrorMessage()).contains("validation failed");

        verify(eventPublisher, never()).publishEvent(any());
    }

    // Test data builders
    private Entity createMockEntity(UUID id) {
        Entity entity = new Entity();
        entity.setId(id);
        entity.setStatus("ACTIVE");
        entity.setCreatedAt(fixedInstant());
        return entity;
    }

    private BusinessRequest createValidRequest() {
        return BusinessRequest.builder()
            .type("STANDARD_OPERATION")
            .priority("HIGH")
            .data(Map.of("key", "value"))
            .build();
    }

    private BusinessRequest createInvalidRequest() {
        return BusinessRequest.builder()
            .type("INVALID_TYPE")
            .build();
    }
}

// ============================================================================
// Integration Testing Patterns
// ============================================================================

/**
 * Repository Integration Test Template
 * Tests data access layer with real database using TestContainers
 */
@DataJpaTest
@Testcontainers
class RepositoryIntegrationTestTemplate {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:15.3")
            .withDatabaseName("test_db")
            .withUsername("test")
            .withPassword("test");

    @DynamicPropertySource
    static void configureProperties(DynamicPropertyRegistry registry) {
        registry.add("spring.datasource.url", postgres::getJdbcUrl);
        registry.add("spring.datasource.username", postgres::getUsername);
        registry.add("spring.datasource.password", postgres::getPassword);
    }

    @Autowired
    private TestEntityManager entityManager;

    @Autowired
    private EntityRepository entityRepository;

    @Test
    @DisplayName("Should save and retrieve entity correctly")
    void shouldSaveAndRetrieveEntity() {
        // Given
        Entity entity = new Entity();
        entity.setId(UUID.randomUUID());
        entity.setName("Test Entity");
        entity.setStatus("ACTIVE");
        entity.setCreatedAt(Instant.now());

        // When
        Entity saved = entityRepository.save(entity);
        entityManager.flush();
        entityManager.clear();

        // Then
        Optional<Entity> retrieved = entityRepository.findById(saved.getId());
        assertThat(retrieved).isPresent();
        assertThat(retrieved.get().getName()).isEqualTo("Test Entity");
        assertThat(retrieved.get().getStatus()).isEqualTo("ACTIVE");
    }

    @Test
    @DisplayName("Should find entities by custom criteria")
    void shouldFindEntitiesByStatus() {
        // Given
        Entity activeEntity = createEntity("Active Entity", "ACTIVE");
        Entity inactiveEntity = createEntity("Inactive Entity", "INACTIVE");

        entityRepository.save(activeEntity);
        entityRepository.save(inactiveEntity);
        entityManager.flush();

        // When
        List<Entity> activeEntities = entityRepository.findByStatus("ACTIVE");

        // Then
        assertThat(activeEntities).hasSize(1);
        assertThat(activeEntities.get(0).getName()).isEqualTo("Active Entity");
    }

    @Test
    @DisplayName("Should handle optimistic locking correctly")
    void shouldHandleOptimisticLocking() {
        // Given
        Entity entity = createEntity("Versioned Entity", "ACTIVE");
        Entity saved = entityRepository.save(entity);
        entityManager.flush();

        // When - Simulate concurrent modification
        Entity entity1 = entityRepository.findById(saved.getId()).orElseThrow();
        Entity entity2 = entityRepository.findById(saved.getId()).orElseThrow();

        entity1.setName("Modified by User 1");
        entity2.setName("Modified by User 2");

        // Then
        entityRepository.save(entity1);
        entityManager.flush();

        assertThrows(ObjectOptimisticLockingFailureException.class, () -> {
            entityRepository.save(entity2);
            entityManager.flush();
        });
    }

    private Entity createEntity(String name, String status) {
        Entity entity = new Entity();
        entity.setId(UUID.randomUUID());
        entity.setName(name);
        entity.setStatus(status);
        entity.setCreatedAt(Instant.now());
        return entity;
    }
}

// ============================================================================
// End-to-End Testing Patterns
// ============================================================================

/**
 * Full Application Integration Test Template
 * Tests complete application stack with real HTTP requests
 *
 * SPRING BOOT 4.x: TestRestTemplate was REMOVED. Use RestTestClient instead.
 * Requires spring-boot-starter-webmvc-test in pom.xml with <scope>test</scope>.
 * Import: org.springframework.test.web.servlet.client.RestTestClient
 */
@SpringBootTest
@Testcontainers
@Transactional
class ApplicationIntegrationTestTemplate {

    @Container
    static PostgreSQLContainer<?> postgres = new PostgreSQLContainer<>("postgres:15.3")
            .withDatabaseName("integration_test")
            .withUsername("test")
            .withPassword("test");

    @DynamicPropertySource
    static void configureProperties(DynamicPropertyRegistry registry) {
        registry.add("spring.datasource.url", postgres::getJdbcUrl);
        registry.add("spring.datasource.username", postgres::getUsername);
        registry.add("spring.datasource.password", postgres::getPassword);
    }

    @Autowired
    private WebApplicationContext context;

    @Autowired
    private EntityRepository entityRepository;

    private RestTestClient client;

    @BeforeEach
    void setUp() {
        client = RestTestClient
                .bindToApplicationContext(context)
                .build();
    }

    @Test
    @DisplayName("Should create entity via REST API")
    void shouldCreateEntityViaApi() {
        // Given
        String requestBody = """
            {
                "name": "API Test Entity",
                "type": "STANDARD"
            }
            """;

        // When
        client.post()
            .uri("/api/v1/entities")
            .contentType(MediaType.APPLICATION_JSON)
            .body(requestBody)
            .exchange()
            .expectStatus().isCreated();

        // Then
        assertThat(response.getStatusCode()).isEqualTo(HttpStatus.CREATED);
        assertThat(response.getBody()).isNotNull();
        assertThat(response.getBody().getName()).isEqualTo("API Test Entity");

        Optional<Entity> saved = entityRepository.findById(response.getBody().getId());
        assertThat(saved).isPresent();
        assertThat(saved.get().getName()).isEqualTo("API Test Entity");
    }

    @Test
    @DisplayName("Should handle validation errors correctly")
    void shouldHandleValidationErrors() {
        // Given - Invalid request
        CreateEntityRequest invalidRequest = CreateEntityRequest.builder()
            .name("") // Empty name should trigger validation
            .build();

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        HttpEntity<CreateEntityRequest> httpEntity = new HttpEntity<>(invalidRequest, headers);

        // When
        ResponseEntity<Map> response = restTemplate.postForEntity(
            baseUrl + "/entities", httpEntity, Map.class);

        // Then
        assertThat(response.getStatusCode()).isEqualTo(HttpStatus.BAD_REQUEST);
        assertThat(response.getBody()).containsKey("errors");
    }

    @Test
    @DisplayName("Should process complete business workflow")
    void shouldProcessCompleteWorkflow() {
        // Given - Create entity
        Entity entity = createTestEntity();
        entityRepository.save(entity);

        // When - Process business operation
        ProcessOperationRequest request = ProcessOperationRequest.builder()
            .operationType("STANDARD_PROCESS")
            .priority("HIGH")
            .build();

        HttpHeaders headers = new HttpHeaders();
        headers.setContentType(MediaType.APPLICATION_JSON);
        HttpEntity<ProcessOperationRequest> httpEntity = new HttpEntity<>(request, headers);

        ResponseEntity<OperationResponse> response = restTemplate.postForEntity(
            baseUrl + "/entities/" + entity.getId() + "/process",
            httpEntity,
            OperationResponse.class);

        // Then
        assertThat(response.getStatusCode()).isEqualTo(HttpStatus.OK);
        assertThat(response.getBody().isSuccessful()).isTrue();

        Entity updated = entityRepository.findById(entity.getId()).orElseThrow();
        assertThat(updated.getStatus()).isEqualTo("PROCESSED");
    }

    private Entity createTestEntity() {
        Entity entity = new Entity();
        entity.setId(UUID.randomUUID());
        entity.setName("Test Entity for Workflow");
        entity.setStatus("ACTIVE");
        entity.setCreatedAt(Instant.now());
        return entity;
    }
}

// ============================================================================
// Performance Testing Patterns
// ============================================================================

/**
 * Performance Test Template
 * Tests system behavior under load — 10 threads × 50 requests
 * Asserts: average < 100ms, max < 500ms
 *
 * Note: Performance tests that need real HTTP (not MockMvc) should use
 * RestTestClient.bindToServer() with @SpringBootTest(webEnvironment = RANDOM_PORT).
 */
@SpringBootTest(webEnvironment = SpringBootTest.WebEnvironment.RANDOM_PORT)
class PerformanceTestTemplate {

    @LocalServerPort
    private int port;

    private RestTestClient client;

    @BeforeEach
    void setUp() {
        client = RestTestClient
                .bindToServer()
                .baseUrl("http://localhost:" + port + "/api/v1")
                .build();
    }

    @Test
    @DisplayName("Should handle concurrent requests efficiently")
    void shouldHandleConcurrentRequests() throws Exception {
        int numberOfThreads = 10;
        int requestsPerThread = 50;
        ExecutorService executor = Executors.newFixedThreadPool(numberOfThreads);
        List<Future<ResponseTime>> futures = new ArrayList<>();

        for (int i = 0; i < numberOfThreads; i++) {
            Future<ResponseTime> future = executor.submit(() -> {
                List<Long> responseTimes = new ArrayList<>();

                for (int j = 0; j < requestsPerThread; j++) {
                    long startTime = System.currentTimeMillis();

                    client.get()
                        .uri("/health")
                        .exchange()
                        .expectStatus().isOk();

                    long endTime = System.currentTimeMillis();
                    responseTimes.add(endTime - startTime);
                }

                return new ResponseTime(responseTimes);
            });

            futures.add(future);
        }

        List<ResponseTime> results = new ArrayList<>();
        for (Future<ResponseTime> future : futures) {
            results.add(future.get());
        }

        executor.shutdown();

        double averageResponseTime = results.stream()
            .flatMap(rt -> rt.getTimes().stream())
            .mapToLong(Long::longValue)
            .average()
            .orElse(0.0);

        long maxResponseTime = results.stream()
            .flatMap(rt -> rt.getTimes().stream())
            .mapToLong(Long::longValue)
            .max()
            .orElse(0L);

        assertThat(averageResponseTime).isLessThan(100.0);
        assertThat(maxResponseTime).isLessThan(500L);
    }

    private static class ResponseTime {
        private final List<Long> times;

        public ResponseTime(List<Long> times) {
            this.times = times;
        }

        public List<Long> getTimes() {
            return times;
        }
    }
}

// ============================================================================
// Test Utilities and Helpers
// ============================================================================

/**
 * Fluent test data builder
 */
public class EntityTestDataBuilder {
    private UUID id = UUID.randomUUID();
    private String name = "Default Name";
    private String status = "ACTIVE";
    private Instant createdAt = Instant.now();

    public static EntityTestDataBuilder anEntity() {
        return new EntityTestDataBuilder();
    }

    public EntityTestDataBuilder withId(UUID id) {
        this.id = id;
        return this;
    }

    public EntityTestDataBuilder withName(String name) {
        this.name = name;
        return this;
    }

    public EntityTestDataBuilder withStatus(String status) {
        this.status = status;
        return this;
    }

    public EntityTestDataBuilder withCreatedAt(Instant createdAt) {
        this.createdAt = createdAt;
        return this;
    }

    public Entity build() {
        Entity entity = new Entity();
        entity.setId(id);
        entity.setName(name);
        entity.setStatus(status);
        entity.setCreatedAt(createdAt);
        return entity;
    }
}

/**
 * Custom Matchers for Testing
 */
public class CustomMatchers {

    public static ArgumentMatcher<Entity> hasStatus(String expectedStatus) {
        return entity -> expectedStatus.equals(entity.getStatus());
    }

    public static ArgumentMatcher<BusinessRequest> isValidRequest() {
        return request -> request.getType() != null && !request.getType().isEmpty();
    }
}

/**
 * Test Configuration for Integration Tests
 */
@TestConfiguration
public class TestConfig {

    @Bean
    @Primary
    public Clock testClock() {
        return Clock.fixed(Instant.parse("2023-12-01T10:00:00Z"), ZoneOffset.UTC);
    }

    @Bean
    @Primary
    public ExternalService mockExternalService() {
        return Mockito.mock(ExternalService.class);
    }
}
```

## ArchUnit architecture tests (automated gate)

**Greenfield / codegen services:** Add `archunit-junit5` (test scope) and a single conformance class (e.g. `..arch.ArchConformanceTest`) that imports **production** classes only (`DO_NOT_INCLUDE_TESTS`). Run in the normal **`mvn test`** phase so CI fails on layer violations without waiting for integration tests.

**Minimum recommended rules** (adapt packages to the service root):

- `@RestController` only under `api`
- `@Service` only under `application`
- `*Repository` interfaces and `@Entity` only under `infrastructure.persistence`
- `@Configuration` only under `infrastructure.config` (entrypoint uses `@SpringBootApplication` in the Java root package, not a nested `@Configuration` bean)
- `api` must not depend on `infrastructure.persistence` or use `RestClient` directly
- `domain` must not depend on `org.springframework..` or `jakarta.persistence..` (`jakarta.validation` on inbound event records is allowed per **`coding-standards`**)
- **Unique physical `JPA @Table(name)`** across all `@Entity` classes — prevents two entities mapping the same table (the duplicate-entity failure mode)
- **Allowlisted `api/*Request` names** for REST only — inbound CEF payloads stay in `domain/event/inbound/` as records (no parallel `SettlementLockedRequest`-style DTOs in `api`)

When adding a new REST request DTO under `api`, **extend the allowlist** in the ArchUnit test in the same PR.

## JaCoCo coverage gate

**Greenfield / new microservices:** Configure `jacoco-maven-plugin` with an execution that runs **`check`** and defines **`rules`** with a **`minimum`** coverage threshold (lines and/or branches) so `mvn verify` fails when coverage drops below the agreed floor. Align thresholds with the team — the exact percentage is less important than having a **non-zero** enforced gate.

**Brownfield / legacy services:** If the module predates JaCoCo enforcement, adding the full gate may be a **separate migration**. Until then, require at least `jacoco:report` (or CI report upload) for substantive PRs, and track adoption of `check` in backlog. **New** services must not ship without a `check` goal.

Example shape (adjust packages and minimums):

```xml
<plugin>
    <groupId>org.jacoco</groupId>
    <artifactId>jacoco-maven-plugin</artifactId>
    <executions>
        <execution>
            <goals>
                <goal>prepare-agent</goal>
            </goals>
        </execution>
        <execution>
            <id>report</id>
            <phase>verify</phase>
            <goals>
                <goal>report</goal>
                <goal>check</goal>
            </goals>
            <configuration>
                <rules>
                    <rule>
                        <element>BUNDLE</element>
                        <limits>
                            <limit>
                                <counter>LINE</counter>
                                <value>COVEREDRATIO</value>
                                <minimum>0.50</minimum>
                            </limit>
                        </limits>
                    </rule>
                </rules>
            </configuration>
        </execution>
    </executions>
</plugin>
```

Replace `minimum` with team-agreed values; the skill requires the **presence** of `check` + `rules` for greenfield, not a specific percentage.

## Key Principles

1. **Test hierarchy** — `BaseTestTemplate` for shared fixtures (fixed clock `2023-12-01T10:00:00Z`, JSON helpers)
2. **Unit tests** — `@Mock` + `@InjectMocks`; Given-When-Then pattern; verify interactions explicitly
3. **Repository integration** — `@DataJpaTest` + `@Testcontainers` with real `postgres:15.3`; use `@DynamicPropertySource` to wire container URL
4. **Application integration** — `@SpringBootTest` + `RestTestClient.bindToApplicationContext(context)` (from `org.springframework.test.web.servlet.client`); `@Transactional` for cleanup
5. **Optimistic locking test** — load same entity twice, save first, assert `ObjectOptimisticLockingFailureException` on second save
6. **Performance thresholds** — 10 threads × 50 requests; average < 100ms, max < 500ms
7. **Test data builders** — fluent `EntityTestDataBuilder.anEntity().withStatus("ACTIVE").build()` for readable test setup
8. **`@TestConfiguration`** — `@Primary` clock bean (`Clock.fixed(...)`) overrides prod clock; mock external services
9. **Spring Boot 4.x — use `RestTestClient`, not `TestRestTemplate`** — `TestRestTemplate` was **removed** from Spring Boot 4.x. Use `RestTestClient` from `org.springframework.test.web.servlet.client.RestTestClient` instead. Requires `spring-boot-starter-webmvc-test` with `<scope>test</scope>` in `pom.xml`. Bind to `WebApplicationContext` for integration tests: `RestTestClient.bindToApplicationContext(context).build()`. The fluent API uses `.get().uri("/path").exchange().expectStatus().isOk()` pattern.
10. **ArchUnit** — keep `ArchConformanceTest` (or equivalent) green; extend allowlists when intentionally adding new `api` request types or changing layer layout (document exceptions in the test if the service is grandfathered).

---

## Verification Checklist

> For every item: open the named test file/class, find the exact test method or configuration, and confirm. Do not assume coverage from class names alone.

**Unit Tests - Guards & State Machine**
- [ ] **Unit tests for all guards — positive and negative**: open each guard class. For every guard method, confirm a corresponding unit test class exists with at least one test that passes the guard and at least one that returns the error code. A guard with only a happy-path test is incomplete.
- [ ] **Unit tests for all state machine transitions**: open the state machine class. List every valid and invalid transition. Confirm a unit test exists for each valid transition (state changes correctly) and each invalid transition (guard rejects with the correct error code).

**Repository Integration Tests**
- [ ] **No H2 in repository tests**: grep all test source files for `H2`, `h2`, `@DataJpaTest`, or `spring.datasource.url=jdbc:h2`. If any match is found, raise error — repository tests must use TestContainers with real PostgreSQL.
- [ ] **TestContainers PostgreSQL in repository tests**: open any `*RepositoryTest.java` or `*RepositoryIntegrationTest.java`. Confirm `@Testcontainers` annotation is present and a `PostgreSQLContainer` field is declared and started. Confirm `spring.datasource.url` is set from the container's JDBC URL.
- [ ] **JSONB round-trip test**: confirm at least one repository integration test saves an entity with a JSONB field, reloads it from the database, and asserts individual fields of the domain POJO (not just `assertNotNull`). A test that only checks non-null is insufficient.
- [ ] **Optimistic locking test**: confirm at least one repository test loads the same entity twice, saves the first, then asserts `ObjectOptimisticLockingFailureException` is thrown when saving the second. This verifies `@Version` annotation works.

**Application Integration Tests**
- [ ] **Full integration test — happy path**: confirm at least one `@SpringBootTest` test that starts the full application context (not sliced), sends an HTTP request to a non-trivial endpoint, and asserts the response status and body fields.
- [ ] **Full integration test — failure paths**: confirm at least one integration test for: (a) a guard rejection returning the correct error code, (b) a duplicate event returning 200 without re-processing, (c) a validation failure returning HTTP 400 with field errors.
- [ ] **No `@Transactional` on integration test classes**: grep all `@SpringBootTest` test classes for `@Transactional` at the class level. If found, raise error unless there is an explicit documented reason — class-level `@Transactional` masks real isolation behaviour.
- [ ] **Idempotency test**: confirm a test exists that sends the same event payload twice (same `event_id`) and asserts: first call mutates state, second call returns success (200/202) without changing state again.

**Spring Boot 4.x Compatibility**
- [BLOCKER] **No `TestRestTemplate` (Spring Boot 4.x)**: grep all test source files for `TestRestTemplate`. If any match is found, raise error — `TestRestTemplate` was removed in Spring Boot 4.x. Replace with `RestTestClient` from `org.springframework.test.web.servlet.client.RestTestClient` and add `spring-boot-starter-webmvc-test` with `<scope>test</scope>` to `pom.xml`.
- [ ] **`RestTestClient` properly configured**: open integration test classes using `RestTestClient`. Confirm they use either `RestTestClient.bindToApplicationContext(context).build()` for `@SpringBootTest` or `RestTestClient.bindToServer().baseUrl("http://localhost:" + port).build()` for performance tests.

**Test Data & Builders**
- [ ] **Test data builders**: for every aggregate entity class, confirm a corresponding builder class or static factory exists in test sources (e.g. `OrderTestBuilder`, `OrderFixture`). Grep test files for `new Order(` or `new <Entity>(` with constructor args — any raw constructor call in a test is a blocker.
- [ ] **Test data builders used consistently**: grep test files for entity constructor calls. Confirm tests use builders like `EntityTestDataBuilder.anEntity().withStatus("ACTIVE").build()` instead of raw constructors.

**Coverage & Quality Gates**
- [ ] **JaCoCo coverage gate**: **greenfield** services — open `pom.xml` and confirm `jacoco-maven-plugin` has a `check` goal and `<rules>` with a `<minimum>` coverage threshold. **Brownfield** — if absent, confirm team backlog / exception per `testing` skill; **new** services must not ship without `check`.
- [ ] **ArchUnit conformance tests**: confirm an `ArchConformanceTest` class (or equivalent) exists that verifies layer boundaries (e.g., `api` doesn't import `infrastructure.persistence`, `domain` has no Spring imports).

**Performance Tests**
- [ ] **Performance test thresholds**: if performance tests exist, confirm they assert average response time < 100ms and maximum response time < 500ms under load (10 threads × 50 requests is the standard baseline).

---

## ANOMALY: Agent must raise error if

- Any test class imports `org.springframework.boot.test.web.client.TestRestTemplate` — this class was removed in Spring Boot 4.x. Use `org.springframework.test.web.servlet.client.RestTestClient` with `spring-boot-starter-webmvc-test` instead.
- Any `@SpringBootTest` integration test uses H2 instead of TestContainers with real PostgreSQL.
- Any `@DataJpaTest` repository test uses H2 instead of TestContainers with real PostgreSQL.
- A guard class has only happy-path tests — every guard must have at least one positive and one negative test.
- A state machine transition has no corresponding unit test (valid and invalid paths).
- An aggregate entity has no corresponding test data builder in test sources.
- Raw constructor calls (`new Entity(...)`) appear in tests instead of using test data builders.
- A new `*ServiceImpl.java` or `*Guards.java` was generated without a companion `*Test.java` in the same deliverable — test co-generation is mandatory per CLAUDE.md Test Co-Generation Protocol.
