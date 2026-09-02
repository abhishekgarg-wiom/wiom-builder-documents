The input arguments are: $ARGUMENTS

---

## Help

If the sole argument is `help`, `-h`, or `--help`, print the following and stop immediately. Do not proceed to Step 0.

```
/dev:plan — Generate solution architecture plans from OS spec files

THIS COMMAND WRITES PLAN DOCUMENTS ONLY.
No Java, no SQL, no implementation files of any kind are generated.
Code generation is handled exclusively by /dev:implement.

USAGE
  /dev:plan <file> [file2 ...] [feature-name]

ARGUMENTS
  <file>           Path to an OS spec file (required, at least one).
                   Multiple files may be provided; each produces one service plan.
  [feature-name]   Short kebab-case label grouping all service plans (optional).
                   If omitted it is derived from the filename(s). Must be the
                   last argument and must NOT resolve to a file on disk.

OPTIONS
  help | -h | --help     Show this help and exit.
  --dry-run | -n         Show what would be generated — spec extraction summary, file paths,
                         AC count — without writing any file. Does not enter plan-mode loop.

OUTPUT  (plan documents only — no code)
  For every input file:
    services/<service>/docs/plans/<feature-name>-plan.md   ← solution architecture plan
  One shared file:
    docs/plans/<feature-name>/feature-plan.md              ← feature overview

NEXT STEP
  To generate code from a plan:
    /dev:implement services/<service>/docs/plans/<feature-name>-plan.md

EXAMPLES
  /dev:plan os/Compensation_OS_v2.md
  /dev:plan os/Compensation_OS_v2.md csp-onboarding
  /dev:plan os/Compensation_OS_v2.md os/Quality_OS_v1.md csp-onboarding
  /dev:plan os/Compensation_OS_v2.md os/Quality_OS_v1.md os/Enforcement_OS_v1.md

NOTES
  • Runs in plan mode — nothing is written until you confirm with "yes".
  • After saving, prints the exact /dev:implement path to run next.
  • --dry-run skips the plan-mode loop entirely; nothing is written.
```

---

> **⚠️ PLAN MODE RULES — MANDATORY**
>
> **Scope:** This command produces plan documents (`.md` files) ONLY.
> It MUST NOT generate Java, SQL, YAML, or any other implementation file.
> Code generation belongs exclusively to `/dev:implement`.
>
> **Write gate:** Nothing is written until the user explicitly says "yes".
> - Do NOT write any file before confirmation.
> - Do NOT exit plan mode between steps — stay in the read/discuss loop.
> - The ONLY write action is Step 5 (save plan `.md` files after "yes" in Step 4b).
> - If the user asks questions, requests changes, or says "no" — revise the draft and re-present. Never save.

---

## Step 0 — Parse arguments

Arguments are space-separated. Each argument is either a file path, the feature name, or a flag.

**Step 0a — Strip flags first**

Before processing file paths, scan all arguments for flags:
- `--dry-run` or `-n` → set `DRY_RUN=true`, remove from argument list
- `--help` / `-h` / `help` → already handled above

**Rules (applied to remaining arguments after flag stripping):**
- Try to resolve each argument as a file path on disk (via `ls <arg> 2>/dev/null`).
- Every argument that resolves to an existing file → **input file list**.
- The last argument that does NOT resolve to a file → **feature name** (optional).
- All other non-file arguments → error.

**Valid forms:**
```
/dev:plan <file1>
/dev:plan <file1> <file2> ...
/dev:plan <file1> [feature-name]
/dev:plan <file1> <file2> ... [feature-name]
/dev:plan --dry-run <file1> [feature-name]
/dev:plan <file1> [feature-name] --dry-run
```

**Examples:**
```
/dev:plan os/Compensation_OS_v2.md
/dev:plan os/Compensation_OS_v2.md csp-onboarding
/dev:plan --dry-run os/Compensation_OS_v2.md os/Quality_OS_v1.md csp-onboarding
/dev:plan os/Compensation_OS_v2.md os/Quality_OS_v1.md os/Enforcement_OS_v1.md
```

**Errors — stop immediately:**
- No arguments given → print usage above and stop.
- Zero arguments resolve to existing files → print error listing which paths were not found, stop.
- More than one non-file argument → print error (only one feature name allowed), stop.

After parsing, print the resolved input list:
```
Input files  : os/Compensation_OS_v2.md
               os/Quality_OS_v1.md
Feature name : csp-onboarding  (or "will be derived in Step 2a")
Mode         : DRY RUN — no files will be written
```
(Omit the `Mode` line when `DRY_RUN=false`.)

---

## Step 1 — Read all input files

Read each input file in full. Do not assume format — each may be a LOCKED OS spec, an amendment, a PRD YAML, or any other markdown document. Process them independently; do not merge their contents.

---

## Step 2 — Identify the service for each file

Repeat this for every input file independently.

