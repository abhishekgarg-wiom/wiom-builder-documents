---
name: android-spec-to-presentation
description: Given a Figma design (frame or link) and/or a PRD, generates the complete presentation layer AND clean domain models into a feature-scoped vertical slice. Use when a Figma design, PRD, screen design, wireframe, or UI spec is provided. Also use when the user says "build from this design", "implement this Figma", "create screens from this".
---

# Spec-to-Presentation — Figma / PRD → Presentation + Domain Layer

> **Design tokens and visual rules:** load `wiom-design-standards` alongside this skill.


---

## 1. Input: What This Skill Expects

**Primary inputs: a Figma design and/or a PRD.** Older Visual Spec documents are no longer produced —
if you are handed one, it still works, but expect Figma + PRD.

### If given a Figma link or frame

Load `figma-design-to-code` **before** calling `get_design_context` — it is a hard prerequisite
stated by that skill. Extract screens, layout, states, and token usage from the design itself rather
than asking the user to describe it.

### If given a PRD

Take the screen list, user flows, states, and business rules from it. A PRD usually has the
*behaviour*; Figma has the *appearance*. You normally need both.

### What must be established before generating

| Input | Required? | Where it usually comes from |
|-------|-----------|------------------------------|
| Screen list | YES | PRD, or Figma page/frame names |
| Layouts | YES | Figma frames |
| States | YES | PRD (loading, error, empty, offline) — Figma often shows only the happy path |
| Design tokens | Recommended | Figma variables → `WiomColors` / `WiomTextStyle` / `WiomSpacing` |
| Interactions | YES | Figma prototype links + PRD |
| Navigation flow | YES | PRD, or Figma prototype connections |
| Data fields | Recommended | PRD; cross-check against the API section |
| Label keys | Recommended | `WiomLabels` keys for static UI text |

If any REQUIRED row cannot be established from the inputs, ask the user. **Do NOT invent designs or
invent states that the PRD does not define.**

---

## 2. Output: What This Skill Generates

All output goes into the feature module:

```
feature/{name}/
├── domain/
│   └── model/
│       ├── {Model1}.kt          ← Clean domain models (what UI needs)
│       ├── {Model2}.kt
│       └── {Name}Error.kt       ← Error types (UI-facing)
├── presentation/
│   ├── viewmodel/
│   │   ├── {ScreenGroup1}ViewModel.kt
│   │   └── {ScreenGroup2}ViewModel.kt
│   ├── state/
│   │   ├── {ScreenGroup1}UiState.kt
│   │   └── {ScreenGroup2}UiState.kt
│   ├── ui/
│   │   ├── {Screen1}Screen.kt   ← Stateful composable
│   │   ├── {Screen1}Content.kt  ← Stateless, @Preview-able
│   │   ├── {Screen2}Screen.kt
│   │   └── {Screen2}Content.kt
│   └── components/
│       ├── {Component1}.kt
│       └── {Component2}.kt
└── navigation/
    ├── {Name}NavGraph.kt
    └── {Name}Routes.kt
```

---

## 3. Process: Step by Step

### Step 1: Extract Domain Model Requirements

Read the Figma design and PRD, and list every data field that the UI renders. These become domain
model fields.

**Key principle: Domain models are defined by what the UI needs, not what the API returns.**

For each screen:
1. List every piece of data shown to the user (text, numbers, dates, states, badges)
2. List every conditional render (if X show Y, accent colors, visibility flags)
3. List every action the user can take (CTAs, toggles, selections)

Group into domain models by entity:

```kotlin
// feature/{name}/domain/model/PickupCandidate.kt
// Fields come from what the UI renders (Figma + PRD), NOT from the API response shape
data class PickupCandidate(
    val id: String,                          // shown as ticket ID
    val deviceId: String,                    // shown in header
    val state: CandidateState,               // determines which screen renders
    val deadlineDisplay: String,             // shown as "Due: Apr 17"
    val thresholdState: ThresholdState,       // determines accent color
    val isCspActionable: Boolean,            // gates CTA visibility
    val verificationAttempts: Int,           // shown as "Attempt 2 of 3"
    val maxVerificationAttempts: Int,        // used to compute "X of Y"
    val verificationStatus: String?,         // gates verification UI
    val rejectionReason: String?,            // shown on rejection screen
    val unseenCount: Int,                    // badge count
    // Customer block (may be GAP — noted for domain-mapping)
    val customerName: String,
    val customerMobile: String,
    val customerAddress: String,
)
```

