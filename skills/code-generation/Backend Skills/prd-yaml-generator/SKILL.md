---
name: prd-yaml-generator
description: >-
  Generate a structured PRD YAML file from a WIOM OS (Operating Specification) document.
  Use when the user asks to create a PRD, extract engineering sections from an OS,
  generate a YAML from an OS document, or convert an OS to machine-readable form.
  Input: a LOCKED OS markdown file. Output: a companion PRD YAML in docs/os/.
---

# Skill: PRD YAML Generator

Generate a structured `{service}-prd.yaml` from a WIOM OS document. The YAML is a **companion** to the OS — it adds machine-readable engineering sections the OS does not cover. It never duplicates OS prose.

## Pre-Flight

1. Read the entire OS document end-to-end before generating anything.
2. Identify: service name, OS version, all states, transitions, invariants, parameters, events, dependencies, failure modes, and assumptions.
3. Confirm the OS is **LOCKED**. Do not generate a PRD from a draft OS.

## Output Path

```
docs/os/{service-name}-prd.yaml
```

Service name derived from OS title: `Asset Custody OS` → `asset-custody-prd.yaml`, `Payment & Settlement OS` → `payment-settlement-prd.yaml`.

## YAML Structure (Mandatory Sections)

Generate every section below in this exact order. Sections marked **(CONDITIONAL)** are included only when the OS provides the relevant data — omit them entirely if not applicable. All other sections are mandatory: if the OS lacks data for a mandatory section, include the section header with an empty list and a `# TBD` comment — never omit a mandatory section.

### 1. Header

```yaml
service_id: csp-{service-name}-service
version: "1.0"
owner: {team}-team
status: approved
os_ref: {OS_filename_LOCKED}.md
consistency_requirement: strong
```

- `service_id` follows `csp-<name>-service` pattern (no `-svc`, `-srv`, `-app`).
- `os_ref` must match the exact OS filename.

### 1a. Service Identity (§0)

```yaml
service_identity:
  service_name: csp-{service-name}-service
  kubernetes_service_name: csp-{service-name}-service
  api_prefix: {service-short-name}
  package: io.wiom.csp.{service_snake}
  port: 8080
  database: {service_snake}_db
  source_service_header: csp-{service-name}-service
  openapi_spec: docs/api-specs/{service-name}-svc.yaml
```

**Rules:**
- `service_name` must match Header `service_id`.
- `package` is the Java root package for the service (used by Pass 1 scaffold and coding-standards).
- `database` is the PostgreSQL database name (used by Pass 2 migrations and `application.yml`).
- `source_service_header` is the value sent in `X-Source-Service` on all outbound HTTP calls.
- `api_prefix` is the first path segment after `/` in REST endpoints (e.g. `payment` → `/payment/...`).

### 2. Interfaces

```yaml
interfaces:
  - type: REST
    spec_ref: /{service-name}-svc.yaml
    format: OpenAPI 3.1
    note: "Brief description of API surface"
  - type: CEF_EVENTS
    format: CEF v2.0 routed
    note: "Brief description of event surface"
```

### 3. Dependencies

Extract from OS §6 (Wave & Dependencies) and §7 (Interface Contract). For each dependency:

```yaml
dependencies:
  - service: {service-name}
    type: event-consumer | event-producer | query | http | auth-provider | datastore | scheduler | secrets-provider | config-consumer
    direction: upstream | downstream
    events: [EVENT_A, EVENT_B]          # if event-based
    data: [field_a, field_b]            # if query-based
    criticality: critical | high | medium | low
    os_ref: {Source_OS_LOCKED}.md       # when known
    timing: "When the dependency is exercised"
    note: "Clarifying context"
```

Always include: `postgresql`, `aws-eventbridge` (if timers exist), `aws-parameter-store`, `csp-auth-service`, `registry-service`.

### 4. State Machines

Extract from OS §4 (States & Transitions). One entry per state machine entity.

```yaml
state_machines:
  - entity: {entity}.{field}
    owner: {service}
    write_authority: exclusive
    consistency: strong
    initial_state: STATE_A
    terminal_states: [STATE_X, STATE_Y]
    states:
      - { id: STATE_A, terminal: false, description: "..." }
    transitions:
      - from: STATE_A
        to: STATE_B
        trigger: "What causes this"
        guard: "Condition that must be true (INV-XXX-NN)"
        actor: system | csp | ops-team | {service-name}
        reversible: false
        note: "Optional clarification"
    invariant_ref: [INV-XXX-01, INV-XXX-02]
```

Rules:
- Every state listed in the OS must appear in `states`.
- Every transition (including timer-driven) must appear in `transitions`.
- Reference invariant IDs from the OS `§8 Invariants` section.
- `terminal: true` for states with no outgoing transitions.
- Include `description` with idle-counter, carry-fee, or other behavioral metadata when the OS defines it.

### 5. State Mapping Tables (CONDITIONAL)

