---
name: android-feature-navigator
description: ALWAYS-INJECTED skill router. Reads every prompt and navigates to the correct skill(s) for feature-scoped vertical slice development. Enforces the architecture before any code is written. This skill MUST be read before executing ANY feature-related task.
---

# Feature Navigator — Skill Router

**This skill is the entry point for ALL feature work.** It classifies the user's intent and routes to the correct skill(s). No feature code is written without passing through this navigator.

---

## Step 1: Classify the Prompt

Read the user's message and classify it into one or more of these intents:

| Intent | Signal words / artifacts | Route to |
|--------|--------------------------|----------|
| **New feature setup** | "create a feature", "new module", "set up feature X" | `android-feature-architecture` |
| **Visual spec provided** | visual-spec doc, wireframes, screen layouts, "here's the design", ASCII layouts | `android-spec-to-presentation` |
| **API spec / surface contract provided** | surface contract, API spec, endpoint list, JSON schemas, "here's the API" | `android-spec-to-data` |
| **Both specs provided** | visual-spec AND surface contract in same session | `android-spec-to-presentation` THEN `android-spec-to-data` THEN `android-domain-mapping` |
| **Wire presentation to data** | "connect the API", "map the models", "integrate", "wire up" | `android-domain-mapping` |
| **Shared module extraction** | "feature X also needs this API", "home needs netbox data", cross-feature data sharing | `android-feature-architecture` §3 (shared module rules) |
| **Architecture question** | "where should this go", "which module", "is this the right structure" | `android-feature-architecture` |
| **UI-only work** | "build this screen", "add a component" (no spec doc) | `android-generating-ui` + `android-feature-architecture` §2 (ensure feature-scoped) |
| **API-only work** | "add this endpoint", "integrate this API" (no spec doc) | `android-integrating-apis` + `android-feature-architecture` §2 (ensure feature-scoped) |
| **Bug / debug** | "crash", "not working", "error", stack trace | `android-debugging` |
| **Test writing** | "write tests", "add test coverage" | `android-writing-tests` |

**If the prompt matches multiple intents, execute them in order.** Architecture is always first.

---

## Step 2: Enforce Architecture Gate

Before ANY code generation, verify:

### Gate 1: Feature scope
```
Is this work for an existing feature or a new one?

├── NEW FEATURE
│   → Read `android-feature-architecture` SKILL.md
│   → Create the feature directory structure FIRST
│   → Then proceed to the matched skill
│
└── EXISTING FEATURE
    → Check: does the feature use vertical slices (data/domain/presentation inside feature/)?
    ├── YES → Proceed to matched skill, output goes into feature/xyz/
    └── NO (legacy horizontal layout)
        → Is this a minor change (bug fix, small addition)?
        │   ├── YES → Follow existing pattern (don't refactor mid-task)
        │   └── NO (significant new work) → Migrate to vertical slices first
        │       → Read `android-feature-architecture` §4 migration guide
```

### Gate 2: Output location
```
EVERY generated file MUST go into one of:

  feature/xyz/data/          ← API, DTOs, repository, mapper, DI
  feature/xyz/domain/        ← domain models, errors, use cases
  feature/xyz/presentation/  ← ViewModel, UiState, screens, components
  feature/xyz/navigation/    ← NavGraph, routes
  shared/xyz-api/            ← ONLY if 2+ features need the same API

NEVER generate into:
  core/data/repository/      ← legacy location
  core/model/                ← legacy location
  core/network/service/      ← legacy location (except shared Retrofit infra)
```

### Gate 3: Shared module check
```
Does this feature's API/model need to be consumed by another feature?

├── NO (or not yet) → Keep everything in feature/xyz/ (feature-private)
└── YES
    → Which feature also needs it?
    → Does shared/xyz-api/ already exist?
    ├── YES → Import from shared, don't duplicate
    └── NO → Extract now. Read `android-feature-architecture` §3
```

---

## Step 3: Route and Execute

Once gates pass, read the target skill's SKILL.md and execute. The navigator does NOT replace the target skill — it ensures the right skill is invoked with the right architectural context.

**Multi-skill sequences (common flows):**

