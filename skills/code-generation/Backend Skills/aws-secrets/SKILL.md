---
name: aws-secrets
description: Add AWS Secrets Manager and Parameter Store configuration to Spring Boot services — pom.xml BOM/dependencies, application-qa.yml and application-prod.yml spring.config.import blocks, local-profile disablement, and business parameter naming conventions
---

## CRITICAL RULES — Read Before Generating

1. **Only `application-qa.yml` and `application-prod.yml` get `spring.config.import`** — never add these imports to `application-local.yml` or `application.yml`. Local startup must not attempt AWS connections.
2. **`application-local.yml` must disable both stores** — `cloud.aws.parameterstore.enabled: false` and `cloud.aws.secretsmanager.enabled: false` are mandatory; without them local startup fails with an AWS connection error.
3. **Secrets Manager path has no trailing slash; Parameter Store path has a trailing slash** — `aws-secretsmanager:/{env}/{service-name}` vs `aws-parameterstore:/{env}/{service-name}/`. This is not optional — the trailing slash drives the hierarchical prefix scan.
4. **Always include `/shared` in Secrets Manager imports** — every service imports both `/{env}/{service-name}` and `/{env}/shared` for cross-service shared secrets.
5. **Service name in paths = Maven `artifactId`** — e.g., `csp-demand-allocation-service`, not a class name or short alias.
6. **Business parameters go in Parameter Store, secrets go in Secrets Manager** — passwords, tokens, and API keys belong in Secrets Manager; tunable business values (thresholds, durations, multipliers) belong in Parameter Store.
7. **Every `${VAR_NAME}` with no `:default` in `application.yml` MUST have a concrete default in `application-local.yml`** — bare references force the value to come from AWS at runtime; local/dev profiles must supply a fallback so startup works without AWS.
8. **No hardcoded values for business parameters in `application.yml`** — every entry in the `parameters:` block MUST use `${VAR_NAME}` (no colon fallback). Hardcoded literals belong only in `application-local.yml`. This ensures qa/prod values are always sourced from Parameter Store and never silently bypass AWS.
9. **YAML leaf key drives the env var name — two-tier rule:**
   - **Top-level parameters** (direct children of `parameters:`): env var = SCREAMING_SNAKE of the YAML leaf key, no added prefix. `p40-unassigned-max-dwell-hours` → `P40_UNASSIGNED_MAX_DWELL_HOURS`. Service prefixes (`CI_`, `CCO_`, `EXIT_`, `PA_`, `QO_`, `SR_`, etc.) are forbidden — the `/qa/{service-name}/` SSM path already namespaces them.
   - **Nested sub-block parameters** (e.g., under `outbox:` or `optimistic-lock:`): env var = `{PARENT_BLOCK_SCREAMING_SNAKE}_{LEAF_KEY_SCREAMING_SNAKE}`. `outbox.poll-interval-ms` → `OUTBOX_POLL_INTERVAL_MS`. `optimistic-lock.max-retries` → `OPTIMISTIC_LOCK_MAX_RETRIES`. This avoids conflicts when multiple sub-blocks share the same leaf key name (e.g., both `outbox.max-retries` and `optimistic-lock.max-retries` exist).

---

# AWS Secrets Skill

Use this skill when adding or verifying AWS Secrets Manager and Parameter Store integration in a new or existing Spring Boot service.

## pom.xml Dependencies

Add the BOM to `<dependencyManagement>` if not present, then add both starters to `<dependencies>`.

### BOM (dependencyManagement)

```xml
<properties>
    <spring-cloud-aws.version>4.0.0</spring-cloud-aws.version>
</properties>

<dependencyManagement>
    <dependencies>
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

### Runtime Dependencies

```xml
<!-- AWS Secrets Manager -->
<dependency>
    <groupId>io.awspring.cloud</groupId>
    <artifactId>spring-cloud-aws-starter-secrets-manager</artifactId>
</dependency>

<!-- AWS Parameter Store -->
<dependency>
    <groupId>io.awspring.cloud</groupId>
    <artifactId>spring-cloud-aws-starter-parameter-store</artifactId>