**Rules for domain models:**
- Pure Kotlin — no Android imports, no `@Serializable`, no `@SerialName`
- Named by what they represent, not by the API endpoint
- Fields named by what the UI calls them (e.g., `deadlineDisplay` not `deadlineAt`)
- Enums for closed sets (states, threshold levels, verification statuses)
- Nullable only when the UI has a "missing data" state
- No computed properties that depend on other models — each model is self-contained

### Step 2: Define Enums from Spec States

Every visual state in the spec becomes an enum:

```kotlin
// feature/{name}/domain/model/CandidateState.kt
enum class CandidateState {
    PENDING_PICKUP,
    IN_PROGRESS,
    PROOF_SUBMITTED,
    VERIFICATION_PENDING,
    COMPLETED,
    CANCELLED,
    FAILED;

    companion object {
        fun fromString(value: String): CandidateState =
            entries.find { it.name == value } ?: PENDING_PICKUP
    }
}
```

### Step 3: Define Error Model

```kotlin
// feature/{name}/domain/model/{Name}Error.kt
sealed class PickupError(val labelKey: String) {
    // UI-facing errors — each has a label key for WiomLabels
    data object NotFound : PickupError("pickup.error.candidateNotFound")
    data object AlreadyTerminal : PickupError("pickup.error.terminalStateWrite")
    data object AttemptsExhausted : PickupError("pickup.error.verificationAttemptsExhausted")
    data object InvalidState : PickupError("pickup.error.invalidCandidateState")
    data object NetworkError : PickupError("pickup.error.network")
    data class Unknown(val message: String) : PickupError("pickup.error.unknown")
}
```

### Step 4: Generate UiState per Screen Group

Group screens by interaction pattern (max 3 screens per ViewModel):

```kotlin
// feature/{name}/presentation/state/TicketDetailsUiState.kt
sealed interface TicketDetailsUiState {
    data object Loading : TicketDetailsUiState
    data class Success(
        val candidate: PickupCandidate,           // domain model
        val showConfirmSheet: Boolean = false,
        val actionInProgress: Boolean = false,
        val toastMessage: String? = null,
    ) : TicketDetailsUiState
    data class Error(val error: PickupError) : TicketDetailsUiState
}
```

**UiState rules:**
- Sealed interface, not sealed class
- `Loading` is always a data object (no fields)
- `Success` contains the domain model + UI-transient state (sheet visibility, loading flags, toast)
- `Error` wraps the domain error model
- No DTOs, no raw strings, no API-specific fields

### Step 5: Generate ViewModel

```kotlin
// feature/{name}/presentation/viewmodel/TicketDetailsViewModel.kt
@HiltViewModel
class TicketDetailsViewModel @Inject constructor(
    savedStateHandle: SavedStateHandle,
    private val repository: PickupRepository,    // interface — mock or real
) : ViewModel() {

    private val log = WiomLog.forClass<TicketDetailsViewModel>()
    val ticketId: String = checkNotNull(savedStateHandle["ticketId"])

    private val _uiState = MutableStateFlow<TicketDetailsUiState>(TicketDetailsUiState.Loading)
    val uiState: StateFlow<TicketDetailsUiState> = _uiState.asStateFlow()

    private val _events = Channel<TicketDetailsEvent>(Channel.BUFFERED)
    val events = _events.receiveAsFlow()

    init { loadTicket() }

    fun loadTicket() {
        viewModelScope.launch {
            _uiState.value = TicketDetailsUiState.Loading
            repository.getPickupTicket(ticketId)
                .flowOn(Dispatchers.IO)
                .collect { result ->
                    result.onSuccess { candidate ->
                        _uiState.value = TicketDetailsUiState.Success(candidate = candidate)
                    }.onFailure { error ->
                        _uiState.value = TicketDetailsUiState.Error(/* map throwable to PickupError */)
                    }
                }
        }
    }

    // ... action methods from spec interactions
}
```

### Step 6: Generate Screen + Content Composables

**Always two composables per screen:**