1. **From the filename** — extract the service keyword:
   - `Compensation_OS_*` → `compensation` → `services/csp-compensation-service/`
   - `Asset_Custody_OS_*` → `asset-custody` → `services/csp-asset-custody-service/`
   - `Exit_OS_*` → `exit` → `services/csp-exit-service/`
   - `Quality_OS_*` → `quality` → `services/csp-quality-service/`
   - `Enforcement_OS_*` → `enforcement` → `services/csp-enforcement-service/`
   - `Capacity_Coverage_OS_*` → `capacity-coverage` → `services/csp-capacity-coverage-service/`
   - `Connection_Lifecycle_OS_*` → `connection-lifecycle` → `services/csp-connection-lifecycle-service/`
   - `Demand_Allocation_OS_*` → `demand-allocation` → `services/csp-demand-allocation-service/`
   - `Customer_Access*` → `customer-access` → `services/csp-customer-access-service/`
   - `Support_Resolution_OS_*` → `support-resolution` → `services/csp-support-resolution-service/`
   - `Payment_Settlement_OS_*` → `payment-settlement` → `services/csp-payment-settlement-service/`
   - `Visibility_OS_*` → `visibility` → `services/csp-visibility-service/`
   - `Capability_Intervention_OS_*` → `capability-intervention` → `services/csp-capability-intervention-svc/`

2. **If service cannot be identified from filename**: scan the file content for service name mentions, list candidate service directories from `services/`, and ask the user to confirm before proceeding.

3. **Derive the Java package** from the service folder name:
   - `csp-compensation-service` → package root `io.wiom.csp.compensation_service`
   - Replace `-` with `_` in the service name segment.

4. **Duplicate check**: if two input files resolve to the same service folder, stop and ask the user to clarify — one plan file per service per invocation.

---

## Step 2a — Derive the feature name

One feature name applies to all input files in this invocation. Derive it using the first source that applies:

1. **Explicit argument** — the non-file argument the user passed (if any).
2. **Single input file** — derive from the OS filename, stripping version suffixes:
   - `Compensation_OS_v2.4.md` → `compensation`
   - `Quality_OS_v3.1.6_amendment.md` → `quality-v3-amendment`
3. **Multiple input files, no explicit name** — ask the user:
   ```
   Multiple OS files provided. What feature name should group these plans?
   (e.g. csp-onboarding, payment-settlement-v2, enforcement-amendment)
   ```

The feature name becomes the plan filename prefix. Keep it short, lowercase, hyphenated; include a version only when the OS is explicitly an amendment or versioned deliverable.

---

## Step 3 — Extract from each spec

For every input file, extract independently:

- **Service name** (§1 title or first heading)
- **States** — all states defined in state machine sections (§4 or equivalent)
- **State transitions** — from/to/trigger/guard for each
- **Domain entities** — tables / aggregates the service owns
- **Enums** — all enum types (needed for `ref_` migration tables)
- **Consumed events** — inbound events the service handles
- **Emitted events** — outbound events the service publishes
- **Key invariants** — INV-XXX-NN identifiers with brief description
- **External dependencies** — other services called or consumed from
- **Open questions / ambiguities** — anything marked TBD, provisional, or unclear

If a file is an amendment, note that the plan covers only the delta and reference the base OS file by name in that plan's header.

---

## Step 3a — Check which files already exist (per service)

For every service, check each generated file path on the filesystem:

```bash
ls services/<service-folder>/<relative-file-path> 2>/dev/null && echo EXISTS || echo NEW
```

Run all checks for all services before rendering anything. Record per file:
- `✅ EXISTING` — already present on disk
- `⬜ NEW` — does not exist yet

**Special case:** If a service folder itself does not exist, mark every file `⬜ NEW` and note:
```
> ⚠️ Service module not yet scaffolded — all files are new.
```

---

## Step 3b — Gap analysis (run before building the plan)

Before drafting the plan, cross-reference the spec against the live codebase to find coverage gaps. Run this for every service independently. Surface findings in the plan's **Open Questions** section and promote any critical gaps to new `⬜ NEW` plan entries.

### 3b-1 — Resolve-path completeness

Identify every method in `application/impl/` that transitions an entity to a terminal or resolved state. For each such method, verify it writes every field the spec declares must be set atomically on that transition.

```bash
# Find all impl files that write key spec-mandated fields
grep -rn "setStatus\|setState" services/<service-folder>/src/main/java/.../application/impl/ \
  | grep -i "RESOLVED\|COMPLETED\|CLOSED\|terminal" | sort -u
```

For each matching method: check whether the other spec-mandated fields (e.g. `within_tat`, `sla_at`, `resolution_minutes`) are also written in the same transaction. If any field is missing in any code path — flag as a **critical gap**.

### 3b-2 — Invariant → test coverage

For every `INV-XXX-NN` identifier found in the spec (Step 3), check whether a test exists that explicitly exercises it:

```bash
grep -rn "INV-<id>\|<invariant-description-keyword>" \
  services/<service-folder>/src/test/java/ 2>/dev/null
```

Flag any invariant with no matching test as a **missing test gap**.

### 3b-3 — Spec acceptance criteria audit

For each acceptance criterion listed in the spec (`acceptance_criteria` block or equivalent), determine:
- Whether it is covered by an existing test.
- Whether it requires a cross-service check (e.g. a conformance query or QA test).

Flag uncovered criteria as gaps in the plan.

