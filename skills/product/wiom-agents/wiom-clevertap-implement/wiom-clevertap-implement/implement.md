# Implement recipes (per app)

How tracking code is written in each Wiom app, read from the code. Re-check against the
current tracker (`app_profiles.md`) before relying on a detail, and follow the code that's
there over this file if they disagree.

---

## CSP app (`wiom-tech/wiom-csp-app-apr09`): pilot

### Where things go

| What | Where |
|---|---|
| Event names | `core/data/.../analytics/AnalyticsTracker.kt` → `object Events` (`const val X = "x"`) |
| Property keys | same file → `object EventProps` |
| Sheet names | same file → `object SheetNames` |
| Modules | same file → `object Module`. Never add one (CT-X6) |
| Tracking calls | The ViewModel that owns the action. Restore, shifting and install-drilldown actions are in `feature/home/.../viewmodel/HomeViewModel.kt`; the install wizard is in `InstallationViewModelNew.kt` |
| UI-only moments (sheet / dialog shown, taps with no API) | A `DrilldownTracking` callback (`feature/home/.../ui/DrilldownCallbacks.kt`) wired in `app/.../navigation/AppNavGraph.kt` to a `HomeViewModel.trackX(...)` function |

### The call

```kotlin
analytics.track(
    Events.X,
    properties = mapOf(
        EventProps.EXECUTION_ID to cardId,
        EventProps.MODULE to Module.RESTORE,   // explicit: task_drilldown sets module "" (CT-M1)
        EventProps.SOMETHING to value,
    ),
)
```
- **`execution_id` is never auto-attached** in this app. Pass it.
- **`module` must be explicit** for anything fired from the task drilldown, a push, a worker
  or a ViewModel after navigation. The route-based auto-attach is empty there.
- Use `buildMap { … }` when a key is conditional. Omit a key whose value is unknown (CT-Q2).

### Firing after the result (CT-M4)

The repositories return `Result<…>`. Track inside the branch that decides the outcome:

```kotlin
viewModelScope.launch {
    restoreRepository.someAction(cardId)
        .onSuccess {
            analytics.track(Events.X, properties = …)          // CT spec FEATURE-NN
            …existing success handling…
        }
        .onFailure { error ->
            trackTicketActionFailed(cardId, action = "…", error = error)   // the spec's failure path
            …existing failure handling…
        }
}
```
- **Never leave a track call above `viewModelScope.launch`** for an outcome event. That's
  the fire-before-success bug.
- **Chained calls** (accept → resolve, recall → verify): the success event goes on the
  *last* call's success. The failure is reported once, by the step that failed.
- **Prefer the existing wrappers.** `acceptRestoreTask`, `startRestoreWork` and
  `recallRestoreTaskToSelf` already track on success. A new outcome on one of those calls
  goes in the wrapper, so it can't drift from the API call.
- **Once per ticket:** use the existing guard sets (`recordedAccepts`, `recordedStarts`) when
  the spec says "never twice for one ticket".

### Failure reason

`feature/home` has no retrofit dependency. Map errors the way `RechargeViewModel` does:
```kotlin
val reason = if (error is java.io.IOException) "network" else "server"
```
Use only values the spec allows. If the spec lists `invalid_state` / `unknown`, note in the
PR that this module can only tell network from server today, unless the spec owner accepts
a `core:data` change to classify HTTP codes.

### Sheets and dialogs

- **A sheet already in `SheetNames`:** call the existing `HomeViewModel.track…SheetOpened` /
  `trackSheetOpened` path.
- **A new sheet value (`NEW_ENUM` row):** add it to `SheetNames`, add a `DrilldownTracking`
  callback if the sheet lives in the drilldown UI, wire it in `AppNavGraph`, and fire it
  from a `LaunchedEffect(Unit)` inside the sheet or dialog composable, so it fires once per
  open, not per recomposition.

### Moving an existing UI-tap event to the ViewModel (`CONTINUITY` rows)

1. Remove the tap-time call (UI callback or `onXTracked(...)`). Leave the callback parameter
   in place if other screens still use it.
2. Fire from the ViewModel's success branch with the same name and properties, plus any the
   row adds.
3. Check no other path still fires it at tap time (`grep` the constant): one moment, one
   event (CT-D1, CT-D4).

### Tests

Unit tests go in `feature/home/src/test/.../viewmodel/HomeViewModelTest.kt` (or the
ViewModel's own test file), in its existing style:
- the `tracked` list fed by the relaxed `mockk<AnalyticsTracker>`
- `propsFor(Events.X)`
- `advance()`
- `coEvery { restoreRepository.someAction(any()) } returns Result.failure(RuntimeException("network"))`

Per implemented outcome event:
```kotlin
@Test fun `<event> fires only after <action> succeeds`()        // props match the spec row
@Test fun `<event> does not fire when <action> fails`()         // and the failure event does
```
Mirror `onExecutorAssigned fires technician_assigned only after API success`.

### Build and run

There's no JDK on PM machines. Developers or CI run:
`./gradlew :feature:home:testMockDebugUnitTest --tests "*HomeViewModelTest*"`.
Check `app/build.gradle.kts` for the flavor names (`mock`, `staging`, `prod`).

---

## Technician app (`wiom-tech/Technician-App`, branch `development`)

- Constants: `core/common/.../analytics/Events.kt` (`Events`, `EventProps`, `Module`, `Sheet`, `CallTarget`).
- Tracker: `app/.../analytics/CleverTapAnalyticsTracker.kt`. It auto-attaches `module`,
  `screen`, **`execution_id`**, `page`, `flow`, `Role`. Pass them only to override.
- Page views are `<screen>_viewed`, generated per non-task route. A new non-task route
  therefore adds an event name to the shared CSP budget. Say so in the PR.
- Same fire-after-result pattern as CSP. Reuse the CSP event name when both apps record the
  same moment.

## Customer app (`wiom-tech/customer-app-kotlin`, branch `main`)

- Constants: `core/data/.../analytics/Events.kt` only. New property keys get a `PROP_*`
  constant; screen names go in `ScreenNames`. Never add to the older `AnalyticsConstants.kt`.
- Call: `viewModel.analytics.track(Events.X, properties = mapOf(...))`. `trackCleverTapOnly`
  for diagnostics that must stay out of Firebase / Meta / Branch.
- `screenContext.update(pageName, flow, funnelStep)` runs in the screen's
  `LaunchedEffect(Unit)` **before** its first event, or the event has no `flow` / `page_name`
  (CT-M1/M2).
- The app's own rulebook (`claude_context/agent_app_event_instructions.md`) still applies:
  `<screen>_page_loaded` and `<action>_clicked` naming, and debug logs under tag
  `AnalyticsTracker`.
- Firebase limits apply to every `track()` event: 40-char name, at most 25 parameters
  including the 14 auto keys.
