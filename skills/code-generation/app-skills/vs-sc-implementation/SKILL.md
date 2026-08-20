---
name: vs-sc-implementation
description: End-to-end feature implementation from Visual Spec + Surface Contract. Orchestrates spec-to-data, domain-mapping, and spec-to-presentation skills in sequence, with mandatory gap analysis, user confirmation, pre-build gate, and post-build verification. Use when VS + SC docs exist and the user says "implement from spec", "build this feature", or provides both a visual spec and surface contract.
---

# VS + SC → Full Feature Implementation

---

## Input

| Parameter | Source | Fallback |
|-----------|--------|----------|
| `FEATURE` | User provides (e.g., `netbox-module`) | Infer from branch name (`*-sc-vs-impl` → strip suffix). If ambiguous → ask. |
| VS path | `docs/features/{FEATURE}/*Visual_Spec*.md` | Glob for it. If multiple → use highest version. |
| SC path | `docs/features/{FEATURE}/*Surface_Contract*.md` or `sc_*.md` or `surface-contract.md` | Glob for it. If multiple → use highest version. |

If either VS or SC is missing → STOP. Tell the user which file is absent and what it should contain.

---

## Conflict Resolution

| Conflict | Action |
|----------|--------|
| Code ≠ live API wire | Wire wins. Fix code. |
| VS ≠ SC | Flag as 🔀 MISMATCH. Do NOT resolve — ask user. |
| VS ≠ Component Registry | Flag as 🔀 REG-MISMATCH. Do NOT silently diverge. |

---

## Critical Rules

1. The live API wire response is the source of truth for data shapes, field names, and values.
2. Ambiguity or missing mapping → flag as gap. Never resolve silently.
3. Do not modify logic to "make things work."
4. Explicit definition > assumption. Always.

---

## Design System (Use Existing — Do NOT Reinvent)

| Category | Source | Example |
|----------|--------|---------|
| Labels | `WiomLabels.get()` / `.format()` / `.pick()` | `WiomLabels.get("home.title")` |
| Colors | `WiomColors.*` | `WiomColors.textPrimary` |
| Spacing | `WiomSpacing.*` | `WiomSpacing.md` |
| Radius | `WiomRadius.*` | `WiomRadius.card` |
| Typography | `WiomType.*` or `WiomTextStyle.*` | `WiomType.bodyLg` |
| Buttons | `WiomButton` | Filled / tinted variants |
| Badges | `WiomBadgeLabel`, `WiomBadgeCount` | |
| Shared composables | `core/common/.../composables/` | `ChipDrilldownSheet`, `DrilldownBlock`, etc. |

If VS defines a component that conflicts with an existing shared component → flag it, don't diverge.

---

## Execution Pipeline

### Step 0 — Load Context (Parallel)

Read all of these in parallel:

| # | File | Why |
|---|------|-----|
| 1 | `docs/CLAUDE.md` | Gates, non-negotiable rules |
| 2 | `docs/features/foundation/CSP_App_Component_Registry_v1_1.md` | Shared tokens, components |
| 3 | `docs/features/{FEATURE}/FEATURE_STATUS.md` | Current version, what's built, what's next |
| 4 | VS file(s) for this feature | UI spec |
| 5 | SC file(s) for this feature | API + data spec |
| 6 | `docs/skills/ARCHITECTURE_CONTEXT.md` | Tier classification, rendering rules |

**Skill files — load only what applies to the current task:**

| If building... | Read skill |
|----------------|-----------|
| Data layer (DTOs, API, Repository) | `android-spec-to-data` |
| Presentation layer (ViewModel, Screen, Content) | `android-spec-to-presentation` |
| Wiring layers together | `android-domain-mapping` |
| UI components | `android-generating-ui` |
| Navigation | `android-feature-architecture` (§ navigation) |
| Full feature (all of the above) | All five |

Do NOT read all 21 skills. Only what's needed.

---

### Step 1 — Deep Read (Sequential)

Read everything fully — not grep, not summaries. Full text.

**1a. Specs:**
- VS: every § section, table, ASCII diagram, state machine, token assignment, label key, navigation rule
- SC: every endpoint, DTO schema, field mapping, confidence annotation (`CONFIRMED`/`GAP`/`INFERRED`), label key registry, invariant (`INV-*`), behavioral assertion

**1b. Current code** (if feature version > v1):
- ViewModel, UiState, Screen, Content composables
- Repository (Real + Mock), DTOs, ApiService
- Domain models, mappers
- NavGraph, Routes
- DI module (Hilt)
- Label JSON files

Read them fully, file by file. Do not rely on grep for understanding.

---

### Step 2 — Gap Analysis

For **every § section** in VS and SC, classify:

| Symbol | Category | Meaning |
|--------|----------|---------|
| ✅ | Match | Code matches VS/SC exactly |
| ❌ | Gap | Defined in VS/SC, missing from code |
| ⚠️ | Conflict | Code contradicts VS/SC |
| 🔍 | Undocumented | Code exists, no VS/SC backing |
| 🔀 | VS↔SC Mismatch | VS and SC disagree |
| 🏗️ | VS↔Registry Mismatch | VS conflicts with Component Registry §1-5 |

**Output this exact format:**

```markdown
## Gap Analysis Report — {FEATURE} {version}

### VS Sections
| § | Section | Status | Detail |
|---|---------|--------|--------|
| §0 | Overview | ✅ | — |
| §1 | Main Screen | ❌ Gap | Card component not implemented |
| §2 | Detail Sheet | ⚠️ Conflict | Code uses Column, VS says LazyColumn |
| ... | ... | ... | ... |

### SC Sections
| § | Section | Status | Detail |
|---|---------|--------|--------|
| §1 | Endpoints | ✅ | — |
| §2 | Label Keys | ❌ Gap | 5 keys missing from JSON |
| ... | ... | ... | ... |

### Cross-Document Issues
| # | Type | Detail | Decision needed? |
|---|------|--------|-----------------|
| 1 | 🔀 VS↔SC | VS §3 says `status_text`, SC says `status_display` | Yes |
| 2 | 🔍 Undoc | Code has 30s polling timer — not in VS or SC | Yes |
| 3 | 🏗️ VS↔Reg | VS uses `#FF5722` for error, Registry §1.1 says `WiomColors.negative` | No — use Registry |
| ... | ... | ... | ... |

### Implementation Checklist
| # | Source | Section | What to build |
|---|--------|---------|---------------|
| 1 | VS §1 | Main Screen layout | Card + header + CTA row |
| 2 | VS §2 | Detail bottom sheet | DrilldownBlock with 4 fields |
| 3 | SC §1 | GET /api/v1/candidates | DTO + ApiService + Repository |
| ... | ... | ... | ... |
```

---

### Step 3 — User Confirmation Gate (MANDATORY)

1. Post the **full Gap Analysis Report** to the user.
2. For every 🔀/🔍/🏗️ item, explicitly ask for a decision.
3. **STOP. Do not write any code until user confirms or corrects the checklist.**

---

### Step 4 — Implement (Confirmed Checklist Only)

Build in this order. Each sub-step follows its corresponding skill.

#### 4a. Data Layer — per `android-spec-to-data`

- DTOs with `@Serializable` + `@SerialName` matching SC wire field names **exactly**
- Retrofit `ApiService` interface
- Repository interface + `Real{Name}Repository` implementation
- `Mock{Name}Repository` — covers ALL operations (per Mock Data Skill Rule 1)
- DTO → Domain mappers in `data/mapper/`
- Hilt `{Name}DataModule` binding Real and Mock

#### 4b. Domain Layer — per `android-domain-mapping`

- Domain models derived from what UI needs (VS), not what API returns (SC)
- Safe defaults for GAP fields (`""`, `null`, `emptyList()`)
- Use cases only if logic spans 2+ repositories
- Enums for state/type fields — with `UNKNOWN` fallback for forward compatibility

#### 4c. Presentation Layer — per `android-spec-to-presentation`

- `{ScreenGroup}UiState` — sealed or data class per screen group (max 3 screens per ViewModel)
- `{ScreenGroup}ViewModel` — `@HiltViewModel`, uses `_uiState.update { it.copy(...) }`
- `{Screen}Screen.kt` — stateful composable, collects state via `collectAsStateWithLifecycle()`
- `{Screen}Content.kt` — stateless, `@Preview`-able, receives all data as parameters
- Feature-local components in `presentation/components/`
- All 3 UI states handled: loading, error, success
- Analytics events for every screen (mandatory)

#### 4d. Navigation

- Routes in `navigation/{Name}Routes.kt`
- NavGraph in `navigation/{Name}NavGraph.kt`
- Register in root NavGraph
- Deep links if specified in VS

#### 4e. Labels

- All label keys added to correct JSON with Hindi + English values
- Parameterized labels use `format()`, not `get()`
- No label content invented — if the API doesn't return a key, flag as gap

---

### Step 5 — Pre-Build Gate (MANDATORY)

**Delegate to `android-pre-build-gate` skill.** Run ALL 10 checks from that skill. Additionally run these VS/SC-specific checks:

```bash
# Set to actual feature module path
FEATURE_DIR="feature/{feature-name}"

# A. No hardcoded Devanagari in UI code
grep -rPn '[\x{0900}-\x{097F}]' "$FEATURE_DIR" --include="*.kt" && echo "FAIL: Hardcoded Hindi" || echo "PASS: No hardcoded Hindi"

# B. No empty action lambdas on interaction handlers
grep -rPn 'on[A-Z][a-zA-Z]*\s*=\s*\{\s*\}' "$FEATURE_DIR" --include="*.kt" && echo "FAIL: Empty action lambdas" || echo "PASS: No empty lambdas"

