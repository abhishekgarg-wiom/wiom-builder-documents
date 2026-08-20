---
name: database
description: Create Flyway migration scripts with audit triggers, domain tables, processed events for idempotency, performance indexes, and optimistic locking using versioned SQL migrations
---

## CRITICAL RULES — Read Before Generating

1. **[BLOCKER] When `namastack-outbox-starter-jdbc` is present: `application.yml` MUST include `baseline-on-migrate: true` and `baseline-version: 1` under `spring.flyway`. Missing these causes a Flyway checksum conflict at startup that prevents the service from starting.**
2. **[BLOCKER] NEVER create `outbox_records`, `outbox_instance`, or `outbox_partition` tables in Flyway migrations — Namastack auto-creates them. Adding them manually causes a table-already-exists error on startup.**
3. **Every JSONB column requires BOTH `@JdbcTypeCode(SqlTypes.JSON)` AND `@Column(columnDefinition = "JSONB")` in the JPA entity** — missing either annotation causes runtime serialization errors.
4. **Every domain enum persisted as `VARCHAR` must have a `ref_<enum_name>` lookup table** — generate it in the same migration as the domain table, or in a dedicated `V{N}__create_enum_reference_tables.sql`.
5. **Audit timestamps are DB-managed** — `created_at` and `updated_at` use `DEFAULT now()` and a `BEFORE UPDATE` trigger; the application must use `insertable = false, updatable = false` on those `@Column` annotations.

# Database Skill

Use this skill when writing Flyway database migration scripts for domain tables, audit trails, and idempotency infrastructure.

## Migration File Naming

```
V{version}__{description}.sql
Example: V1__create_enforcement_tables.sql
```

## Flyway Migration Template