If the OS defines a mapping between an upstream signal (e.g. compensation posture) and a local entity state (e.g. wallet state), extract it as a structured table. This is common when the service's state machine is driven by an external posture or classification.

```yaml
posture_wallet_mapping:   # name: {upstream_concept}_{local_entity}_mapping
  - comp_posture: FULL
    wallet_state: ACTIVE
    credits: flow
    withdrawals: open
    liability_auto_adjust: true
    note: "Optional behavioral annotation from OS"
```

Rules:
- Every upstream posture/state value from the OS must appear in the mapping.
- Include behavioral annotations (what is allowed/blocked in each state) when the OS defines them.
- If the OS states that a particular state "blocks X but not Y" (e.g. freeze blocks withdrawal, not accrual), capture that explicitly in the mapping entry — this drives guard logic.
- If the service has no upstream-driven state mapping, omit this section.

### 6. Balance / Derived-Field Model (CONDITIONAL)

If the OS defines named balances, computed fields, or derived quantities with explicit formulas, extract them. This is critical for services with financial or accounting logic.

```yaml
balance_model:
  balances:
    - name: WALLET_BALANCE
      definition: "Total ledger balance"
      mutability: "Updated on every wallet mutation"
      stored: true
    - name: AVAILABLE_BALANCE
      definition: "WALLET_BALANCE - RESERVED_FOR_SETTLEMENT"
      mutability: "Derived (computed, not stored independently)"
      stored: false
  reservation_mode:
    parameter: P158 (PA_SETTLEMENT_RESERVE_MODE)
    v1_default: PROVISIONAL
  withdrawal_gate: "withdrawal_amount <= AVAILABLE_BALANCE; else REJECT"
```

Rules:
- For each named balance or computed field: name, definition, whether stored or derived, and the formula if derived.
- Reference SPR parameter IDs for any configurable mode (do not copy default values — SPR owns them).
- Include gate/invariant rules that reference these balances.
- If the service has no multi-balance or derived-field model, omit this section.

### 7. Structural Assumptions (CONDITIONAL)

Extract from OS §10 (Structural Assumptions) — only those that directly affect code design (DB constraints, guard logic, scope boundaries).

```yaml
structural_assumptions:
  - id: ASM-{SVC}-03
    assumption: "Single wallet per CSP"
    code_impact: "DB unique constraint on csp_id in wallets table. No sub-wallet logic."
```

Rules:
- Only include assumptions that have a `code_impact` — skip pure business context.
- Reference the OS assumption ID.
- If the OS has no §10 or no code-relevant assumptions, omit this section.

### 8. Write-Back Prohibition (CONDITIONAL)

If the OS explicitly prohibits writes to specific services (OS §7.3 or equivalent), extract as a structured list. This prevents codegen from creating outbound clients or events to those services.

```yaml
write_back_prohibition:
  - service: compensation-service
    reason: "No entitlement modification"
```

Rules:
- One entry per prohibited target service.
- If the OS has no write-back prohibition section, omit this section.

### 9. Economic Application Matrix (CONDITIONAL)

If the OS contains an economic application matrix, event-to-ledger mapping table, or appendix showing which triggers mutate which ledgers/stores and how, extract it verbatim as structured YAML. This is the single most important codegen reference for implementing event handler mutation logic.

```yaml
economic_application_matrix:
  - trigger: "Recharge base payout"
    source: compensation-service
    wallet: CREDIT
    liability: null
    deposit: null
  - trigger: "Carry fee (idle NetBox)"
    source: asset-custody-service
    wallet: "DEBIT (floor Rs.0)"
    liability: "Overflow -> LIABILITY"
    deposit: null
    note: "Optional clarification"
```

Rules:
- One entry per economic trigger from the OS matrix.
- Columns map to the service's ledgers/stores. Use `null` for unaffected stores.
- Include direction (CREDIT/DEBIT) and overflow/cascade rules inline.
- If the OS has no economic matrix or appendix, omit this section.

### 10. Guard Specifications

Enumerate every guard referenced in events, flows, or state transitions. Each guard gets a unique id, its error code, the HTTP status code returned on failure, and the invariant it enforces.

```yaml
guard_specifications:
  - id: {guard_name}
    description: "What the guard checks"
    error_code: {UPPER_SNAKE_CASE}
    http_status: 422 | 404 | 409 | 500
    invariant_ref: INV-{SVC}-NN | null
    fm_ref: FM-{SVC}-NN             # optional — when a failure mode maps to this guard
    response_fields: [field_a]      # optional — extra fields returned in error response
    note: "Optional clarification"
```

**Rules:**
- One entry per unique guard id used anywhere in the PRD (events `guards:` arrays, flow steps, state machine transitions).
- `error_code` follows `UPPER_SNAKE_CASE`. This is the value in the structured error response `{ error_code, message, correlation_id }`.
- `http_status` is the HTTP status the controller returns when this guard fails. Use 422 for business rule violations, 404 for missing entities, 409 for conflict/already-completed, 500 for infrastructure atomicity failures.
- `fm_ref` links to the Failure Mode that describes the user-facing behavior on guard failure.
- `response_fields` lists any extra fields the error response must include beyond the standard triple.
- Guards must return a result object with error_code — never throw exceptions directly (per `guards` skill).