</dependency>
```

**Check before adding:** grep `spring-cloud-aws-starter-secrets-manager` and `spring-cloud-aws-starter-parameter-store` in `pom.xml`. Only add what is missing.

---

## application-qa.yml — spring.config.import

Place these lines at the **top** of `application-qa.yml` (before any plain-text property overrides):

```yaml
spring:
  config:
    import:
      - "aws-secretsmanager:/qa/{service-name}"
      - "aws-secretsmanager:/qa/shared"
      - "aws-parameterstore:/qa/{service-name}/"
```

Replace `{service-name}` with the Maven `artifactId` (e.g., `csp-demand-allocation-service`).

**Real example** (`csp-demand-allocation-service`):

```yaml
spring:
  config:
    import:
      - "aws-secretsmanager:/qa/csp-demand-allocation-service"
      - "aws-secretsmanager:/qa/shared"
      - "aws-parameterstore:/qa/csp-demand-allocation-service/"
```

---

## application-prod.yml — spring.config.import

```yaml
spring:
  config:
    import:
      - "aws-secretsmanager:/prod/{service-name}"
      - "aws-secretsmanager:/prod/shared"
      - "aws-parameterstore:/prod/{service-name}/"
```

**Real example** (`csp-demand-allocation-service`):

```yaml
spring:
  config:
    import:
      - "aws-secretsmanager:/prod/csp-demand-allocation-service"
      - "aws-secretsmanager:/prod/shared"
      - "aws-parameterstore:/prod/csp-demand-allocation-service/"
```

---

## application-local.yml — Disable AWS Stores

Add to `application-local.yml` under the `spring:` block (alongside `cloud.aws.parameterstore.enabled: false` from the `config` skill):

```yaml
spring:
  cloud:
    aws:
      parameterstore:
        enabled: false
      secretsmanager:
        enabled: false
      region:
        static: ap-south-1