### 3b-4 — Cross-service dependency completeness

For each downstream consumer of an event or field added by this spec, grep the downstream service to determine whether it already reads the new field:

```bash
grep -rn "<new-field-name>" services/<downstream-service>/src/main/java/ 2>/dev/null | head -20
```

If a downstream service is listed in the spec's `cross_service_contract` but does NOT consume the new field — flag as a **cross-service gap** and note that a separate plan is needed for that service.

### 3b-5 — Backfill and migration safety

If the spec includes a `backfill_posture` or similar block, verify:
- A backfill runner / migration exists in the codebase.
- It has a rate-limit or batch cap to prevent flooding (grep for batch, limit, rate).
- It handles the "past-due" case correctly.

Flag missing guards as gaps.

### 3b-6 — Gap report output

After running the checks above, append a **Gap Analysis** section to the plan draft:

```markdown
## Gap Analysis

> Auto-generated by /dev:plan Step 3b. Resolve critical gaps before implementing.

| # | Severity | Gap | Action |
|---|----------|-----|--------|
| GAP-1 | 🔴 Critical | <description> | Add ⬜ NEW entry / separate plan / fix before deploy |
| GAP-2 | 🟡 Medium  | <description> | Add test / update plan |
| GAP-3 | 🟢 Low     | <description> | Plan note / typo fix |
```

- **🔴 Critical** — gap means the spec goal cannot be met end-to-end (missing cross-service consumer, unguarded flood risk, resolve path missing mandatory field write). Promote to `⬜ NEW` plan entry or create a sibling service plan.
- **🟡 Medium** — gap means an invariant or acceptance criterion has no test coverage, or a code path is partially implemented.
- **🟢 Low** — gap is cosmetic or stale metadata in the plan.

If no gaps are found, write:
```markdown
## Gap Analysis
> No gaps found — all spec invariants, acceptance criteria, and cross-service contracts are covered.
```

---

## Step 3c — Reuse scan (run before building the plan)

Before drafting the plan, search the existing codebase for code that can be reused or referenced instead of written from scratch. This prevents duplication and keeps the plan grounded in what already works.

Run the following checks for every service being planned.

### 3c-1 — Shared libraries

Scan `services/shared-libs/` for utilities relevant to this feature:

```bash
find services/shared-libs/ -name "*.java" | xargs grep -l "<keyword-from-spec>" 2>/dev/null
```

Keywords to try: domain terms from the spec (e.g. `WorkingClock`, `Outbox`, `Idempotency`, `EventSender`, `RegistryRouting`, `CheckPermission`, `PartitionKey`).

Note any shared-lib class that should be imported rather than reimplemented.

### 3c-2 — Similar implementations in sibling services

For each key concept in the spec (state machine, calculator, event publisher, backfill runner, guard), grep other services for an existing implementation:

```bash
grep -rn "<ConceptKeyword>" services/*/src/main/java/ \
  --include="*.java" -l 2>/dev/null | grep -v "<target-service>"
```

For each match, read the found file briefly and judge whether:
- ✅ **Direct reuse** — the class can be imported as-is (shared-lib or identical logic)
- 🔁 **Reference pattern** — the existing implementation is the canonical pattern to follow (copy structure, not the class)
- ⚠️ **Diverges** — the existing impl handles a different domain; note why it cannot be reused

### 3c-3 — Existing migration patterns

Check if similar Flyway migrations already exist in the target service or siblings:

```bash
find services/<service-folder>/src/main/resources/db/migration/ -name "*.sql" | sort
grep -l "<table-or-column-keyword>" services/*/src/main/resources/db/migration/*.sql 2>/dev/null
```

Note the highest existing version number (`VN`) so new migrations are numbered correctly.
Identify any existing `ref_<enum>` tables, audit triggers, or processed_events tables that are already present and do not need to be recreated.

### 3c-4 — Existing event record patterns

For each event the spec says this service should emit or consume, check if a record/class already exists:

```bash
grep -rn "<EVENT_NAME>\|<EventClassName>" services/*/src/main/java/ \
  --include="*.java" -l 2>/dev/null
```

If an event record already exists in another service, note its exact package and field structure so the plan can reference it as the canonical wire contract.

### 3c-5 — Reuse report output

Append a **Reuse Opportunities** section to the plan draft. For every item found:

```markdown
## Reuse Opportunities

> Identified by /dev:plan Step 3c. Use these before writing new code.

| # | Type | Existing artifact | Located in | Reuse verdict | Notes |
|---|------|------------------|------------|---------------|-------|
| R-01 | Direct reuse | `<ClassName>.java` | `services/<service>/...` | ✅ Import as-is | <why — same logic, shared lib> |
| R-02 | Reference pattern | `<ClassName>.java` | `services/<service>/...` | 🔁 Copy structure | <what to adapt> |
| R-03 | Partial reuse | `<ClassName>.java` | `services/<service>/...` | ⚠️ Diverges | <why it cannot be reused directly> |
```

If nothing reusable is found:
```markdown
## Reuse Opportunities
> No existing code identified for reuse — all planned files are net-new.
```