### 11. Endpoint Permissions (@CheckPermission mapping)

Map every REST endpoint to its `@CheckPermission` action/resource pair and authentication mechanism. Codegen uses this to generate the annotation on each controller method.

```yaml
endpoint_permissions:
  - path: "GET /wallet/summary"
    action: VIEW_BALANCE
    resource: WALLET_{SERVICE_UPPER}
    role: {ROLE_NAME}
    auth: "JWT (csp-auth-service)" | "dispatch-token" | "Bearer token from Parameter Store" | "none"
    note: "Optional clarification"
```

**Rules:**
- One entry per distinct endpoint (method + path).
- `action` is the `@CheckPermission(action=...)` value — derived from the operation name in `UPPER_SNAKE_CASE`.
- `resource` is the `@CheckPermission(resource=...)` value — follows `{LAST_PATH_SEGMENT}_{SERVICE_NAME}` in `UPPER_SNAKE_CASE`.
- For `/events/**` endpoints: `auth` is dispatch-token validated by `InboundEventFilter`. Still include `@CheckPermission` per platform skill.
- For `/internal/task/**` endpoints: `auth` is Bearer token from Parameter Store. Document the filter-based validation.
- For `/public/health`: `action`, `resource`, and `role` are `null`. Auth is `none`. Listed in `public-endpoints.yml`.
- Cross-reference with `security.authorization.roles` to confirm each endpoint's role mapping is consistent.

### 12. Failure Modes

Extract from OS §12 (Failure Modes & Rollback).

```yaml
failure_modes:
  - id: FM-{SVC}-01
    failure: "What breaks"
    response: "System behavior and recovery (INV-ref)"
    severity: high | medium | low
```

### 13. Rollback

```yaml
rollback:
  strategy: forward-correction
  schema_migration: backward-compatible
  rollback_trigger: "Condition"
  rollback_steps:
    - "Step 1"
  data_migration:
    approach: flyway-versioned
```

### 14. Data Retention

One entry per data entity.

```yaml
data_retention:
  - entity: {entity_name}
    retention_days: N
    archive_strategy: "cold-storage after N days" | null
    immutable: true | false
    reason: "Why retained (INV-ref)"
```

### 15. Flows

Extract from OS §4 (decision flows), §7 (interface contract), and any step-by-step procedures described in the OS. Each flow models a complete workflow from trigger to terminal.

```yaml
flows:
  - id: {snake_case_id}
    title: "Human-readable title"
    owner: {service}
    trigger: "What starts this flow"
    sla_ms: N
    steps:
      - id: {step_id}
        label: "What happens"
        type: start | process | end_success | end_error
        next: {next_step_id}             # single next step
        # OR conditional branching:
        next:
          - condition: {condition_name}
            to: {step_id}
```

Rules:
- Every flow must have exactly one `start` step and at least one terminal step (`end_success` or `end_error`).
- Idempotency checks (`processed_events`) must be an explicit step in every event-handling flow.
- EventBridge timer scheduling must be an explicit step when the OS describes timer-driven transitions.
- **No per-step `retry`, `timeout_ms`, or `owner`**: all WIOM services use Namastack for outbox publishing and event routing. Retry, backoff, and timeout configuration is owned by `operational_config.outbox` and `operational_config.optimistic_locking` (§25) — never duplicated at the flow-step level. Flow-level `sla_ms` is the only timing constraint.

### 16. Events

Extract from OS §7 (Interface Contract) and Appendix A (event schemas). Two groups: consumed (inbound) and emitted (outbound).

**⚠️ CRITICAL: Enhanced Event Discovery Required**

Events appear in **two locations** in OS documents:
1. **Structured sections**: Interface contract tables, appendix schemas (primary source)
2. **Operational prose**: Narrative descriptions of timer triggers, window closures, health checks

**Mandatory prose scanning patterns:**
- **Timer/Schedule events**: Search for `*_LOCKED`, `window.*close`, `cycle.*end`, `schedule`, `timer`, `evaluation.*trigger`
- **Health/Status events**: Search for `*_CONFIRMED`, `*_UPDATED`, `health.*restore`, `posture.*emit`
- **Event references**: Search for `emits`, `fires`, `triggers`, `sends.*event`
- **Missing event symptoms**: References like "when X event fires" without X appearing in interface tables

**Common missed event patterns:**
- `SETTLEMENT_LOCKED`: Monthly evaluation window closure
- `ENFORCEMENT_POSTURE_UPDATED`: Health restoration after outages
- `*_CYCLE_CONFIRMED`: Periodic health checks
- Timer-triggered batch operations