```

The `config` skill mandates `parameterstore.enabled: false`; this skill adds `secretsmanager.enabled: false` alongside it. Both must be present when both starters are on the classpath.

---

## Path Pattern Reference

| Store            | Pattern                          | Trailing slash? | Purpose                          |
|------------------|----------------------------------|-----------------|----------------------------------|
| Secrets Manager  | `/{env}/{service-name}`          | No              | Service-specific secrets (key–value flat) |
| Secrets Manager  | `/{env}/shared`                  | No              | Shared secrets across all services |
| Parameter Store  | `/{env}/{service-name}/`         | **Yes**         | Hierarchical parameter prefix scan |

| `{env}` values | Usage                  |
|----------------|------------------------|
| `qa`           | `application-qa.yml`   |
| `prod`         | `application-prod.yml` |

---

## Business Parameters — What Goes Where

### Rule: Secrets Manager vs Parameter Store

| Type | Store | Examples |
|------|-------|---------|
| Passwords, tokens, API keys | **Secrets Manager** | `DB_PASSWORD`, `DISPATCH_BEARER_TOKEN`, `PERMIT_API_KEY` |
| Tunable business values | **Parameter Store** | thresholds, durations, multipliers, limits, cycle counts |

### Naming Convention (strict — YAML key drives SSM key name)

The YAML leaf key is the single source of truth. The env var and SSM key are mechanically derived:

```
YAML leaf key (kebab-case)     → Env var (SCREAMING_SNAKE)        → SSM path
p40-unassigned-max-dwell-hours → P40_UNASSIGNED_MAX_DWELL_HOURS   → /{env}/{service-name}/P40_UNASSIGNED_MAX_DWELL_HOURS
p41-acceptance-window-hours    → P41_ACCEPTANCE_WINDOW_HOURS      → /{env}/{service-name}/P41_ACCEPTANCE_WINDOW_HOURS
p44-reduced-multiplier         → P44_REDUCED_MULTIPLIER           → /{env}/{service-name}/P44_REDUCED_MULTIPLIER
```

**Derivation rule:** `env_var = yaml_leaf_key.toUpperCase().replace('-', '_')`. No added prefixes. No abbreviations. If the YAML key is `p40-unassigned-max-dwell-hours`, the env var is exactly `P40_UNASSIGNED_MAX_DWELL_HOURS` — never `DAS_P40_UNASSIGNED_MAX_DWELL_HOURS` or `P40_DWELL`.

Spring Cloud AWS resolves `/{env}/{service-name}/P40_UNASSIGNED_MAX_DWELL_HOURS` into env var `P40_UNASSIGNED_MAX_DWELL_HOURS` automatically via the trailing-slash prefix import.

### application.yml — ALL parameters use `${VAR_NAME}` (no hardcoded values)

**Every entry in the `parameters:` block MUST use a `${VAR_NAME}` reference with no colon fallback.** This applies to top-level entries AND every entry in named sub-blocks (`outbox:`, `optimistic-lock:`, or any future sub-block). Hardcoded literals are forbidden — they bypass Parameter Store silently and make qa/prod values impossible to override without a redeploy.

```yaml
# CORRECT — ALL entries go to Parameter Store, including sub-blocks
{service-prefix}:
  parameters:
    # Top-level business params
    p40-unassigned-max-dwell-hours: ${P40_UNASSIGNED_MAX_DWELL_HOURS}
    p41-acceptance-window-hours: ${P41_ACCEPTANCE_WINDOW_HOURS}
    optimistic-lock-max-retries: ${OPTIMISTIC_LOCK_MAX_RETRIES}
    optimistic-lock-backoff-initial: ${OPTIMISTIC_LOCK_BACKOFF_INITIAL}
    optimistic-lock-backoff-max: ${OPTIMISTIC_LOCK_BACKOFF_MAX}
    optimistic-lock-backoff-multiplier: ${OPTIMISTIC_LOCK_BACKOFF_MULTIPLIER}
    # outbox sub-block — uses OUTBOX_ prefix (Rule 9 sub-block convention)
    outbox:
      poll-interval-ms: ${OUTBOX_POLL_INTERVAL_MS}
      batch-size: ${OUTBOX_BATCH_SIZE}
      max-retries: ${OUTBOX_MAX_RETRIES}
      initial-delay-ms: ${OUTBOX_INITIAL_DELAY_MS}
      max-delay-ms: ${OUTBOX_MAX_DELAY_MS}
      multiplier: ${OUTBOX_MULTIPLIER}
```

```yaml
# WRONG — hardcoded values in ANY part of the parameters block
{service-prefix}:
  parameters:
    p41-acceptance-window-hours: 2          # ← forbidden (top-level)
    outbox:
      poll-interval-ms: 2000               # ← forbidden (sub-block)
      batch-size: 10                       # ← forbidden (sub-block)
```

### application-local.yml — Concrete defaults for ALL parameters

Because `application.yml` has no inline fallbacks, `application-local.yml` MUST supply concrete defaults for **every** `${VAR_NAME}` in the `parameters:` block — top-level entries AND every entry in every sub-block (`outbox:`, `optimistic-lock:`, etc.):

```yaml
# application-local.yml

{service-prefix}:
  parameters:
    # Top-level business params
    p40-unassigned-max-dwell-hours: 48
    p41-acceptance-window-hours: 2
    p42-compliant-cycles: 3
    p44-reduced-multiplier: 0.5
    optimistic-lock-max-retries: 3
    optimistic-lock-backoff-initial: PT0.1S
    optimistic-lock-backoff-max: PT5S
    optimistic-lock-backoff-multiplier: 2.0
    # outbox sub-block — mirror the same nesting
    outbox:
      poll-interval-ms: 2000
      batch-size: 10
      max-retries: 5
      initial-delay-ms: 1000
      max-delay-ms: 60000
      multiplier: 2.0
