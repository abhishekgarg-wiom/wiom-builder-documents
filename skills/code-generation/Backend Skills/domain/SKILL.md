---
name: domain
description: Implement aggregate state machines from the LOCKED OS or service-specific build skill — single-track by default, optional dual-track with precedence when the OS requires it; guards and configuration-driven thresholds
---

## CRITICAL RULES — Read Before Generating

1. **State changes ONLY through one domain choke point** — no direct `setState()` or `setStatus()` on aggregates from application code. Every transition must go through the `{Aggregate}StateMachine` (or equivalent single entry point).
2. **Every transition invokes at least one guard before the state field changes** — a transition with no guard is always a blocker.
3. **`domain/` has zero Spring/JPA imports** — it is pure Java. Any `@Component`, `@Service`, `@Entity`, or `@Transactional` inside `domain/` is a blocker. Jakarta Bean Validation on inbound event records is the only allowed exception.
4. **Thresholds and durations come from `@ConfigurationProperties`** — never hardcode numeric literals for business rules in the state machine.
5. **State enum must match the LOCKED OS exactly** — do not copy states from another service or add states not in the OS.

# Domain State Machine Skill

Use this skill when implementing **domain state machines** for any WIOM microservice.

**Authority chain:** LOCKED OS → `service-build-template` + **service-specific build skill** when one exists (e.g. `das-build`) **or** OS + companion PRD YAML per the template’s *When no service-specific build skill exists* branch → this skill (patterns only).

**When NOT to use this skill alone:** If the service has a dual-track / multi-dimensional state model (e.g. Enforcement), also load **`enforcement-domain-reference.md`** in this folder — it is the full worked example for that OS.

---

## 1. Default pattern: single-track state machine

Most services (Payment, DAS allocation lifecycle, Connection Lifecycle, Compensation, etc.) own **one state dimension per aggregate** (or clearly separated aggregates, each with its own machine).

### What to define (from OS §4 or service skill §1)

1. **State enum** — all states the entity can occupy (from OS).
2. **Transition table** — From → To → Trigger (event or API) → Guard(s) → Emission(s).
3. **Terminal states** — states from which no further business transitions occur (if any).
4. **Invariants** — which INV-* rows each transition enforces (map in service skill §11).

### Transition table template

| # | From | To | Trigger | Guard(s) | Emission |
|---|------|----|---------|----------|----------|
| T1 | `{STATE_A}` | `{STATE_B}` | `{EVENT_OR_ACTION}` | `{guard names}` | `{outbound event types}` |

### State machine class template (pure Java in `domain/`)

State mutation logic lives in **`domain/`** as pure Java (no Spring/JPA). Application services load aggregates, invoke the state machine, persist.

```java
/**
 * All legal transitions for {Aggregate}. Filled from service-specific skill §1.
 */
public final class {Aggregate}StateMachine {

    private static final Map<{Aggregate}State, Set<{Aggregate}State>> VALID =
        Map.ofEntries(
            // e.g. Map.entry({Aggregate}State.{FROM}, Set.of({Aggregate}State.{TO}, ...))
        );

    public void transition(
            {Aggregate}State current,
            {Aggregate}State target,
            TransitionContext ctx) {
        guardValidEdge(current, target);
        // invoke service-specific guards from §5 (existence, window, balance, etc.)
    }

    public void guardValidEdge({Aggregate}State from, {Aggregate}State to) {
        Set<{Aggregate}State> allowed = VALID.get(from);
        if (allowed == null || !allowed.contains(to)) {
            throw new InvalidTransitionException(
                "ERR_INVALID_TRANSITION",
                "Cannot transition from " + from + " to " + to);
        }
    }
}
```

**Rules (align with `guards` + `service-build-template`):**

- **Single choke point for lifecycle state:** No direct `setState(...)` / `setStatus(...)` on aggregates except through **one** well-defined API in `domain/` — typically a `{Aggregate}StateMachine` class, but the name may differ (`*Transitions`, `*Lifecycle`, or a dedicated domain service). What matters is **one** place reviewers can open to see all legal transitions; not every service must use the suffix `StateMachine`.
- **Every transition invokes at least one guard** before the state field changes.
- **Guards return results or throw typed domain exceptions** with structured `error_code` — see `guards` skill and `service-build-template` §5.
- **Thresholds and durations** come from `@ConfigurationProperties` — never magic numbers in the state machine.

---

## 2. Guard categories (generic)

Name and implement guards from the OS / service skill §5. Common categories:

| Category | Purpose | Typical signature |
|----------|---------|---------------------|
| **Existence** | Aggregate or child row must exist | `guardEntityExists(id)` |
| **State** | Current state must allow this operation | `guardStateIn(current, allowedSet)` |
| **Window / time** | Action within deadline or calendar window | `guardWithinWindow(deadline, clock)` |
| **Balance / quantity** | Non-negative balance, sufficient funds, etc. | `guardSufficientFunds(...)` |
| **Idempotency / duplicate** | Business-level dedupe (separate from `processed_events`) | `guardNotAlreadyApplied(...)` |
| **Secondary projection** | Upstream signal present (band, cap, flag) | `guardProjectionFresh(...)` |