```yaml
events:
  - id: EVENT_NAME
    direction: consumed | emitted
    version: "1"
    emitted_by: {source}                 # consumed only
    entity: {entity}                     # emitted only
    event_class: FACT                    # emitted only
    delivery: at-least-once
    ordering_guarantee: per-partition
    partition_key: "{type}-{id_field}"
    retention_days: 365                  # emitted only
    consumers: [svc-a, svc-b]           # emitted only
    schema_fields:
      fieldName: { type: uuid|string|int|timestamp|boolean|enum, required: true|false, values: [...], note: "..." }
    idempotency_key: eventId             # consumed only
    state_mutation: "description"        # consumed only
```

Partition key convention: `{aggregateType}-{id}` (e.g., `netbox-{device_id}`, `csp-{csp_id}`).

### 17. Idempotency

One entry per event handler or batch operation.

```yaml
idempotency:
  - operation: handle_{event_name_snake}
    key_field: eventId
    deduplication_window_ms: 604800000   # 7 days default
    safe_to_retry: true
    strategy: processed_events
    on_duplicate: return_200_silently | return_202_silently
```

### 18. Concurrency

```yaml
concurrency:
  - entity: {entity}
    strategy: optimistic-locking | append-only
    version_field: version              # if optimistic-locking
    conflict_resolution: retry-with-backoff | none
    max_concurrent_writers: 1
    retry:
      max_attempts: 3
      backoff_base_ms: 50
      backoff_max_ms: 500
      exception: ObjectOptimisticLockingFailureException
```

### 19. Security

```yaml
security:
  authentication:
    - interface: "/events/**"
      mechanism: CEF routed dispatch
      required_headers: [Authorization, X-Correlation-Id, X-Causation-Event-Id, X-Source-Service, X-Schema-Version]
      validation: dispatch-token from registry-service
    - interface: "/api/**"
      mechanism: JWT
      issuer: csp-auth-service
    - interface: "/internal/task/**"
      mechanism: Bearer token
      token_source: AWS Parameter Store
    - interface: "/public/health"
      mechanism: none
  authorization:
    model: RBAC via Permit.io (csp-auth-service SDK)
    write_authority: {service} (exclusive)
    roles: [...]
  secrets:
    manager: AWS Parameter Store
    rotation_days: 90
    secrets_list: [...]
```

### 20. Observability

Extract from OS where available, otherwise derive from state machines and flows.

```yaml
observability:
  metrics: [...]
  traces: [...]
  alerts: [...]
```

### 21. Capacity

```yaml
capacity:
  expected_rps: { baseline: N, peak: N, peak_window: "description" }
  scaling: { strategy: horizontal, min_replicas: 2, max_replicas: 8 }
  db_connection_pool: { min: 5, max: 30 }
  resource_limits: { cpu: "1", memory: 1Gi, cpu_request: 250m, memory_request: 512Mi }
```

### 22. Data Model

Extract entity structure from state machines, events, and OS text.

```yaml
data_model:
  entities:
    - name: {entity}
      owner: {service}
      write_authority: exclusive
      table: {table_name}
      primary_key: {field}
      primary_key_type: uuid | composite
      invariants: [INV-XXX-01]
      append_only: true | false
      fields:
        - { name: field, type: uuid|varchar|int|bigint|boolean|"timestamp with time zone"|"varchar[]", nullable: false, default: 1, enum: [...], unique: true, note: "..." }
      indexes:
        - { columns: [col_a, col_b], unique: true, where: "partial index condition", note: "..." }
```

Rules:
- Every entity with state mutations must have `version BIGINT NOT NULL DEFAULT 1`.
- Every entity must have `created_at` and `updated_at` timestamps.
- Domain aggregates and audit tables must have `correlation_id VARCHAR(255)` and `causation_id VARCHAR(255)` (both nullable).
- Always include a `processed_events` entity.

### 23. Testing

```yaml
testing:
  unit_tests:
    guards: [...]
    state_machine:
      valid_transitions: [...]
      invalid_transitions: [...]
  repository_integration_tests:
    framework: "TestContainers + PostgreSQL"
    required_tests: [...]
  full_integration_tests:
    framework: "@SpringBootTest + TestContainers"
    happy_path: [...]
    failure_paths: [...]
  load_tests: [...]
  chaos_tests: [...]
```

### 24. Disaster Recovery

```yaml
disaster_recovery:
  rto_minutes: 30
  rpo_minutes: 5
  backup: { frequency: continuous, method: "PostgreSQL WAL streaming + daily snapshots" }
```

### 25. Operational Configuration (Codegen-Critical)

This section captures configuration details that **must** appear in the generated `application.yml` and profile YAMLs. Without it, codegen produces incomplete configuration files that fail at startup or miss critical runtime behavior.