```sql
-- Flyway Migration Template
-- Filename format: V{version}__{description}.sql
-- Example: V1__create_audit_function.sql

-- ============================================================================
-- Migration: V{X}__create_audit_function.sql
-- Purpose: Create audit trigger function for tracking entity state changes
-- ============================================================================

-- Create audit function for entity state changes
CREATE OR REPLACE FUNCTION audit_entity_changes()
RETURNS TRIGGER AS $$
DECLARE
    audit_data jsonb;
BEGIN
    -- Determine operation type
    IF TG_OP = 'DELETE' THEN
        audit_data = jsonb_build_object(
            'operation', 'DELETE',
            'table_name', TG_TABLE_NAME,
            'record_id', OLD.id,
            'old_values', to_jsonb(OLD),
            'changed_at', now(),
            'changed_by', current_user
        );
    ELSIF TG_OP = 'UPDATE' THEN
        audit_data = jsonb_build_object(
            'operation', 'UPDATE',
            'table_name', TG_TABLE_NAME,
            'record_id', NEW.id,
            'old_values', to_jsonb(OLD),
            'new_values', to_jsonb(NEW),
            'changed_at', now(),
            'changed_by', current_user
        );
    ELSIF TG_OP = 'INSERT' THEN
        audit_data = jsonb_build_object(
            'operation', 'INSERT',
            'table_name', TG_TABLE_NAME,
            'record_id', NEW.id,
            'new_values', to_jsonb(NEW),
            'changed_at', now(),
            'changed_by', current_user
        );
    END IF;

    -- Insert audit record
    INSERT INTO audit_log (
        table_name,
        record_id,
        operation,
        audit_data,
        created_at
    ) VALUES (
        TG_TABLE_NAME,
        COALESCE(NEW.id, OLD.id),
        TG_OP,
        audit_data,
        now()
    );

    -- Return appropriate record
    IF TG_OP = 'DELETE' THEN
        RETURN OLD;
    ELSE
        RETURN NEW;
    END IF;
END;
$$ LANGUAGE plpgsql;

-- ============================================================================
-- Migration: V{Y}__create_domain_tables.sql
-- Purpose: Create core domain tables with proper constraints
-- ============================================================================

-- Create main entity table
CREATE TABLE sample_entities (
    id                  BIGSERIAL PRIMARY KEY,
    entity_uuid         UUID NOT NULL UNIQUE,
    current_state       VARCHAR(50) NOT NULL,
    previous_state      VARCHAR(50),
    state_changed_at    TIMESTAMP WITH TIME ZONE,
    metadata            JSONB,

    -- Optimistic locking
    version             BIGINT NOT NULL DEFAULT 1,

    -- Audit fields
    created_at          TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT now(),
    updated_at          TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT now(),
    created_by          VARCHAR(100),
    updated_by          VARCHAR(100),

    -- Constraints
    CONSTRAINT chk_valid_states CHECK (
        current_state IN ('ACTIVE', 'SUSPENDED', 'TERMINATED', 'PENDING')
    ),
    CONSTRAINT chk_state_change_timestamp CHECK (
        (previous_state IS NULL AND state_changed_at IS NULL) OR
        (previous_state IS NOT NULL AND state_changed_at IS NOT NULL)
    )
);

-- Create indexes for performance
CREATE INDEX idx_sample_entities_uuid ON sample_entities (entity_uuid);
CREATE INDEX idx_sample_entities_state ON sample_entities (current_state);
CREATE INDEX idx_sample_entities_created_at ON sample_entities (created_at);
CREATE INDEX idx_sample_entities_updated_at ON sample_entities (updated_at);

-- Create audit trigger
CREATE TRIGGER trg_sample_entities_audit
    AFTER INSERT OR UPDATE OR DELETE ON sample_entities
    FOR EACH ROW EXECUTE FUNCTION audit_entity_changes();

-- ============================================================================
-- Migration: V{Z}__create_audit_tables.sql
-- Purpose: Create audit and processed events tables
-- ============================================================================

-- Create audit log table
CREATE TABLE audit_log (
    id                  BIGSERIAL PRIMARY KEY,
    table_name          VARCHAR(100) NOT NULL,
    record_id           BIGINT NOT NULL,
    operation           VARCHAR(10) NOT NULL CHECK (operation IN ('INSERT', 'UPDATE', 'DELETE')),
    audit_data          JSONB NOT NULL,
    -- Traceability columns: populated when available, NULL when not
    correlation_id      VARCHAR(255),          -- X-Correlation-Id from inbound request / event header
    causation_id        VARCHAR(255),          -- event_id from the triggering DTO or external event; NULL for direct API writes
    created_at          TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT now()
);

CREATE INDEX idx_audit_log_table_record ON audit_log (table_name, record_id);
CREATE INDEX idx_audit_log_created_at ON audit_log (created_at);
CREATE INDEX idx_audit_log_correlation_id ON audit_log (correlation_id) WHERE correlation_id IS NOT NULL;
CREATE INDEX idx_audit_log_causation_id ON audit_log (causation_id) WHERE causation_id IS NOT NULL;

-- Create processed events table for idempotency
CREATE TABLE processed_events (
    id                  BIGSERIAL PRIMARY KEY,
    event_id            VARCHAR(255) NOT NULL,
    partition_key       VARCHAR(255) NOT NULL,
    event_type          VARCHAR(100) NOT NULL,
    processed_at        TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT now(),
    processing_status   VARCHAR(20) NOT NULL DEFAULT 'PROCESSED',
    error_message       TEXT,
    retry_count         INTEGER DEFAULT 0,

    -- Unique constraint for idempotency
    UNIQUE (event_id, partition_key)
);

CREATE INDEX idx_processed_events_processed_at ON processed_events (processed_at);

-- ============================================================================
-- Migration: V{A}__create_performance_indexes.sql
-- Purpose: Create indexes for query performance and admin operations
-- ============================================================================

-- Composite indexes for common query patterns
CREATE INDEX idx_sample_entities_state_updated
    ON sample_entities (current_state, updated_at);

CREATE INDEX idx_sample_entities_metadata_gin
    ON sample_entities USING gin (metadata);

-- Partial indexes for active records only
CREATE INDEX idx_sample_entities_active_created
    ON sample_entities (created_at)
    WHERE current_state = 'ACTIVE';

-- Index for audit queries
CREATE INDEX idx_audit_log_table_operation_date
    ON audit_log (table_name, operation, created_at DESC);
```

