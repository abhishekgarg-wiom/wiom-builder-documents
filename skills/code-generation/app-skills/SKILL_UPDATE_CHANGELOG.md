# Skill System Update Changelog

**Date:** 2026-04-17
**Trigger:** Architecture review of `feature/netbox/` revealed structural violations. Decision made to adopt feature-scoped vertical slices for all new features.

---

## What Changed and Why

### The Problem

The old skill system assumed a **horizontal layer architecture** where all feature code was distributed across shared `core/` modules:

```
OLD: Horizontal Layers
core/model/         ← ALL features' domain models (growing, unowned)
core/data/          ← ALL features' repositories (growing, merge conflicts)
core/network/       ← ALL features' ApiServices + DTOs (god files)
feature/{name}/     ← UI + ViewModel only (no data ownership)
```

This caused:
- **God files** — `NetBoxApiService.kt` grew to 328 lines (48 lines Retrofit + 280 lines DTOs)
- **No ownership** — any feature could import any other feature's models from `core/model/`
- **Slow builds** — changing one DTO in `core/network/` recompiled every feature
- **Painful feature removal** — must hunt across 4 modules to delete a feature
- **Merge conflicts** — multiple devs editing `core/data/repository/` for different features
- **Presentation logic in data layer** — repository accumulated label-key mappers and color resolvers because it was the "middle" between network and UI

### The Solution

Adopt **feature-scoped vertical slices** where each feature owns its full stack:

```
NEW: Vertical Slices
feature/{name}/
├── data/           ← API, DTOs, repository, mapper, DI (feature-private)
├── domain/         ← Domain models, errors, use cases (feature-private)
├── presentation/   ← ViewModel, UiState, screens, components
└── navigation/     ← NavGraph, routes

core/network/       ← Shared Retrofit + OkHttpClient (infra only, no feature code)
core/common/        ← Shared theme, WiomLog, WiomLabels, SessionManager
shared/{name}-api/  ← ONLY when 2+ features need same API (extracted, not preemptive)
```

---

## New Skills Added (5)

| Skill | Purpose | File |
|-------|---------|------|
| `android-feature-navigator` | **Always-injected router.** Classifies every prompt, enforces architecture gates, routes to the correct skill. Entry point for ALL feature work. | `docs/skills/android-feature-navigator/SKILL.md` |
| `android-feature-architecture` | Governs vertical slice structure, directory layout, shared module extraction rules, dependency rules, migration guide, use case rules. | `docs/skills/android-feature-architecture/SKILL.md` |
| `android-spec-to-presentation` | Given a visual spec → generates presentation layer (`UiState`, screens, components, ViewModels) + clean domain models into `feature/{name}/`. | `docs/skills/android-spec-to-presentation/SKILL.md` |
| `android-spec-to-data` | Given a surface contract/API spec → generates data layer (DTOs, `ApiService`, Repository, error model, error parser, mapper) into `feature/{name}/`. | `docs/skills/android-spec-to-data/SKILL.md` |
| `android-domain-mapping` | Bridges presentation and data. Generates final domain models, DTO-to-Domain mappers, Domain-to-UiState mappers, use cases, and a **mapping coverage report** (MAPPED/GAP/UNUSED). | `docs/skills/android-domain-mapping/SKILL.md` |

### Skill Execution Flow

```
Every prompt
    │
    ▼
android-feature-navigator (ALWAYS INJECTED)
    ├── Gate 1: Feature scope (new vs existing, vertical vs legacy)
    ├── Gate 2: Output location (never core/data, core/model for new features)
    ├── Gate 3: Shared module check
    │
    ▼ Routes to:
    ├── android-feature-architecture    → structure, shared modules, migration
    ├── android-spec-to-presentation    → visual spec → presentation + domain models
    ├── android-spec-to-data            → surface contract → data layer
    ├── android-domain-mapping          → bridges both tracks, mapping report
    └── (existing skills for non-feature work)
```

---

## Old Skills Updated (5)

### 1. `android-integrating-apis`

| Aspect | Before | After |
|--------|--------|-------|
| **Description** | "Integrates across all four layers: DTO in core/model, ApiService in core/network, Repository in core/data" | Added deprecation notice. Redirects to `android-spec-to-data` for new features. Retained for legacy modules only. |
| **Layer checklist** | `core/model/`, `core/network/`, `core/data/` | Each item now annotated with "(new features: `feature/{name}/data/...`)" |
| **Routing** | No routing — skill assumed it was always correct | Now reached only via `android-feature-navigator` when working on legacy modules |

**Why:** This skill would generate DTOs in `core/model/` and repositories in `core/data/` — the exact anti-pattern the new architecture eliminates.

---

### 2. `android-creating-screens`

| Aspect | Before | After |
|--------|--------|-------|
| **Description** | "Generates a complete Android screen" — no architecture awareness | Added routing notice. Redirects to `android-spec-to-presentation` for new features with visual specs. |
| **When to use** | Any new screen | Only for: simple Tier 3 screens without visual spec, legacy module additions, quick prototypes |

**Why:** This skill generates screens without creating domain models or enforcing vertical slice structure. New features should use `android-spec-to-presentation` which generates both presentation AND domain layers.

---

### 3. `android-designing-architecture`