```yaml
operational_config:
  jwt_identity:
    enabled: true | false
    claims:
      - name: walletId
        config_key: wallet-id-claim
        purpose: "Resolve CSP wallet from JWT"
      - name: cspId
        config_key: csp-id-claim
        purpose: "Resolve CSP identity from JWT"
      - name: role
        config_key: role-claim
        purpose: "Resolve caller role from JWT"

  outbox:
    enabled: true | false
    defaults:
      poll-interval-ms: 2000
      batch-size: 10
      max-retries: 5
      initial-delay-ms: 1000
      max-delay-ms: 60000
      multiplier: 2.0

  optimistic_locking:
    enabled: true | false
    defaults:
      max-retries: 3
      backoff-initial: PT0.1S
      backoff-max: PT5S
      backoff-multiplier: 2.0

  service_specific_params:
    - key: "{service}.parameters.{param-name}"
      type: "Duration | int | String | List"
      default: "value"
      env_var: "ENV_VAR_NAME"
      purpose: "What this parameter controls"

  upi_config:
    enabled: true | false
    fields:
      - key: payee-vpa
        env_var: UPI_PAYEE_VPA
        default: "wiom@upi"
      - key: payee-name
        env_var: UPI_PAYEE_NAME
        default: "Wiom"
```

**Rules:**
- `jwt_identity`: set `enabled: true` if the service reads caller identity from JWT (walletId, cspId, role). Claims must be externalized via `@ConfigurationProperties`, never hardcoded.
- `outbox`: set `enabled: true` if `namastack-outbox-starter-jdbc` is a dependency. Defaults are used for base `application.yml`; profiles override them (lower values for local, higher for prod).
- `optimistic_locking`: set `enabled: true` if any entity uses `@Version`. All four retry parameters must be generated in YAML.
- `service_specific_params`: list any OS parameters that need corresponding YAML config keys — these become `@ConfigurationProperties` bindings.
- `upi_config`: set `enabled: true` if the service generates UPI deep links or payment intents.
- Codegen reads this section to produce the `namastack:`, `{service}.app.identity:`, `{service}.parameters.optimistic-lock-*:`, `aws.scheduler:`, and service-specific parameter blocks in `application.yml`.

### 26. Registry Event Mapping

This section is **mechanically derivable** from `events[]` but is included for codegen clarity and cross-reference.

```yaml
registry_event_mapping:
  producers:
    - event_id: DEPOSIT_BALANCE_UPDATED
      event_type_name: DepositBalanceUpdatedEvent
      schema_version: "1.0"
  subscriptions:
    - event_id: CUSTODY_STATE_CHANGED
      event_type_name: CustodyStateChangedEvent
      endpoint_path: /events/custody-state-changed
      schema_version: "1.0"
```

**Rules:**
- One producer entry per non-INTERNAL emitted event. `event_type_name` is PascalCase + `Event` suffix (e.g. `DEPOSIT_BALANCE_UPDATED` → `DepositBalanceUpdatedEvent`).
- One subscription entry per consumed event. `endpoint_path` is the kebab-case path of the inbound event controller endpoint.
- `INTERNAL` events (e.g. `LIABILITY_AUTO_ADJUSTED`) do not appear in producers — they are not routed through the registry.
- Codegen uses this to produce the `registry-service.producers` and `registry-service.subscriptions` blocks in `application.yml`.

## Excluded Sections

Always include this comment block in the YAML header:

```yaml
# Excluded (irrelevant to WIOM):
#   - multi_tenancy
#   - internationalisation (INR only)
#   - cost_model
#   - versioning_lifecycle
#   - compliance_gdpr_pci
```

## Conformance Check (MANDATORY — BLOCKING REQUIREMENT)

🚨 **CRITICAL**: This conformance check is **BLOCKING**. The agent **CANNOT** complete PRD generation without executing all three phases successfully.

**Execution Rules:**
- Run **immediately** after YAML generation, before any other work
- **No PRD is complete** without passing conformance or producing an explicit conformance gap report
- **Order is mandatory**: Always C → A → B on every full run
- If conformance fails after 3 attempts, **stop and require user acknowledgment** before proceeding

**Cross-PRD Validation (post-conformance):**

After single-PRD conformance passes, run the cross-PRD validator to catch inter-service contract mismatches:

```bash
python docs/os/validate-prd-cross-refs.py --dir docs/os/
```

This checks event schema alignment, dependency symmetry, partition key agreement, consumer listings, and schema version consistency across all PRD YAMLs. CRITICAL findings block code generation. WARNING findings should be reviewed but do not block. See `docs/os/validate-prd-cross-refs.py` for the 7 checks performed.

After generating the YAML, **IMMEDIATELY** execute the conformance check below. The check has **three phases in this order**:

1. **Phase C — OS internal coherence** — Is the **LOCKED OS text** self-consistent? (Catches issues Phase A cannot see, e.g. undefined state names in tables, contradictory subsections.)
2. **Phase A — OS-to-YAML** — Does the YAML faithfully represent the OS?
3. **Phase B — YAML internal** — Are all sections within the YAML consistent with each other?