Guards are **pure checks** (no side effects). Side effects belong in the application service **after** guards pass.

---

## 3. Configuration parameters (generic)

Bind OS parameters from §5 via **`@ConfigurationProperties`** (see `config` skill). Template:

```java
@ConfigurationProperties(prefix = "{api-prefix}")
@Validated
public class {Service}Properties {
    private Duration {paramName} = Duration.ofHours(1);  // P{XX} from OS
    private int {thresholdName} = 5;
    // ...
}
```

Every tunable value from the OS must appear here with a documented default and YAML key.

---

## 4. CONDITIONAL: Secondary state / bands (service-build-template §2)

Some services expose a **second dimension** of state (e.g. exposure bands, payout tiers) that is not the same as the primary aggregate lifecycle.

- Define enums, transition triggers, and recalculation timing from the OS.
- If multiple dimensions exist and **one overrides another**, document **precedence** in the service-specific build skill (e.g. “ineligible band wins over eligible band”).
- If not applicable, mark **N/A** in the service skill.

---

## 5. CONDITIONAL: Dual-track + precedence resolution

**Load this section only when** the service-specific build skill explicitly states **`dual_track: true`** (e.g. Enforcement OS).

Pattern:

1. **Two (or more) parallel state machines** on the same logical entity, defined separately in §1-style tables.
2. **No merging of internal track states** — each track evolves by its own transitions and guards.
3. **A single resolver** computes an **outward posture** or **effective mode** from all tracks using a fixed precedence rule documented in the OS (e.g. “integrity track always overrides performance track”).
4. **Downstream emissions** use the resolved value; document per OS whether delays or visibility rules apply.

**Worked reference for Enforcement Service:** see **`enforcement-domain-reference.md`** in this directory (full PT/IT tables, precedence algorithm, parameters, failure behaviors).

---

## 6. CONDITIONAL: Core algorithm beyond transitions (service-build-template §3)

If the OS defines a **multi-stage pipeline** (e.g. DAS routing), the stages are **ordered and mandatory**. Implement as a dedicated domain or application component; do not fold pipeline stages into a single state enum unless the OS models them that way.

---

## Verification Checklist

> For every item: open the named class, find the named method/annotation/field, and confirm its presence. Do not assume — read the code.

**State Machine Implementation**
- [BLOCKER] **State mutation single choke point**: grep all Java files for direct assignments to the state/status field of any aggregate entity (e.g. `entity.setStatus(`, `entity.setState(`). Any such assignment **outside** the **single** domain API that owns lifecycle transitions (often `*StateMachine`, or `*Transitions` / domain service) is a blocker.
- [BLOCKER] **Every state transition has a guard**: open the state transition choke-point type. For each `transition(...)` or equivalent method, confirm at least one guard function is called before the state is changed. A transition with no guard check is a blocker.
- [BLOCKER] **`domain/` has no Spring/JPA imports**: grep all Java files under the `domain/` package for `import org.springframework.`, `import jakarta.persistence.`, `import javax.persistence.`. Any match is a blocker — `domain/` must be pure Java.
- [ ] **State enum matches OS**: open the state enum class and compare against the **LOCKED OS** / PRD YAML / service build skill §1. Confirm every state from the OS is present and no extra states exist. States must match exactly — not copied from another service.
- [ ] **Transition table matches OS**: open the state machine class and verify each transition defined in the OS/PRD is implemented. Confirm the state machine only allows transitions defined in the OS.

**Domain Purity**
- [ ] **`domain/` has no Spring/JPA imports**: grep all Java files under the `domain/` package for `import org.springframework.`, `import jakarta.persistence.`, `import javax.persistence.`. Any match is a blocker — `domain/` must be pure Java.
- [ ] **Domain services are pure**: confirm domain service classes contain only business logic, no infrastructure concerns (no repository calls, no HTTP clients, no messaging).

**Configuration & Guards**
- [ ] **Configuration-driven thresholds**: grep domain classes for magic numbers or hardcoded thresholds. Confirm parameters used in guards come from `{Service}Properties` or method-injected config, not literals.
- [ ] **Guards enforce OS invariants**: for each invariant documented in the OS, confirm a corresponding guard function exists in the domain layer that enforces it.

**Dual-Track (if applicable)**
- [ ] **Precedence function implemented**: if the service uses dual-track state management, confirm the precedence function is implemented exactly as specified in the OS. Load **`enforcement-domain-reference.md`** only for Enforcement-style designs.
- [ ] **Track coordination**: if dual-track, confirm both tracks are properly coordinated and precedence rules are enforced.

---

*Domain skill (generic) — replaces service-specific state content with patterns; Enforcement OS detail preserved in `enforcement-domain-reference.md`.*