## `processed_events.partition_key`

Uniqueness for idempotency is `(event_id, partition_key)`. Application values are **not** defined in SQL — they come from the **LOCKED OS / service-specific build skill** (idempotency scope per inbound event type). They **do not** have to match Namastack outbox partition keys used in `outbox.schedule(...)`. Full decision guidance: **`events`** skill.

## Traceability Columns

Any table that needs to be traceable — whether a domain aggregate table, an audit log table, a history/changelog table, or any other table where knowing *why* a row was written matters — **must** include the following two columns:

| Column | Type | Nullable | Source |
|---|---|---|---|
| `correlation_id` | `VARCHAR(255)` | YES | `X-Correlation-Id` header from the inbound HTTP request or routed event |
| `causation_id` | `VARCHAR(255)` | YES | `event_id` from the triggering DTO or external event payload; `NULL` for direct API writes with no originating event |

**When to add these columns:** The OS or domain spec will indicate which tables require traceability. If in doubt, add them — they are cheap to store and invaluable for debugging.

**Population rules:**
- `correlation_id` — always set from MDC / request header when available; `NULL` only when the write is triggered outside of a traced request (e.g. a startup migration).
- `causation_id` — set to the inbound `event_id` when the row is written as a consequence of processing an external or internal event; explicitly `NULL` otherwise. Never default to a generated value — the absence of a causation event must be represented as `NULL`, not a synthetic ID.
- Both columns must be nullable in SQL (`NOT NULL` is forbidden) — not every write has a traceable origin.
- Partial indexes on both columns (`WHERE ... IS NOT NULL`) are mandatory for efficient trace lookups.

## Audit Timestamp Ownership

The **database** is the single source of truth for audit timestamps on mutable rows. Application code must not compete with DDL defaults and triggers.

| Rule | Requirement |
|------|-------------|
| Column type | All timestamp columns **must** use `TIMESTAMP WITH TIME ZONE` (never bare `TIMESTAMP` without time zone). |
| `created_at` | **Must** include `DEFAULT now()` on INSERT. The DB sets the value; the application **must not** write `created_at`. |
| `updated_at` | **Must** include `DEFAULT now()` **and** a `BEFORE UPDATE` trigger that sets `updated_at = now()` on every UPDATE. The application **must not** write `updated_at`. |
| Trigger function name | Standardize on **`update_timestamp()`** for the trigger body across services (align divergent names such as `update_updated_at_column()` to this convention in new migrations). |
| Append-only tables | Ledgers, audit logs, and other rows that are never `UPDATE`d need only `created_at` with `DEFAULT now()` — no `updated_at` and no update trigger. |

**PostgreSQL note:** `TIMESTAMPTZ` values are stored in UTC internally; `now()` in triggers and defaults is consistent with UTC semantics regardless of session display settings.

---

## ⛔ JSONB Field Mapping — MANDATORY RULE

> **Agent instruction:** Before writing or reviewing ANY JPA entity, check every JSONB column. If either annotation is missing, stop and raise an error before proceeding.

Every `JSONB` column requires **both** annotations — always, no exceptions:

```java
import org.hibernate.annotations.JdbcTypeCode;
import org.hibernate.type.SqlTypes;

// ✅ CORRECT
@JdbcTypeCode(SqlTypes.JSON)
@Column(name = "payload", columnDefinition = "JSONB")
private MyPayload payload;          // domain POJO

@JdbcTypeCode(SqlTypes.JSON)
@Column(name = "line_items", columnDefinition = "JSONB")
private List<LineItem> lineItems;   // typed list

@JdbcTypeCode(SqlTypes.JSON)
@Column(name = "extra", columnDefinition = "JSONB")
private Map<String, Object> extra;  // only when schema is genuinely dynamic

// ❌ WRONG — missing @JdbcTypeCode → Hibernate uses text cast, runtime errors
@Column(name = "payload", columnDefinition = "JSONB")
private String payload;             // String is NEVER acceptable for JSONB
```

**Field type rule:** Always use the domain-specific POJO. `String` is never an acceptable type for a JSONB column — define a POJO that matches the stored structure.