| Aspect | Before | After |
|--------|--------|-------|
| **Module structure** | Only horizontal layout (`core/model`, `core/data`, `core/network`, `feature/` UI-only) | Now shows BOTH layouts: new (vertical slices) as PREFERRED, legacy (horizontal) as retained for existing code |
| **Feature template** | Single ViewModel for all screens, code in `core/` | New template: max 3 screens per ViewModel, all code in `feature/{name}/` with `data/domain/presentation/navigation/` |
| **Mandatory requirements** | 6 requirements (single ViewModel, code in core/) | 7 requirements in a comparison table showing new vs legacy patterns |
| **Hard rules** | "Feature modules never depend on other features" | Added: "New features NEVER put code in core/model/, core/data/, core/network/service/. Shared code goes in shared/{name}-api/." |

**Why:** This was the primary source of architectural direction. It told Claude to put domain models in `core/model/` and use a single ViewModel for all screens — both now identified as anti-patterns for growing projects.

---

### 4. `android-setting-up-project`

| Aspect | Before | After |
|--------|--------|-------|
| **Project structure** | Only horizontal layout | Updated to show `shared/{name}-api/` tier and mark `core/model/`, `core/data/` as LEGACY |
| **Feature modules** | "Feature UI + ViewModel (one per feature)" | "Full vertical slice: data/ + domain/ + presentation/ + navigation/" |

**Why:** This is the first skill read when bootstrapping a project. It set the architectural foundation, so it must reflect the new structure.

---

### 5. `android-debugging/MOCK_DATA_SKILL`

| Aspect | Before | After |
|--------|--------|-------|
| **Mock pattern** | UiState flag (`useMockData`) checked in ViewModel with `if/else` branches | Added **Hilt-injected mock** as preferred pattern for new features. Legacy UiState flag pattern retained for existing modules. |
| **Mock removal** | Delete scenarios, remove flags from UiState, remove if/else branches (5 steps) | New: delete `MockRepository.kt` + update Hilt module (2 steps). Legacy: same 5 steps. |
| **Rule 1** | "Check `useMockData` first" for every repo call | "Use injected repository (new) or check flag (legacy)" |

**Why:** The old pattern scattered `if (useMockData)` checks throughout every ViewModel method. The new pattern uses Hilt DI to inject the correct implementation — the ViewModel never knows whether it's using mock or real data. Cleaner, less error-prone, easier to remove.

---

## Old Skills NOT Changed (8)

| Skill | Why No Change |
|-------|---------------|
| `android-schema-driven-rendering` (schema-driven) | Schema-driven rules are orthogonal to module layout. No conflicts. |
| `android-generating-ui` | Design tokens and composable patterns are unchanged. No conflicts. |
| `android-writing-tests` | Test patterns work regardless of module layout. No conflicts. |
| `android-pre-build-gate` | Verification checks work regardless of layout. No conflicts. |
| `android-system-ui` | Edge-to-edge and insets are UI-layer concerns. No conflicts. |
| `android-general-libraries` | Library choices are unchanged. No conflicts. |
| `android-offline-sync` | Room + WorkManager patterns are unchanged. No conflicts. |
| `ARCHITECTURE_CONTEXT.md` | Updated on 2026-04-17 to add feature-navigator routing in the surface-to-skill table. No other changes needed — tier classification is still valid. |

---

## Conflict Resolution Summary

| # | Conflict | Severity | Resolution |
|---|----------|----------|------------|
| 1 | DTOs in `core/model/` | HIGH | New features: `feature/{name}/data/dto/`. `android-integrating-apis` updated with deprecation notice. |
| 2 | ApiService in `core/network/` | HIGH | New features: `feature/{name}/data/api/`. Same update. |
| 3 | Repository in `core/data/` | HIGH | New features: `feature/{name}/data/repository/`. Same update. |
| 4 | Domain models in `core/model/` | HIGH | New features: `feature/{name}/domain/model/`. `android-designing-architecture` updated. |
| 5 | God ViewModel (all screens) | MEDIUM | Max 3 screens per ViewModel. `android-designing-architecture` template updated. |
| 6 | Horizontal module layout as only option | HIGH | Both layouts documented. New features use vertical slices. `android-designing-architecture` + `android-setting-up-project` updated. |
| 7 | UiState-based mock flag | MEDIUM | Hilt-injected mock as preferred. `MOCK_DATA_SKILL` updated with both patterns. |
| 8 | Timber usage in examples | MEDIUM | Not updated in skill code examples (too many instances). Rule in `CLAUDE.md` and memory already enforces WiomLog. |
| 9 | No use case guidance | LOW | New skill `android-feature-architecture` §6 adds explicit rules. |
| 10 | No shared module concept | LOW | New skill `android-feature-architecture` §3 adds `shared/{name}-api/` strategy. |
| 11 | Hilt modules in `core/data/di/` | HIGH | New features: `feature/{name}/data/di/`. Covered by architecture template update. |
| 12 | No domain mapping guidance | LOW | New skill `android-domain-mapping` covers this entirely. |

---

## What to Do Next

1. **Add to `CLAUDE.md`:** "Before any feature work, read `docs/skills/android-feature-navigator/SKILL.md`" — makes the navigator always-injected.
2. **First feature on new architecture:** `feature/pickup` (netbox recovery) — it's actively being built and already has `RealPickupRepository`.
3. **Don't migrate existing features** unless doing significant new work on them.
4. **Write visual-spec and surface-contract templates** so spec docs have a consistent format for the new skills to consume.

---

*Generated as part of the architecture review on 2026-04-17.*