```

**Real example** (`csp-demand-allocation-service`):

```yaml
demand-allocation:
  parameters:
    p40-unassigned-max-dwell-hours: 48
    p41-acceptance-window-hours: 2
    p42-compliant-cycles: 3
    p43-recovery-window-cycles: 2
    p44-reduced-multiplier: 0.5
    p45-ramp-period-cycles: 4
    p46-default-capacity-cap: 50
    p49-grace-period-hours: 24
    p50-max-retry-attempts: 5
    p51-decline-cooldown-hours: 4
    p52-zone-supply-threshold: 2
    p53-baseline-multiplier: 0.3
    p54-cycle-duration-hours: 24
    p187-audit-log-retention-days: 2555
    p191-held-allocation-sweep-interval-minutes: 30
    p193-realloc-batch-max-percentage: 20
    p194-zone-concentration-threshold: 0.6
    p195-same-connection-reassign-limit: 3
    p196-tier3-escalation-base-cycles: 3
    p-da-min-sample: 10
    p-da-min-conversion: 0.5
    p-da-continuity-cap-ratio: 0.8
    p-da-realloc-batch-per-csp: 10
    p-da-realloc-batch-per-zone: 20
    p-eo-max-duration-hours: 24
    p-da-override-expiry-hours: 24
    p-da-reallocation-max-dwell-hours: 72
    p-da-realloc-starvation-cycles: 5
    p-ex-cooloff-abort-hours: 48
    p-cap-breach-max-duration-hours: 168
```

### Where qa/prod values are stored

**ALL** entries in the `parameters:` block — top-level business params, `outbox:` sub-block, and `optimistic-lock:` sub-block — are stored in AWS Parameter Store. There are no exceptions.

```
/qa/{service-name}/P40_UNASSIGNED_MAX_DWELL_HOURS
/qa/{service-name}/OUTBOX_POLL_INTERVAL_MS
/qa/{service-name}/OUTBOX_BATCH_SIZE
/qa/{service-name}/OUTBOX_MAX_RETRIES
/qa/{service-name}/OPTIMISTIC_LOCK_MAX_RETRIES
/qa/{service-name}/OPTIMISTIC_LOCK_BACKOFF_INITIAL
...
```

The `spring.config.import` with the trailing slash prefix causes Spring Cloud AWS to load all parameters under that path and expose them as env vars automatically. No explicit env var blocks needed in `application-qa.yml` or `application-prod.yml`.

---

## Checklist (run after any change)

| # | Check | Blocker? |
|---|-------|----------|
| A1 | `spring-cloud-aws-dependencies` BOM present in `<dependencyManagement>` | Yes |
| A2 | `spring-cloud-aws-starter-secrets-manager` in `<dependencies>` | Yes |
| A3 | `spring-cloud-aws-starter-parameter-store` in `<dependencies>` | Yes |
| A4 | `application-qa.yml` has all 3 import lines with `qa` paths | Yes |
| A5 | `application-prod.yml` has all 3 import lines with `prod` paths | Yes |
| A6 | Secrets Manager paths have **no** trailing slash | Yes |
| A7 | Parameter Store path has a **trailing slash** | Yes |
| A8 | `application-local.yml` has `parameterstore.enabled: false` | Yes |
| A9 | `application-local.yml` has `secretsmanager.enabled: false` | Yes |
| A10 | `{service-name}` in paths matches Maven `artifactId` exactly | Yes |
| A11 | No `spring.config.import` AWS entries in `application.yml` or `application-local.yml` | Yes |
| A12 | Every `${VAR_NAME}` parameter (no `:default`) in `application.yml` has a concrete default in `application-local.yml` | Yes |
| A13 | Business parameters (thresholds, durations, multipliers) use Parameter Store — not Secrets Manager | Yes |
| A14 | Secrets (passwords, tokens, API keys) use Secrets Manager — not Parameter Store | Yes |
| A15 | YAML leaf key is kebab-case of the env var: `p40-unassigned-max-dwell-hours` → `P40_UNASSIGNED_MAX_DWELL_HOURS` (no added prefixes) | Yes |
| A16 | No hardcoded literal values in the `parameters:` block of `application.yml` — every entry uses `${VAR_NAME}`, including all sub-block entries (`outbox:`, `optimistic-lock:`) | Yes |
| A17 | Every `${VAR_NAME}` in the `parameters:` block (top-level AND sub-blocks) has a matching entry in `application-local.yml` under the same nesting structure | Yes |