Promote every ✅ **Direct reuse** finding into the Phase 10 implementation file table as `♻️ REUSE` (instead of `⬜ NEW`) so the implementer knows to import rather than recreate.

---

## Step 4 — Build one draft plan per service (do NOT save yet)

Build one solution architecture plan in memory per input file using the template below.
Fill all `<placeholders>` with real values from the spec. Do not leave any placeholder unfilled — if data is not in the spec, write `# not specified in source file`.

When multiple input files are provided, print all draft plans sequentially before asking for confirmation.

**This step produces text only — no files are written, no code is generated.**

---

## Plan template

```markdown
# Solution Architecture Plan: <Service Name> — <Feature>

> **Source spec:** <exact-relative-path-of-input-file>
> **Date:** <today-YYYY-MM-DD>
> **Feature:** <feature-name>
> **Service:** `services/<service-folder>/`
> **Package:** `io.wiom.csp.<package_root>`
> **Plan path:** `services/<service-folder>/docs/plans/<feature-name>-plan.md`
> **Type:** Full service build | Amendment (delta only over <base-spec>)

---

## 1. Problem Statement

> What business or system problem does this solve? Why is it needed now?

<2–4 sentences from the spec's `motivating_problem` or equivalent. Be concrete — name the metric, failure mode, or customer impact.>

---

## 2. Solution Overview

> High-level approach. What this service does, what it owns, and what it deliberately does NOT do.

**Owns:** <primary aggregate / domain entity>
**Does not own:** <explicit constitutional boundaries — data owned by other services this service only reads>

**Key design decisions:**
- <Decision 1 and rationale — e.g. "sla_at stamped at CLASSIFIED and never mutated — forward-effective semantics prevent retroactive SLA verdict tampering">
- <Decision 2 and rationale>
- <Decision N>

---

## 3. State Machine Design

> Every state, every valid transition, every guard. This is the authoritative behavioural contract.

> **MUST HAVE:** Every state in the spec is listed. Every transition has a trigger, a guard, and the event it emits. Terminal states are explicitly marked — no action may be taken on a terminal aggregate.

**Aggregate:** `<EntityName>`
**Initial state:** `<STATE>`
**Terminal states:** `<STATE_A>`, `<STATE_B>`

```
<FROM_STATE>
  ├─ <TRIGGER> [guard: <condition>] → <TO_STATE>  (emits: <EVENT>)
  └─ <TRIGGER> [guard: <condition>] → <TO_STATE>  (emits: <EVENT>)

<FROM_STATE>
  └─ ...
```

**Guards table:**

| Guard ID | Applies to | Condition | On violation |
|----------|-----------|-----------|--------------|
| GUARD-01 | <action> | <condition from spec> | <error code / HTTP status> |

**Transient states** (auto-chained by gateway, never observed by CSP):
- `<STATE>` — <reason>

---

## 4. Data Model

> Schema design decisions. Every new table and column with rationale.

> **MUST HAVE:** Every domain enum has a `ref_<enum_name>` Flyway migration table. Every aggregate has a `version BIGINT NOT NULL` column for optimistic locking. All migrations are additive-only (no column drops, no type changes on existing columns). Backfill strategy documented if any column is added to a table with existing rows.

### 4.1 Primary aggregate table: `<table_name>`

| Column | Type | Nullable | Purpose & design rationale |
|--------|------|----------|---------------------------|
| `<col>` | `<type>` | Y/N | <why this type, why nullable/not, any constraints> |

**Optimistic locking:** `version BIGINT NOT NULL` — prevents lost-update under concurrent state transitions.
**Indexes:** <list partial/composite indexes and why each one is needed>

### 4.2 Supporting tables

| Table | Purpose |
|-------|---------|
| `processed_events` | Idempotency — prevents duplicate event processing |
| `<other_table>` | <purpose> |

### 4.3 Migration plan

| Migration | Change | Rationale |
|-----------|--------|-----------|
| `V<N>__<name>.sql` | <what changes> | <why safe / reversible / additive only> |

**Backfill strategy** (if applicable):
> <How in-flight rows are handled at deploy time. Batch size, flood guard, past-due handling.>

---

## 5. Event Architecture

> What this service consumes, what it emits, and the delivery guarantee for each.

> **MUST HAVE:** Every consumed event has an idempotency key recorded to `processed_events` before any state mutation. Every emitted event is written to the outbox in the SAME transaction as the state change (BEFORE_COMMIT listener) — never fire-and-forget. Every new payload field added to an existing event is listed here with the consumer contract (what the downstream service MUST do and MUST NOT do with it).

### 5.1 Consumed events

| Event | Source service | Trigger action | Idempotency key |
|-------|---------------|----------------|-----------------|
| `<EVENT_NAME>` | `<service>` | <what happens in this service> | `<field used as dedup key>` |

### 5.2 Emitted events

| Event | Trigger | Consumers | Outbox partition key |
|-------|---------|-----------|---------------------|
| `<EVENT_NAME>` | <state transition or action> | <downstream service(s)> | `<partition key format>` |

**Key payload fields added/changed by this feature:**

| Event | Field | Type | Consumer contract |
|-------|-------|------|-------------------|
| `<EVENT>` | `<field>` | `<type>` | <what the consumer MUST do with it, and what it MUST NOT do> |

### 5.3 Delivery guarantee

All emitted events use the **transactional outbox pattern**:
1. State mutation + outbox record written in a **single DB transaction** (BEFORE_COMMIT listener).
2. Outbox handler dispatches to registry after commit (AFTER_COMMIT listener).
3. At-least-once delivery — consumers must be idempotent.

---

## 6. API Surface

> Every endpoint this service exposes. Auth model and request/response contracts.

> **MUST HAVE:** Every non-public endpoint has `@CheckPermission`. Every event handler endpoint validates the registry dispatch token. `/public/health` returns exactly `"service is up and running"`. All input is validated at the controller boundary — never in domain or service layer.

### 6.1 Inbound event endpoints (CEF v2.0 routed)

| Method | Path | Auth | Handled event | Response |
|--------|------|------|---------------|----------|
| POST | `/events/<slug>` | REGISTRY_DISPATCH_TOKEN | `<EVENT_NAME>` | 200 OK / 409 duplicate |

### 6.2 CSP-facing action endpoints

| Method | Path | Auth | Action | Guard |
|--------|------|------|--------|-------|
| POST | `/api/<resource>/{id}/actions/<action>` | CSP JWT | `<ACTION>` | <guard applied> |

### 6.3 Service-to-service read endpoints

| Method | Path | Auth | Returns | Consumer |
|--------|------|------|---------|----------|
| GET | `/<prefix>/csp/{csp_id}/<resource>` | SERVICE_JWT | <response shape> | <service> |

### 6.4 Internal scheduler callbacks

| Method | Path | Auth | Trigger | Handler |
|--------|------|------|---------|---------|
| POST | `/internal/<callback>` | BEARER | <timer type> | <what fires> |

---

## 7. Service Dependency Map

> Every upstream producer and downstream consumer. Constitutional boundaries.

> **MUST HAVE:** Every downstream consumer of a new event field is identified and either (a) confirmed to already consume it, or (b) flagged as a 🔴 Critical gap requiring a sibling service plan. Constitutional boundaries are listed explicitly — if this service reads data owned by another OS, it must never emit events that mutate it.

```
Upstream (this service consumes)
  <source-service>  ──[EVENT_NAME]──►  <this service>
  <source-service>  ──[HTTP GET]──►   <this service>