# C. No bare getBackStackEntry without remember
grep -rn 'getBackStackEntry' "$FEATURE_DIR" --include="*.kt" | grep -v 'remember' && echo "FAIL: getBackStackEntry without remember" || echo "PASS"

# D. Bottom-anchored content has navigationBarsPadding()
grep -rn 'BottomCenter\|Arrangement.Bottom' "$FEATURE_DIR" --include="*.kt" -l 2>/dev/null | while read f; do
  grep -q 'Scaffold' "$f" || grep -q 'navigationBarsPadding\|WindowInsets.navigationBars' "$f" || echo "FAIL: $f missing navigationBarsPadding"
done

# E. No direct SDK/logging imports (must use WiomLog + AnalyticsTracker)
grep -rn 'import com.clevertap\|import com.google.firebase.analytics\|import android.util.Log\|import timber.log.Timber' "$FEATURE_DIR" --include="*.kt" && echo "FAIL: Direct SDK/Log import" || echo "PASS"

# F. Mock repository implements all methods from real repository
echo "MANUAL CHECK: Verify Mock{Name}Repository covers every method in Real{Name}Repository"
```

**Every FAIL → fix before proceeding. No exceptions.**

---

### Step 6 — Build

```bash
export JAVA_HOME="/Applications/Android Studio.app/Contents/jbr/Contents/Home"
export ANDROID_HOME="$HOME/Library/Android/sdk"
./gradlew assembleStagingDebug
```

APK at: `app/build/outputs/apk/staging/debug/app-staging-debug.apk`

**On build failure:**
1. Read the compiler error fully.
2. Fix the root cause — do NOT patch around it.
3. Re-run Step 5 (pre-build gate).
4. Rebuild. Repeat until clean.

---

### Step 7 — Post-Build Verification (MANDATORY)

After build succeeds, **before declaring done:**

#### 7a. Interaction Trace
List every user-facing interaction this build adds or changes:
- Tap CTA, tap card body, tap drawer item, tap chip
- Swipe sheet, expand block, pull to refresh
- Text input submit, selection change

#### 7b. Full Chain Trace
For each interaction, trace:
```
tap → click handler → ViewModel method → state change → UI recomposition
```

#### 7c. Handler Audit
Flag any handler that contains:
- Toast placeholder → NOT done
- Empty lambda `{}` → NOT done
- `TODO` / `FIXME` → NOT done
- Log-only (no state change) → NOT done
- `// will be wired` / `// connected in later` → NOT done

#### 7d. Wiring Verification
- [ ] ViewModel is `@HiltViewModel` and injected via `hiltViewModel()`
- [ ] Screen calls `collectAsStateWithLifecycle()` on ViewModel state
- [ ] NavGraph includes new routes
- [ ] DI module is `@InstallIn(SingletonComponent::class)` (or correct scope)
- [ ] Mock repository is bound when mock flag is on

#### 7e. State Coverage
- [ ] Loading state renders (shimmer or spinner)
- [ ] Error state renders (retry CTA)
- [ ] Success state renders (real content)
- [ ] Empty state renders (if applicable per VS)

**Compilation ≠ completion. Behavior must be traced, not assumed.**

---

### Step 8 — Update FEATURE_STATUS.md

Update `docs/features/{FEATURE}/FEATURE_STATUS.md`:
- Bump `current_version`
- Update `status` with what was built
- Update `next_version` with what's remaining
- List any unresolved gaps from Step 2

---

## Non-Negotiable Rules

| # | Rule | Enforced by |
|---|------|-------------|
| 1 | No hardcoded labels, colors, state strings, or thresholds in UI | Pre-build gate checks 1–3 |
| 2 | No per-task-type screens — use generic renderers | Pre-build gate check 5 |
| 3 | No local sorting of task lists — server owns order | Code review |
| 4 | No client-side business logic computation | Code review |
| 5 | All tokens via named constants (WiomColors, WiomSpacing, WiomType, WiomRadius) | Pre-build gate check 3 |
| 6 | Every build must produce a working debug APK | Step 6 |
| 7 | Live API wire is source of truth for data — not spec documents, not assumptions | Steps 2–3 |
| 8 | Max 3 screens per ViewModel | spec-to-presentation §3 |
| 9 | Feature code in feature module — no cross-feature imports | feature-architecture §rules |
| 10 | `collectAsStateWithLifecycle()` only — never `collectAsState()` | Code review |
| 11 | `_uiState.update { it.copy(...) }` — never reassign | Code review |
| 12 | `WiomLog.forClass<T>()` only — never Timber or android.util.Log | Pre-build gate check E |
| 13 | Repository flows must have `flowOn(Dispatchers.IO)` | Pre-build gate check 7 |