**Run order is always C → A → B.** Re-run the full sequence after each fix attempt.

### Phase C — OS Internal Coherence (read-only on LOCKED OS)

Execute these checks against the **source OS markdown only**. Do not edit the LOCKED OS to pass a check; record gaps in the retry loop, optional YAML fields, or the conformance report.

| # | Check | Method |
|---|-------|--------|
| C1 | **Closed vocabulary** | Build the set of defined states/statuses/enums from OS §4 (and any appendix enum tables). Scan later sections and tables for tokens presented as wallet/entity states or posture values. **Flag** any token not in that set (undefined alias or typo). |
| C2 | **Cross-section contradiction** | Compare behavioral rules in sections that may have been amended across versions (e.g. §5 timing vs §4.x lifecycle). **Flag** if two sections assert incompatible mechanics unless one explicitly supersedes the other (version history note or “v1.8 amends …”). |
| C3 | **Transition completeness** | For each declared state in §4, verify transition bullets or tables define how it is entered and exited (or defer explicitly to another OS). **Flag** orphan or unreachable states. |
| C4 | **Dependency readiness** | List dependencies marked Pending, TBD, or provisional in §6 / §7. **Flag OS_WARNING** for documentation risk; **Flag OS_CRITICAL** if codegen cannot implement core flows without that contract (e.g. exit trigger schema missing). |
| C5 | **Invariant operability** | For invariants using vague terms ("every checkpoint", "real time") **flag** if neither the OS nor YAML `flows` / `capacity` gives an operational definition testable in code. |
| C6 | **Dual authority** | Where multiple upstreams can affect the same aggregate (e.g. posture vs integrity signal), **flag** if the OS does not state precedence or a single source of truth for derived state. |
| C7 | **Parameter reference integrity** | Collect parameter IDs (e.g. `P###`, `P_SNAKE_CASE`) cited in prose. **Flag** any ID not defined in OS §5, appendix, or parameter tables. |

*Example (Payment & Settlement OS v1.8): a withdrawal-window table citing a wallet state absent from §4.1 is a **C1** hit; §5.1 “batch / no reservation at click” vs §4.5 immediate INITIATED reservation is a **C2** hit until reconciled in YAML notes or OS errata.*

**Phase C remediation (within 3 attempts):**

- Prefer capturing resolvable ambiguity in YAML using **optional** tail sections (after all mandatory sections), e.g. `os_clarifications_needed:` or `engineering_assumptions:` as a list of `{ check_id, os_section, resolution, cites_os }`. Do **not** invent OS facts—only document explicit engineering choices **and** cite the conflicting OS passages.
- If the schema for a given PRD already contains an assumptions/gaps block, use it instead of inventing new keys.
- Never modify the LOCKED OS file to silence Phase C.

### Phase A — OS-to-YAML Conformance

For each check, re-read the OS section cited and compare against the generated YAML:

| # | Check | OS Source | YAML Target |
|---|-------|-----------|-------------|
| A1 | Every state from OS appears in `state_machines[].states` | §4 | `state_machines` |
| A2 | Every transition from OS appears in `state_machines[].transitions` | §4 | `state_machines` |
| A3 | Every invariant ID from OS is cited somewhere in YAML | §8 | any section (`invariant_ref`, `guard`, `note`, `invariants`) |
| A4 | Every upstream dependency from OS appears in `dependencies` | §6, §7 | `dependencies` |
| A5 | Every downstream signal from OS appears in `events` (emitted) | §7 + prose scan | `events` |
| A6 | Every consumed signal from OS appears in `events` (consumed) | §7 + prose scan | `events` |
| A6a | **Enhanced event discovery**: Prose scan for missing timer/health events | Full OS text | `events` |
| A7 | Every failure mode from OS appears in `failure_modes` | §12 | `failure_modes` |
| A8 | Every parameter from OS appears in capacity/config or is referenced | §5 | `capacity`, `operational_config`, or `flows` |
| A9 | No state, transition, or event name is invented that the OS does not define | all | all |
| A10 | If OS §4 defines a posture/classification → state mapping, it appears in `posture_*_mapping` | §4 | `posture_*_mapping` |
| A11 | If OS §4 defines named balances with formulas, they appear in `balance_model` | §4 | `balance_model` |
| A12 | If OS §10 defines structural assumptions with code impact, they appear in `structural_assumptions` | §10 | `structural_assumptions` |
| A13 | If OS §7.3 defines write-back prohibitions, they appear in `write_back_prohibition` | §7 | `write_back_prohibition` |
| A14 | If OS has an economic application matrix (Appendix), it appears in `economic_application_matrix` | Appendix | `economic_application_matrix` |
| A15 | Every guard name referenced in `events[].guards` or `flows[].steps` has a corresponding entry in `guard_specifications` with error_code and http_status | §8, §12 | `guard_specifications` |
| A16 | Every REST endpoint in `flows[].trigger` or `security.authentication` has a corresponding entry in `endpoint_permissions` with action/resource/role | §7, §11 | `endpoint_permissions` |