Downstream (this service feeds)
  <this service>  ──[EVENT_NAME]──►  <consumer-service>
  <this service>  ──[HTTP response]──►  <consumer-service>
```

**Constitutional boundaries — this service MUST NOT:**
- <Boundary 1 — e.g. "modify complaint state in SR OS">
- <Boundary 2>

**Cross-service contracts (spec-mandated field propagation):**

| This service produces | Field | Downstream service | Field consumed as | Required by |
|-----------------------|-------|--------------------|-------------------|-------------|
| `<EVENT>` | `<field>` | `<service>` | `<field name there>` | `<INV-ID>` |

---

## 8. Non-Functional Design

> **MUST HAVE:** All four subsections (idempotency, optimistic locking, parameter binding, scheduling) are completed. Any missing SSM parameter that blocks startup is flagged as a deploy blocker here. No hardcoded durations — all thresholds come from `@ConfigurationProperties`.

### 8.1 Idempotency

Every inbound event handler records an idempotency key to `processed_events` before mutating state. Duplicate deliveries return success without re-processing.

| Handler | Idempotency key format |
|---------|----------------------|
| `<EVENT_NAME>` | `<format>` |

### 8.2 Concurrency & optimistic locking

Aggregate entity uses `@Version` for optimistic locking. Concurrent mutations retry up to `<N>` times with exponential backoff. If all retries fail → 409 Conflict.

### 8.3 Business parameter binding

All threshold values are runtime-configurable via AWS Parameter Store. No hardcoded durations.

| Parameter | SSM path | Default | Used for |
|-----------|----------|---------|---------|
| `<PARAM>` | `/prod/<service>/<PARAM>` | `<value>` | <purpose> |

**Deploy blocker:** <any parameter missing from prod SSM — flag here>

### 8.4 Scheduling (if applicable)

> How time-based triggers (URGENT, OVERDUE, Tier 1) are managed.

- Timers registered: <when and what fires>
- Timers cancelled: <on which transitions — must match spec `must_cancel_on` list>
- Idempotency: <how duplicate timer fires are handled>

---

## 9. Test Strategy

> What to test and why — not just a list of files.

> **MUST HAVE:** State machine tests cover every valid AND invalid transition (not just the happy path). Every guard has at least one passing case and one failing case. Integration tests use real PostgreSQL via TestContainers — never H2. No `@Transactional` at the integration test class level. Every spec invariant (`INV-XXX-NN`) maps to at least one test method. No `TestRestTemplate` (removed in Spring Boot 4.x) — use `RestTestClient`.

### 9.1 Unit tests — state machine & guards

**Goal:** Every valid transition succeeds; every invalid transition returns the correct error code.

| Test class | What it asserts |
|-----------|----------------|
| `<Entity>StateMachineTest` | All transitions in §3 — valid paths and guard rejections |
| `<Entity>GuardsTest` | Every guard: one passing case + one failing case per guard |

### 9.2 Unit tests — domain logic

| Test class | What it asserts |
|-----------|----------------|
| `<Logic>Test` | <specific business rule from spec> |

### 9.3 Integration tests — real DB write paths

**Goal:** Verify atomic writes, immutability invariants, and schedule lifecycle on the real PostgreSQL schema.

| Test ID | Invariant | Scenario | Assert |
|---------|-----------|----------|--------|
| IT-01 | <INV-ID> | <setup> | <what must hold on the DB row> |

### 9.4 Serialization tests

**Goal:** Event wire contracts match consumer expectations — field names, null handling, enum values.

| Test class | Event | Asserts |
|-----------|-------|---------|
| `<Event>SerializationTest` | `<EVENT_NAME>` | <field presence, null cases> |

---

## 10. Implementation Phases

> Ordered delivery sequence. Each phase must compile before the next begins.

> **MUST HAVE:** Phases are implemented in order 1→7. `mvn compile` passes after every phase before the next starts. Tests are co-generated with production code — never as a separate later pass. No TODO stubs, no dummy returns in any committed file.

| Phase | Deliverables | Compile gate |
|-------|-------------|--------------|
| 1 — Schema | <migration files> | — |
| 2 — Domain model | <state machine, guards, event records, enums> | `mvn compile` |
| 3 — Persistence | <JPA entities, repositories> | `mvn compile` |
| 4 — Config & messaging | <parameters, outbox, registry wiring> | `mvn compile` |
| 5 — Application logic | <service interfaces + impls> | `mvn compile` |
| 6 — API layer | <controllers, auth, health> | `mvn compile` |
| 7 — Tests | <unit + integration> | `mvn test` |

**File inventory** (implementation reference, not the primary design):

<For each phase, list ✅ EXISTING, ⬜ NEW, and ♻️ REUSE files in a compact table. The file list is supporting evidence — the sections above are the architecture.>

| Status | File | Notes |
|--------|------|-------|
| ✅ EXISTING | `<path>` | Already on disk — do not overwrite |
| ⬜ NEW | `<path>` | Does not exist yet — create from scratch |
| ♻️ REUSE | `<path>` | Import or copy from `<source>` identified in §Reuse Opportunities |

---

## 11. Reuse Opportunities

> Auto-generated by /dev:plan Step 3c. Use these before writing new code.

| # | Type | Existing artifact | Located in | Verdict | Notes |
|---|------|------------------|------------|---------|-------|
| R-01 | ✅ / 🔁 / ⚠️ | `<ClassName>` | `services/<service>/...` | <verdict> | <notes> |

---

## 12. Key Invariants → Test Map

> **MUST HAVE:** Every `INV-XXX-NN` from the spec appears in this table with a named test method. Any invariant without a test is a 🟡 Medium gap in §14.

| Invariant | Statement (from spec) | Tested in |
|-----------|----------------------|-----------|
| `<INV-ID>` | <exact invariant text> | `<TestClass>#<method>` |