```kotlin
// feature/{name}/presentation/ui/TicketDetailsScreen.kt (STATEFUL)
@Composable
fun TicketDetailsScreen(
    viewModel: TicketDetailsViewModel,
    onBack: () -> Unit,
) {
    val uiState by viewModel.uiState.collectAsStateWithLifecycle()

    LaunchedEffect(viewModel) {
        viewModel.events.collect { event ->
            when (event) {
                is TicketDetailsEvent.NavigateToScan -> { /* nav */ }
                // ...
            }
        }
    }

    TicketDetailsContent(
        uiState = uiState,
        onBack = onBack,
        onAcknowledge = viewModel::acknowledge,
        onReportUnable = viewModel::reportUnable,
        onRetry = viewModel::loadTicket,
    )
}

// feature/{name}/presentation/ui/TicketDetailsContent.kt (STATELESS)
@Composable
fun TicketDetailsContent(
    uiState: TicketDetailsUiState,
    onBack: () -> Unit,
    onAcknowledge: () -> Unit,
    onReportUnable: (String) -> Unit,
    onRetry: () -> Unit,
    modifier: Modifier = Modifier,
) {
    when (uiState) {
        is TicketDetailsUiState.Loading -> { /* loading */ }
        is TicketDetailsUiState.Error -> { /* error with retry */ }
        is TicketDetailsUiState.Success -> { /* render from uiState.candidate */ }
    }
}
```

### Step 7: Generate Navigation

```kotlin
// feature/{name}/navigation/{Name}Routes.kt
object {Name}Routes {
    const val TICKET_DETAILS = "{name}_ticket_details"
    const val SCAN_DEVICE = "{name}_scan_device"
    // ...

    fun ticketDetails(ticketId: String) = "{name}_ticket_details/$ticketId"
}

// feature/{name}/navigation/{Name}NavGraph.kt
fun NavGraphBuilder.{name}NavGraph(navController: NavController, ...) {
    navigation(startDestination = ..., route = ...) {
        composable(...) { backStackEntry ->
            val parentEntry = remember(backStackEntry) {
                navController.getBackStackEntry(GRAPH_ROUTE)
            }
            val viewModel: TicketDetailsViewModel = hiltViewModel(parentEntry)
            TicketDetailsScreen(viewModel = viewModel, onBack = { navController.popBackStack() })
        }
    }
}
```

### Step 8: Generate Domain Model Requirements Document

After generating presentation code, output a requirements doc for the domain-mapping skill:

```markdown
## Domain Model Requirements — {Feature Name}

### Models Created
- PickupCandidate (12 fields)
- CandidateState (7 values)
- ThresholdState (3 values)
- PickupError (6 variants)

### Fields Needed by UI
| Field | Type | Used In | Required? |
|-------|------|---------|-----------|
| id | String | TicketDetailsScreen header | YES |
| deviceId | String | TicketDetailsScreen header | YES |
| state | CandidateState | Screen routing, badge | YES |
| customerName | String | TicketDetailsScreen body | YES — may be GAP |
| rejectionReason | String? | VerificationRejectedScreen | Only if REJECTED |
| ... | ... | ... | ... |

### Notes for Domain Mapping
- `customerName/Mobile/Address` may not exist in API — flag as GAP
- `deadlineDisplay` is pre-formatted — backend should send display string
- `maxVerificationAttempts` needed for "X of Y" UI — confirm API has it
```

---

## 4. Checklist Before Declaring Done

```
□ Domain models created in feature/{name}/domain/model/
□ Domain models are pure Kotlin — no Android imports, no @Serializable
□ Enums created for every closed set of states
□ Error model created in feature/{name}/domain/model/{Name}Error.kt
□ UiState sealed interface per ViewModel (max 3 screens per VM)
□ Screen composable (stateful) + Content composable (stateless) per screen
□ NavGraph with remember(backStackEntry) pattern for shared ViewModels
□ All user-facing text uses WiomLabels.get() / .format()
□ All colors use WiomColors.*, all text styles use WiomTextStyle.*
□ No empty lambdas — every interaction has a ViewModel method
□ No DTOs or API references in presentation/ or domain/
□ Domain model requirements document generated for domain-mapping skill
□ Repository INTERFACE created (implementation comes from spec-to-data or mock)
```