---

## Enum Reference Tables — MANDATORY RULE

> **Agent instruction:** Every domain enum that is persisted as a `VARCHAR` column **must** have a corresponding `ref_<enum_name>` lookup table in the database. This is not optional — it is required for data integrity and analyst accessibility.

### Why

- **Analysis:** Analysts and BI tools can query `ref_*` tables to discover valid values + descriptions without reading Java source.
- **Integrity:** A FK constraint from the domain column to the ref table ensures the DB rejects invalid values — stronger than a CHECK constraint because the set of valid values is data-driven, not DDL-embedded.
- **Discoverability:** New team members or services can `SELECT * FROM ref_wallet_states` to understand the domain vocabulary.

### Pattern

For each domain enum (Java `enum` in `domain/model/`), create a reference table:

```sql
CREATE TABLE ref_<plural_enum_name> (
    code       VARCHAR(<match column width>) PRIMARY KEY,
    label      VARCHAR(100) NOT NULL,
    sort_order INT          NOT NULL DEFAULT 0
);

INSERT INTO ref_<plural_enum_name> (code, label, sort_order) VALUES
    ('<VALUE_1>', '<Human-readable label>', 1),
    ('<VALUE_2>', '<Human-readable label>', 2);
```

Then, if the enum maps to an existing column, **replace the CHECK constraint with a FK**:

```sql
ALTER TABLE <domain_table> DROP CONSTRAINT <chk_name>;
ALTER TABLE <domain_table>
    ADD CONSTRAINT fk_<domain_table>_<column>
    FOREIGN KEY (<column>) REFERENCES ref_<plural_enum_name>(code);
```

If the enum is used only in event payloads (not stored in a column), create the ref table without a FK — it still serves analysis and documentation purposes.

### Naming Convention

| Java Enum | Ref Table |
|---|---|
| `WalletState` | `ref_wallet_states` |
| `SettlementStatus` | `ref_settlement_statuses` |
| `DepositEntryType` | `ref_deposit_entry_types` |

Rule: `ref_` + snake_case plural of the enum name.

### JPA Mapping — No Entity Required

Reference tables are **seed data only** — they do not need a JPA `@Entity`. The domain enum is mapped on the parent entity field via `@Enumerated(EnumType.STRING)` as before. The ref table exists purely at the SQL/analysis layer.

```java
// ✅ CORRECT — enum stored as VARCHAR, FK to ref table enforces valid values
@Enumerated(EnumType.STRING)
@Column(name = "state", length = 20, nullable = false)
private WalletState state;
```

### When to Create

- **Greenfield service:** Include ref table creation in the same migration that creates the domain table (or a dedicated `V{N}__create_enum_reference_tables.sql`).
- **Brownfield service:** Add a new versioned migration that creates the ref tables, seeds values, drops old CHECK constraints, and adds FK constraints.

### Keeping Ref Tables in Sync

When a new enum constant is added to Java code, a **new Flyway migration** must be created to `INSERT` the new value into the corresponding ref table. Without this, the FK constraint will reject inserts with the new value.

---

## Best Practices

1. Always use descriptive migration names
2. Include purpose comments at the top
3. Use CHECK constraints for data validation only when no ref table exists; prefer FK to ref table
4. Create indexes after table creation
5. Use JSONB for flexible metadata storage — always map with `@JdbcTypeCode(SqlTypes.JSON)` in JPA entities
6. Include audit trails for compliance
7. Implement optimistic locking with `version` fields
8. Use UUID for external references
9. Always include audit timestamps per **Audit Timestamp Ownership** — `created_at`/`updated_at` with DB defaults and triggers; append-only tables only `created_at`
10. Create partial indexes for common filtered queries
11. Create `ref_*` lookup tables for every domain enum persisted as VARCHAR
12. Co-design repository query shapes and indexes in the same change — never add complex queries without matching index support

---

## Repository Query + Index Co-Design (Mandatory for ledger/history services)

When introducing complex repository methods (JPQL/native/derived), add the required index in the
same migration pass. Query complexity without index support is a generation defect.