### Phase B — YAML Internal Cross-Section Consistency

These checks catch contradictions **within** the YAML itself (the exact bug class that caused ACTIVE/HOLD/FROZEN/SETTLING/CLOSED vs ACTIVE/RESTRICTED/FROZEN/SUSPENDED/CLOSED):

| # | Check | How to verify |
|---|-------|---------------|
| B1 | **State enum alignment**: for every `state_machines[].states`, the matching `data_model.entities[].fields[state].enum` must contain the exact same values in the same order | Compare `state_machines[N].states[].id` against `data_model.entities[M].fields[state/status].enum` for each entity pair |
| B2 | **Event-to-handler alignment**: every event in `events` (consumed) must have a matching entry in `idempotency` | Match `events[].id` (consumed) to `idempotency[].operation` |
| B3 | **Event-to-dependency alignment**: every consumed event's `emitted_by` must appear in `dependencies` | Match `events[].emitted_by` to `dependencies[].service` |
| B4 | **Dependency-to-event alignment**: every event listed in `dependencies[].events` must exist in `events[]` | Match `dependencies[].events[]` to `events[].id` |
| B5 | **Flow step connectivity**: every `next` reference in `flows[].steps` must point to an existing `step.id` within the same flow | Walk each flow graph and confirm no dangling references |
| B6 | **Data model completeness**: every entity referenced in `state_machines[].entity` must have a matching entry in `data_model.entities[]` | Match entity names |
| B7 | **Concurrency-to-entity alignment**: every entity in `concurrency[]` must exist in `data_model.entities[]` | Match entity names |
| B8 | **Terminal state consistency**: `state_machines[].terminal_states` must exactly equal the set of states where `terminal: true` | Compare lists |
| B9 | **processed_events entity present**: `data_model.entities[]` must include a `processed_events` entry | Search `data_model` |
| B10 | **Traceability columns**: every non-append-only domain entity in `data_model` must have `correlation_id` and `causation_id` fields | Scan field lists |
| B11 | **Version column**: every entity in `concurrency[]` with `strategy: optimistic-locking` must have a `version` field in `data_model` | Cross-reference |
| B12 | **Posture mapping alignment**: if `posture_*_mapping` exists, every `wallet_state` (or equivalent local state) value must appear in `state_machines[].states` | Compare mapping target values against state enum |
| B13 | **Economic matrix alignment**: if `economic_application_matrix` exists, every `source` must appear in `dependencies[].service` and every trigger with a wallet/liability/deposit mutation must have a corresponding consumed event in `events[]` | Cross-reference sources and triggers |
| B14 | **Guard-to-failure-mode alignment**: every `guard_specifications[].fm_ref` must reference an existing `failure_modes[].id` | Match `fm_ref` values to `failure_modes[].id` |
| B15 | **Endpoint-to-security alignment**: every `endpoint_permissions[].role` must appear in `security.authorization.roles[].name` | Match role values |
| B16 | **Guard completeness**: every guard name in any `events[].guards` array must have an entry in `guard_specifications[]` | Collect all guard names from events, confirm each exists in `guard_specifications[].id` |
| B17 | **Registry producers alignment**: if `registry_event_mapping.producers` exists, every entry's `event_id` must appear in `events[]` with `direction: emitted` and must NOT have `event_class: INTERNAL` | Cross-reference `registry_event_mapping.producers[].event_id` with `events[].id` |
| B18 | **Registry subscriptions alignment**: if `registry_event_mapping.subscriptions` exists, every entry's `event_id` must appear in `events[]` with `direction: consumed` | Cross-reference `registry_event_mapping.subscriptions[].event_id` with `events[].id` |
| B19 | **Outbox config present**: if `dependencies[]` includes `namastack-outbox` or pom.xml references it, `operational_config.outbox.enabled` must be `true` | Check `operational_config.outbox.enabled` |
| B20 | **Optimistic lock config present**: if `concurrency[]` has any `strategy: optimistic-locking` entry, `operational_config.optimistic_locking.enabled` must be `true` | Check `operational_config.optimistic_locking.enabled` |
| B21 | **JWT identity config present**: if `security.authentication[]` includes `mechanism: JWT`, `operational_config.jwt_identity.enabled` must be `true` | Check `operational_config.jwt_identity.enabled` |

### Retry-and-Fix Loop

After running **Phase C, then Phase A, then Phase B** (full sequence):

1. **Attempt 1**: Run C → A → B. Collect all failures (C*, A*, B*) into one list. Fix what you can: YAML corrections per existing rules; Phase C items via optional `os_clarifications_needed` / `engineering_assumptions` tail sections when the ambiguity is documented, not invented. Re-run **C → A → B**.

2. **Attempt 2**: If failures remain, fix and re-run **C → A → B**.

3. **Attempt 3**: If failures remain, fix and re-run **C → A → B**.