---

## 13. Open Questions

> Resolve these before implementation begins. Unresolved questions here = risk to go-live.

> **MUST HAVE:** Every TBD, provisional value, and cross-team dependency from the spec appears here. Each question names the owner and what unblocks it. No question remains as "TBD" at implementation start.

- [ ] <Question — be specific about who owns the answer and what unblocks it>

---

## 14. Gap Analysis

> Auto-generated by /dev:plan Step 3b. Critical gaps block the feature's stated outcome.

> **MUST HAVE:** Every 🔴 Critical gap is escalated to a sibling service plan or a `⬜ NEW` entry in this plan before implementation begins. No feature ships with an unresolved 🔴 gap — the stated spec goal cannot be met end-to-end if one exists.

| # | Severity | Gap | Affected invariant | Action |
|---|----------|-----|--------------------|--------|
| GAP-1 | 🔴 Critical | <description> | <INV-ID> | <create sibling plan / add ⬜ NEW entry / fix before deploy> |
| GAP-2 | 🟡 Medium | <description> | <INV-ID> | <add test / update plan> |
| GAP-3 | 🟢 Low | <description> | — | <plan note / typo fix> |
```

---

## Step 4a — Dry-run output (only when DRY_RUN=true)

If `DRY_RUN=true`, print the following summary and **stop immediately — do not write any file, do not enter the plan-mode loop**:

```
DRY RUN — /dev:plan
════════════════════════════════════════════════════════
No files will be written. This is a preview only.

Input files   : <file1>, <file2>, ...
Feature name  : <feature-name>

Services detected:
  <service1-folder>  (from <input-file1>)
  <service2-folder>  (from <input-file2>)

Files that WOULD be created:
  services/<service1-folder>/docs/plans/<feature-name>-plan.md   [NEW]
  services/<service2-folder>/docs/plans/<feature-name>-plan.md   [NEW]
  docs/plans/<feature-name>/feature-plan.md                      [NEW / APPEND]
  docs/plans/<feature-name>/<feature-name>-test-cases.md         [NEW / APPEND]