| Query shape | Example method | Required index pattern |
|---|---|---|
| Tenant + time range (`>= start`, `< end`) | `findByCspIdAndCreatedAtRange(...)` | `(csp_id, created_at)` |
| Tenant + type + latest row | `findTopByCspIdAndEntryTypeOrderByCreatedAtDesc(...)` | `(csp_id, entry_type, created_at DESC)` |
| Tenant + type + reason + day-window count | `countByCspIdAndEntryTypeAndReasonCodeAndCreatedAtBetween(...)` | `(csp_id, entry_type, reason_code, created_at)` |
| Tenant + paginated ledger order | `findByCspIdOrderByEntrySequenceDesc(...)` | `(csp_id, entry_sequence DESC)` |
| Aggregate totals in date range | `sum*ByCspAndCreatedAtRange(...)` | `(csp_id, created_at)` plus optional covering columns when needed |

Rules:
- Use half-open windows for time ranges (`created_at >= :start AND created_at < :end`) to avoid overlap bugs.
- Use `COALESCE(SUM(...), 0)` for aggregate queries so the service does not branch on null totals.
- If a query adds an `ORDER BY` clause, verify the sort column is part of an index with the same leading filter columns.

---

## Verification Checklist

> For every item: open the exact migration file, read the SQL, and confirm the named column/table/trigger/index exists. Do not infer from class names — read the SQL.

**Migration File Structure**
- [BLOCKER] **`outbox_records` absent**: grep all files in `src/main/resources/db/migration/` for the string `outbox_records`. If any match is found, raise error — Namastack auto-creates this table; a manual migration is wrong.
- [BLOCKER] **Flyway baseline (Namastack present)**: if `namastack-outbox-starter-jdbc` is in `pom.xml`, confirm `spring.flyway.baseline-on-migrate: true` and `spring.flyway.baseline-version: 1` are in `application.yml`. Missing these causes a Flyway checksum conflict at startup.
- [BLOCKER] **JSONB annotations**: for every JSONB column, confirm both `@JdbcTypeCode(SqlTypes.JSON)` and `@Column(columnDefinition = "JSONB")` are present. Missing either is a runtime blocker.
- [ ] **Migration file naming**: list all files in `src/main/resources/db/migration/`. Every file must match the pattern `V{NNN}__{description}.sql` (two underscores). Any file that doesn't match this pattern is a blocker.
- [ ] **No migration file modified**: if this is an incremental pass, confirm no previously existing migration file (`V001__`, `V002__`, etc.) has been edited. Only new versioned files may be added.

**Required Tables**
- [ ] **`processed_events` table**: grep migration files for `CREATE TABLE processed_events`. Confirm it has at least: `event_id`, `partition_key`, `event_type`, `processed_at`, and a `UNIQUE (event_id, partition_key)` constraint.
- [ ] **Domain tables present**: for each domain aggregate defined in the service, confirm a corresponding table exists in migrations.

**Audit & Timestamps**
- [ ] **Audit timestamps — mutable domain tables**: for each domain table that allows `UPDATE`, confirm both `created_at TIMESTAMP WITH TIME ZONE` with `DEFAULT now()` and `updated_at TIMESTAMP WITH TIME ZONE` with `DEFAULT now()` exist, and a `BEFORE UPDATE` trigger (standard name `update_timestamp()`) sets `updated_at = now()`. The application must not be the sole writer of these columns (see **`coding-standards`** skill — JPA `insertable = false`, `updatable = false`).
- [ ] **Audit timestamps — append-only tables**: for ledger/audit/history tables that are never updated, confirm `created_at TIMESTAMP WITH TIME ZONE` with `DEFAULT now()` exists; `updated_at` and an update trigger are not required.
- [ ] **Traceability columns**: for every table marked traceable (domain aggregates, audit logs, history/changelog tables), confirm both `correlation_id VARCHAR(255)` and `causation_id VARCHAR(255)` are present in the migration SQL — both without `NOT NULL`.
- [ ] **Traceability indexes**: for every traceable table, confirm two partial indexes exist: one on `correlation_id WHERE correlation_id IS NOT NULL` and one on `causation_id WHERE causation_id IS NOT NULL`.