### Flow A: Full feature build (both specs available)
```
1. android-feature-architecture  → Create directory structure
2. android-spec-to-presentation  → Generate presentation/ + domain model requirements
3. android-spec-to-data          → Generate data/ + domain error model
4. android-domain-mapping        → Generate domain/ models + mappers + mapping report
5. android-pre-build-gate        → Verify before build
```

### Flow B: Presentation first (visual spec only, API coming later)
```
1. android-feature-architecture  → Create directory structure
2. android-spec-to-presentation  → Generate presentation/ + domain model stubs
3. Create MockRepository in data/repository/ with hardcoded data
4. Feature is usable with mock data — API integration comes in Flow C
```

### Flow C: API integration (surface contract arrives for existing feature)
```
1. android-spec-to-data          → Generate data/ layer
2. android-domain-mapping        → Map DTOs to existing domain models, flag gaps
3. Replace MockRepository with RealRepository
4. android-pre-build-gate        → Verify before build
```

### Flow D: Shared module extraction
```
1. android-feature-architecture §3 → Identify what to extract
2. Move API + DTOs + shared models to shared/xyz-api/
3. Update both features' build.gradle.kts
4. Each feature keeps its own Repository wrapping the shared API
```

---

## Step 4: Post-Execution Verification

After the target skill completes, verify:

1. **No files in core/data/ or core/model/ or core/network/service/** (unless modifying shared infra)
2. **Feature directory has all 4 packages:** data/, domain/, presentation/, navigation/
3. **Hilt module exists** in feature/xyz/data/di/ that creates ApiService from shared Retrofit
4. **Domain models live in feature/xyz/domain/model/** not in core/model/
5. **DTOs live in feature/xyz/data/dto/** not in core/network/
6. **Mappers live in feature/xyz/data/mapper/** not in the Repository file
7. **No cross-feature imports** — feature/xyz/ does NOT import from feature/abc/

```bash
# Quick verification — run after any feature work
FEATURE="pickup"  # change to target feature

# Check no files leaked to core modules
git diff --name-only | grep "core/model\|core/data/repository\|core/network/service" | grep -i "$FEATURE" && echo "FAIL: Feature files in core/" || echo "PASS: No core/ leakage"

# Check feature structure
for dir in data domain presentation navigation; do
  [ -d "feature/$FEATURE/src/main/java/com/wiom/csp/feature/$FEATURE/$dir" ] && echo "PASS: $dir/" || echo "FAIL: missing $dir/"
done

# Check no cross-feature imports
grep -rn "import com.wiom.csp.feature\." "feature/$FEATURE/" --include="*.kt" | grep -v "feature.$FEATURE" && echo "FAIL: Cross-feature import" || echo "PASS: No cross-feature imports"
```

---

## Skill Index

| Skill | Location | When to use |
|-------|----------|-------------|
| `android-feature-architecture` | `docs/skills/android-feature-architecture/SKILL.md` | Feature setup, structure decisions, shared module extraction |
| `android-spec-to-presentation` | `docs/skills/android-spec-to-presentation/SKILL.md` | Visual spec → presentation layer + domain model requirements |
| `android-spec-to-data` | `docs/skills/android-spec-to-data/SKILL.md` | Surface contract → data layer + error model |
| `android-domain-mapping` | `docs/skills/android-domain-mapping/SKILL.md` | Bridge presentation ↔ data, generate mappers + report |
| `android-creating-screens` | `docs/skills/android-creating-screens/SKILL.md` | Screen artifacts (legacy, use spec-to-presentation for new features) |
| `android-integrating-apis` | `docs/skills/android-integrating-apis/SKILL.md` | API integration (legacy, use spec-to-data for new features) |
| `android-generating-ui` | `docs/skills/android-generating-ui/SKILL.md` | Design tokens, composable patterns, UI rules |
| `android-designing-architecture` | `docs/skills/android-designing-architecture/SKILL.md` | General architecture rules (Hilt, MVVM, Kotlin conventions) |
| `android-rendering` | `docs/skills/android-rendering/SKILL.md` | Schema-driven rendering rules |
| `android-debugging` | `docs/skills/android-debugging/SKILL.md` | Bug diagnosis + mock data governance |
| `android-writing-tests` | `docs/skills/android-writing-tests/SKILL.md` | Unit test generation |
| `android-pre-build-gate` | `docs/skills/android-pre-build-gate/SKILL.md` | Pre-build verification checks |
