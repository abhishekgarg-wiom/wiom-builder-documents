# Enforcement Service — Dual-Track Domain Reference (Worked Example)

**Purpose:** Preserve the full **Enforcement / FPV** dual-track state model for agents building **Enforcement Service** only. For generic patterns, load **`SKILL.md`** in this folder.

**Authoritative source:** `docs/os/Enforcement_OS_v1_6_LOCKED.md` at the repository root (and related Quality / EVS docs). If this reference conflicts with the LOCKED OS, **the OS wins**.

---

## Architecture: Two parallel tracks + resolved posture

1. **Performance track** — Quality-driven (CLEAR, PATTERN_WATCH, RESTRICTED, PRE_EXIT).
2. **Integrity track (FPV)** — Evidence-driven (FPV_CLEAR, FPV_FLAGGED, FPV_SUSPENDED, FPV_TERMINATED).
3. **Precedence** — Integrity outcomes **override** performance when computing outward posture (ACTIVE / RESTRICTED / SUSPENDED / TERMINATED).

---

## Performance track (summary)

| State | Role |
|-------|------|
| CLEAR | Default good standing |
| PATTERN_WATCH | Monitoring; typically internal-only visibility |
| RESTRICTED | Active consequences (routing taper, bonus pause, etc.) |
| PRE_EXIT | Internal to Enforcement; Exit OS owns partner-facing comms; requires CI exhaustion gate for entry |

**Typical transitions (labels align with historical PT-* docs):**

- CLEAR → PATTERN_WATCH on QUAL_STATE_AT_RISK (guard: performance clear, not in recovery hold).
- PATTERN_WATCH → RESTRICTED after **E02** consecutive NON_COMPLIANT windows (OS parameter; historically P06 in some PRDs).
- RESTRICTED → PRE_EXIT after additional NON_COMPLIANT windows + **ci_exit_recommended** (INV-ENF-15 style gate).
- COMPLIANT → auto-clear performance track to CLEAR (no probation).
- RECOVERY → recovery hold: freeze counters, no escalation; always acknowledge.

**Counters:** `consecutive_non_compliant_windows` increments on defined events only; frozen when `recovery_hold = true`.

---

## Integrity track / FPV (summary)

| State | Role |
|-------|------|
| FPV_CLEAR | No active integrity investigation |
| FPV_FLAGGED | Investigation active |
| FPV_SUSPENDED | Full suspension posture |
| FPV_TERMINATED | Irreversible terminal |

**Typical transitions:** evidence threshold → FLAGGED; EVS confirmation or timer → SUSPENDED; critical severity or extended suspension → TERMINATED; appeal / not confirmed paths → CLEAR per OS.

**Guards:** terminal state protection (no transitions out of TERMINATED); EVS determination / `determination_id` rules per OS (INV-ENF-17 style).

---

## Precedence resolution (sketch)

```java
public PostureResolution resolvePosture(String cspId) {
    PerformanceState perf = getPerformanceState(cspId);
    IntegrityState integrity = getIntegrityState(cspId);

    if (integrity == FPV_TERMINATED) return resolved(TERMINATED, INTEGRITY);
    if (integrity == FPV_SUSPENDED) return resolved(SUSPENDED, INTEGRITY);
    if (integrity == FPV_FLAGGED) return resolved(SUSPENDED, INTEGRITY);

    return switch (perf) {
        case RESTRICTED, PRE_EXIT -> resolved(RESTRICTED, PERFORMANCE);
        case PATTERN_WATCH, CLEAR -> resolved(ACTIVE, PERFORMANCE);
    };
}
```

Apply **P15-style visibility delay** only for performance-dominant postures when required by OS; integrity-dominant is immediate.

---

## Parameters (illustrative — tune names to OS)

| Id | Role |
|----|------|
| E02 / P06 style | Windows NON_COMPLIANT before PATTERN_WATCH → RESTRICTED |
| P07 style | Additional windows before RESTRICTED → PRE_EXIT |
| P08 | FPV investigation / suspension timers |
| P15 | Performance consequence visibility delay |
| P162 / P163 | Evidence / appeal windows |

Bind all via `@ConfigurationProperties` per **`config`** skill.

---

## Failure / no-op behaviors (illustrative)

- Recovery hold during escalation attempt → HTTP 200 + `LOG_RECOVERY_HOLD_ACTIVE` (expected no-op).
- Unexpected performance state for event → 200 + structured log (per OS).
- CI gate not satisfied → 200 + log; no PRE_EXIT transition.
- Missing EVS / invalid determination for FPV path → 422 or OS-mandated error code.

---

## Internal audit triggers (in-process only)

Examples: `ENFORCE_TRIGGER_AT_RISK`, `ENFORCE_TRIGGER_PATTERN_DETECTED`, `ENFORCE_TRIGGER_RESTRICTION_APPLIED`, `ENFORCE_TRIGGER_FPV_FLAGGED`, etc. — **must not** be routed through Namastack outbox; use `ApplicationEventPublisher` / AFTER_COMMIT per **`events`** and **`event-publisher`** skills.

---

*Reference only. Implement Enforcement Service from the LOCKED OS + `enforcement-build` (or equivalent) service skill, not from this file alone.*