**Optimistic Locking**
- [ ] **`version` column for optimistic locking**: for each domain table that is mapped to a JPA entity with `@Version`, confirm a `version BIGINT NOT NULL DEFAULT 1` (or equivalent) column exists in the migration SQL.

**Indexes & Performance**
- [ ] **Indexes on foreign keys**: for every `REFERENCES` clause in migration files, confirm a corresponding `CREATE INDEX` on that foreign key column exists. Missing FK index = missing query performance.
- [ ] **Query/index parity**: for every new repository query method with multi-column filters and/or ordering, confirm an index exists with the same leading predicate columns and sort column (where applicable).
- [ ] **Time-window query safety**: for queries filtering by timestamp windows, confirm SQL/JPQL uses half-open range (`>= start`, `< end`) and not ambiguous inclusive end bounds.
- [ ] **Aggregate query null safety**: confirm aggregate queries (`SUM`, `COUNT` wrappers) that feed response/business logic use `COALESCE` where null could occur.

**JSONB Fields**
- [ ] **JSONB columns — SQL**: grep migration files for `JSONB`. For each JSONB column found, open the corresponding JPA entity class and confirm both `@JdbcTypeCode(SqlTypes.JSON)` and `@Column(columnDefinition = "JSONB")` are on that field. Missing either annotation is a blocker.
- [ ] **JSONB columns — no String type**: grep all JPA entity Java files for fields annotated with `@JdbcTypeCode` or `columnDefinition = "JSONB"`. Confirm none have `private String` as the field type — must be a domain POJO, `List<T>`, or `Map<String, Object>`.

**Enum Reference Tables**
- [ ] **Enum reference tables exist**: for every domain enum that is persisted as VARCHAR, confirm a corresponding `ref_*` table exists with the enum values.
- [ ] **Enum FK constraints**: confirm domain tables use foreign key constraints to reference enum tables, not CHECK constraints.

---

## Anomalies — Agent must raise error if

- Any `@Column(columnDefinition = "JSONB")` field is missing `@JdbcTypeCode(SqlTypes.JSON)`.
- `@JdbcTypeCode(SqlTypes.JSON)` is present but `@Column(columnDefinition = "JSONB")` is absent.
- A JSONB column is mapped as a plain `String` — must use a domain-specific POJO (or `List<T>` / `Map<String, Object>` only when schema is genuinely dynamic).
- A table marked as traceable (domain aggregate, audit log, history, or changelog table) is missing `correlation_id` or `causation_id` — both traceability columns are mandatory on every traceable table.
- `correlation_id` or `causation_id` is defined as `NOT NULL` on any traceable table — both must be nullable since not every write has a traceable origin.
- A traceable table has no partial index on `correlation_id` or `causation_id` — partial indexes (`WHERE ... IS NOT NULL`) are mandatory for efficient trace lookups.
- `causation_id` is populated with a generated/synthetic ID when there is no originating event — it must be explicitly `NULL` in that case, not a fallback value.
- A domain enum persisted as a `VARCHAR` column has no corresponding `ref_*` lookup table — every persisted enum must have one.
- A `ref_*` lookup table exists but the domain column still uses a CHECK constraint instead of a FK to the ref table — the CHECK must be replaced with a FK.
- A new enum constant was added to Java code but no Flyway migration inserts it into the corresponding `ref_*` table — the FK will reject writes at runtime.
- A migration defines `created_at` without `DEFAULT now()` on a table where the application must not supply the insert time — blocker.
- A migration defines `updated_at` on a **mutable** table without a corresponding `BEFORE UPDATE` trigger that refreshes `updated_at` — blocker.
- A timestamp column uses `TIMESTAMP` (without time zone) instead of `TIMESTAMP WITH TIME ZONE` — blocker.
- A complex repository query (multi-column filter/order/aggregate) is introduced without a matching index migration in the same change.
- A timestamp-range query in repository SQL/JPQL uses inclusive end-bounds where half-open windows are required by day/cycle logic.
- A `SUM`-based aggregate query used by service logic can return `NULL` because `COALESCE` was omitted.