Acceptance criteria extracted (for test-cases.md):
  <service1>: N criteria  (B.R.1, B.R.2, ..., B.A.1)
  <service2>: N criteria  (B.R.1, ...)

Gap analysis preview:
  🔴 Critical: N gaps
  🟡 Medium  : N gaps
  🟢 Low     : N gaps

Reuse opportunities found: N

To generate these files, run without --dry-run:
  /dev:plan <original-arguments-without-dry-run-flag>
════════════════════════════════════════════════════════
```

Mark files as `[NEW]` if they do not exist on disk, `[APPEND]` if they already exist and new content would be added, or `[UNCHANGED]` if no changes would be made.

---

## Step 4b — Confirm with user (plan mode loop)

1. Print all draft plans to the conversation (one after another, clearly separated by a heading).
2. Ask:
   ```
   Do these plans look correct? Reply "yes" to save all of them, or tell me what to change.

   Will be saved to:
     services/<service1-folder>/docs/plans/<feature-name>-plan.md
     services/<service2-folder>/docs/plans/<feature-name>-plan.md
     ...
     docs/plans/<feature-name>/feature-plan.md
     docs/plans/<feature-name>/<feature-name>-test-cases.md   ← test case file for /dev:run-test
   ```
3. **Remain in plan mode. Do not write or execute anything.**
   - **yes** → proceed to Step 5.
   - Requests changes to one plan → update that plan in memory, reprint only the changed plan with a note on which changed, then re-ask for all.
   - **no** without specifics → ask what to change, do not guess.
   - Question about the plans → answer it, then re-ask.
   - **Repeat indefinitely** until explicit "yes".

---

## Step 5 — Save plan documents (only after user confirms)

**Writes plan `.md` files only. No Java, SQL, or implementation files.**

Repeat steps 5a–5b for every service in the input list, in the order the files were passed. Then run 5c once for the feature overview.

### 5a — Ensure directories exist

```bash
mkdir -p services/<service-folder>/docs/plans
mkdir -p docs/plans/<feature-name>
```

### 5b — Write the canonical service plan

Write the confirmed plan to:
```
services/<service-folder>/docs/plans/<feature-name>-plan.md
```

This is the path the `/dev:implement` command reads.

### 5c — Create or update the feature overview

Check if `docs/plans/<feature-name>/feature-plan.md` already exists.

**If it does not exist**, create it:

```markdown
# Feature Plan: <feature-name>

> **Created:** <today-YYYY-MM-DD>
> **Source OS(es):** <comma-separated list of all input file paths>

## Overview

<1–3 sentence description of the feature derived from the OS specs>

---

## Services in this Feature

| Service | Plan file | Status |
|---------|-----------|--------|
| <service1-name> | [<feature-name>-plan.md](../../services/<service1-folder>/docs/plans/<feature-name>-plan.md) | ⬜ Planned |
| <service2-name> | [<feature-name>-plan.md](../../services/<service2-folder>/docs/plans/<feature-name>-plan.md) | ⬜ Planned |

---

## Implementation Order

> Listed in dependency order — implement services that emit events before the services that consume them.

1. <service-name> — `services/<service-folder>/docs/plans/<feature-name>-plan.md`

---

## Cross-Feature Dependencies

| This feature consumes | From feature |
|-----------------------|--------------|
| <event or API> | <other-feature-name> |

---

## QA Test Cases

[<feature-name>-test-cases.md](./<feature-name>-test-cases.md) — acceptance criteria for `/dev:run-test`
```

**If it already exists**, append each new service row to the `## Services in this Feature` table and add each to the `## Implementation Order` list. Do not duplicate rows for services already listed.

Also ensure the `## QA Test Cases` section exists in the file. If it is missing (older feature-plan.md), append it at the end pointing to the test-cases file.

### 5d — Generate test case file for /dev:run-test

Generate one test case markdown file alongside `feature-plan.md` at:
```
docs/plans/<feature-name>/<feature-name>-test-cases.md
```

If multiple services are in the input list, generate one combined file. Each service's acceptance criteria appear under a `## Service: <service-folder>` sub-section.

If the file already exists: append new AC blocks — do not overwrite existing ones.

#### 5d-1 — Extract acceptance criteria from the spec

From the data gathered in Step 3, identify every acceptance criterion. Sources to check in the spec (in order of preference):

1. Explicit `acceptance_criteria` YAML block or `## Acceptance Criteria` section
2. Business Rules (`B.R.N`) — each rule becomes one AC
3. Business Actions (`B.A.N`) — each action with observable outcome becomes one AC
4. Invariants (`INV-XXX-NN`) where the spec describes a condition that can be observed in QA

For each AC, extract or derive:
- **`ac_id`** — use the spec's own ID if present (`AC-01`, `B.R.1`, etc.); otherwise assign sequentially `AC-01`, `AC-02`, ...
- **`br_ref`** — the business rule or invariant ref (e.g. `B.R.2`, `INV-SRS-03`)
- **`title`** — one-line description of the behaviour being tested
- **`given`** — precondition (system state or data that must exist before the check)
- **`when`** — the action or trigger that initiates the scenario
- **`then`** — list of observable outcomes
- **`e2e_checks`** — derived from the "then" outcomes (see §5d-2 below)
- **`unit_tests`** — TC references from the plan's §9 Test Strategy table that cover this AC