4. **If failures persist after 3 attempts**: Stop fixing. Write a conformance report to `docs/os/{service-name}-prd-conformance-gaps.md` with the following structure:

```markdown
# PRD YAML Conformance Gaps — {Service Name}

Generated: {date}
OS Reference: {os_filename}
PRD YAML: {yaml_filename}
Attempts: 3 (did not converge)

## OS Coherence Issues (LOCKED OS)

Phase C findings — defects or ambiguities in the OS text itself (not YAML mapping).

| # | Check ID | OS section | Description | Severity | Suggested resolution |
|---|----------|------------|-------------|----------|---------------------|
| 1 | C1 | §4.4 | Undefined state token in withdrawal table | OS_CRITICAL | OS errata: add to §4.1 or correct typo |
| 2 | C2 | §5.1 vs §4.5 | Conflicting withdrawal timing prose | OS_WARNING | YAML `engineering_assumptions` + user sign-off |

- **OS_CRITICAL**: Treat like CRITICAL — do **not** treat the PRD as codegen-ready until the user acknowledges or the LOCKED OS is amended.
- **OS_WARNING**: Document; codegen may proceed only if assumptions are explicit and user accepts risk.

## Unresolved YAML Issues (Phases A & B)

| # | Check ID | Description | Expected | Actual | Severity |
|---|----------|-------------|----------|--------|----------|
| 1 | B1 | State enum mismatch for wallet entity | [ACTIVE, HOLD, ...] | [ACTIVE, RESTRICTED, ...] | CRITICAL |

## Notes
- **CRITICAL** / **OS_CRITICAL** block code generation from this YAML until resolved or explicitly accepted by the user.
- **WARNING** / **OS_WARNING** may produce incomplete or risky code; document before building.
```

### Severity Classification

**YAML phases (A & B)**

- **CRITICAL**: State/enum mismatches, missing entities, missing events, flow graph breaks. These will produce wrong code.
- **WARNING**: Missing invariant references, missing traceability columns, incomplete capacity data. These produce incomplete but functional code.

**OS phase (C)**

- **OS_CRITICAL**: Undefined vocabulary, contradictory mandatory rules with no supersession, or missing contracts that block core flows. Default policy: **block** codegen-ready status until OS errata or documented user acceptance.
- **OS_WARNING**: Ambiguous operability, dual-authority unclear, pending upstream **non-blocking** for an MVP slice. Must appear in report or YAML assumptions.

### Rules

- The conformance check runs **every time** YAML is generated or regenerated. No exceptions.
- **Order**: always **C → A → B** on every full run.
- Fixes always prefer: OS text > `state_machines` section > `events` section > `data_model` section. The OS is the ultimate authority for what the system **should** do — but Phase C explicitly allows flagging when the OS text itself is inconsistent.
- Never modify the LOCKED OS document to match the YAML. The YAML conforms to the OS; Phase C gaps are **reported**, not "fixed" by editing the OS file.
- If the conformance report is generated (failures after 3 attempts), do **not** proceed with code generation until the user resolves the gaps (or explicitly accepts **OS_WARNING** / documented assumptions).

## Enhanced Event Discovery Methodology

**Why This Is Critical**: The SETTLEMENT_LOCKED and ENFORCEMENT_POSTURE_UPDATED events were missed because they appeared in operational prose, not structured interface tables. This methodology prevents similar gaps.

### Step 1: Extract from Structured Sections
- OS §7 Interface Contract tables
- Appendix A Event schemas
- Dependency tables listing specific events

### Step 2: Prose Scanning for Missing Events
Execute these searches across the full OS text:

**Timer/Schedule Events:**
```grep
SETTLEMENT_LOCKED|_LOCKED|window.*close|cycle.*end|evaluation.*trigger|timer.*fire|schedule.*emit
```

**Health/Status Events:**
```grep
_CONFIRMED|_UPDATED|health.*restore|posture.*emit|verification.*status|health.*gate
```

**Operational Event References:**
```grep
"emits.*event|fires.*event|triggers.*event|publishes.*event|sends.*signal"
```

### Step 3: Cross-Reference Validation
- Every event mentioned in prose must appear in `events[]`
- Every event in `events[]` must have corresponding dependencies
- Timer triggers require `aws-eventbridge` dependency and `/internal/batch/` endpoints

### Step 4: Common Missing Event Patterns
- **Monthly/Periodic triggers**: SETTLEMENT_LOCKED, BONUS_EVALUATION_TRIGGERED
- **Health restoration**: ENFORCEMENT_POSTURE_UPDATED, SYSTEM_HEALTH_RESTORED
- **Cycle confirmations**: ES_HEALTHY_CYCLE_CONFIRMED, EVALUATION_CYCLE_COMPLETE
- **Scheduler events**: Usually `/internal/batch/` endpoints, not `/events/`

**Validation Rule**: If the OS mentions "when X fires" or "X event triggers" but X is not in `events[]`, Phase A6a **MUST** fail.