#### 5d-2 — Derive E2E checks from each "Then" outcome

For every "then" outcome, translate it into a concrete, observable check using these rules:

| Outcome type | Check form |
|---|---|
| DB column must equal X | `DB: <table_name> WHERE <id_col>=<placeholder_id> — assert <column>=<value> [evidence: <table_name>]` |
| Event must be emitted / log must appear | `Log: Datadog — service:<service-folder> keyword "<log-keyword>" must appear [evidence: service:<service-folder>]` |
| HTTP endpoint must return N | `HTTP: <METHOD> <path> → expect HTTP <status> [evidence: <endpoint>]` |
| Timer / schedule must be created | `DB/Cloud: <schedule-name-pattern> schedule created for <entity-id> [evidence: <scheduler-table-or-aws>]` |
| Timer / schedule must be cancelled | `DB/Cloud: <schedule-name-pattern> schedule deleted [evidence: <scheduler-table-or-aws>]` |
| State must transition to X | `DB: <aggregate-table> WHERE id=<placeholder_id> — assert state=<STATE> [evidence: <aggregate-table>]` |
| Counter/version must increment | `DB: <aggregate-table> WHERE id=<placeholder_id> — assert <version_col>=<expected> [evidence: <aggregate-table>]` |
| No action (suppressed) | `DB: <aggregate-table> WHERE id=<placeholder_id> — assert no new <log-table> row for this event [evidence: <log-table>]` |

Use real table names from the plan's §4 Data Model section. For any table not yet known, write `<table_name>` as a placeholder — the user fills it in.

Use `<placeholder_id>` for entity IDs — the user replaces these with real QA test data IDs.

Mark checks that require a prior state that cannot be observed read-only as `⏸ GATED — requires <dependency>`.

#### 5d-3 — Map unit test TCs

From the plan's §9 Test Strategy and §12 Invariant→Test Map, find TC references for each AC:
- Match by spec ref (`B.R.2` in plan §12 → this AC's `unit_tests` list)
- Use the exact test method name from the plan table (e.g. `createCandidate_schedulesNudge30MinAnchoredToIntake`)
- List as `TC-NN — <method-name>` per line

#### 5d-4 — Write the test case file

Use this exact structure:

```markdown
# Test Suite: <Feature display name>
## Service: <service-folder>
## Spec: <spec-file-name-without-path>
## Environment: QA
## Tester: <tester — use the invoking user's email from the userEmail memory entry; no hardcoded fallback>

---

## Infrastructure
<!-- Fill in before running /dev:run-test -->
- QA base URL: https://<service>-qa.i2e1agents.in
- Auth: Bearer token (CSP_OWNER role) or OPEN for internal endpoints
<!-- Add any AWS scheduler, Lambda, or other infra notes from the plan -->

---

## Test Data
<!-- Replace placeholder IDs with real QA entity IDs before running /dev:run-test -->
<!-- No data seeding — use existing QA state or trigger via real app actions -->
- <entity-type> ID: <placeholder_id>
<!-- Add one line per entity type mentioned in the spec -->

---

## Acceptance Criteria

### <ac_id> · <br_ref>
**Title**: <title>
**Given**: <given>
**When**: <when>
**Then**:
- <then-item-1>
- <then-item-2>

**E2E Checks**:
- [ ] <check-1> [evidence: <source>]
- [ ] <check-2> [evidence: <source>]

**Unit Tests**:
- TC-NN — `<method-name>` (<br_ref>)

---

<!-- Repeat for each AC -->
```

Generate every AC block without omissions. Do not collapse multiple ACs into one block — one spec rule/criterion = one AC block.

If a spec rule is explicitly marked as gated on another PRD or future feature, mark its E2E checks:
```
- [ ] ⏸ GATED — blocked on <dependency-name> shipping first
```

#### 5d-5 — Verify file saved

```bash
ls -lh docs/plans/<feature-name>/<feature-name>-test-cases.md
wc -l docs/plans/<feature-name>/<feature-name>-test-cases.md
```

Print the AC count: `Test case file: N acceptance criteria written`.

---

### 5e — Print confirmation

```
Plan documents saved  (no code generated — run /dev:implement to generate code)
───────────────────────────────────────────────────
  services/csp-compensation-service/docs/plans/<feature-name>-plan.md
  services/csp-quality-service/docs/plans/<feature-name>-plan.md
  ...
  docs/plans/<feature-name>/feature-plan.md
  docs/plans/<feature-name>/<feature-name>-test-cases.md   (N acceptance criteria)

To generate code for each service:
  /dev:implement services/csp-compensation-service/docs/plans/<feature-name>-plan.md
  /dev:implement services/csp-quality-service/docs/plans/<feature-name>-plan.md
  ...

To run QA acceptance tests after deploying to QA:
  1. Fill in real entity IDs in docs/plans/<feature-name>/<feature-name>-test-cases.md
  2. /dev:run-test docs/plans/<feature-name>/<feature-name>-test-cases.md
```
