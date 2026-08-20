---
name: android-vm-test-guard
description: >
  Automatically runs after any ViewModel file is edited or created. Finds (or creates) the matching test file,
  adds missing test cases, runs the module tests, and fixes any breakage — fixing tests not production code.
  If a test cannot be fixed in 2 attempts it is deleted. Scope is strictly the ViewModel that was touched.
argument-hint: "<absolute-path-to-viewmodel-file>"
trigger: After editing or writing any file whose path contains /viewmodel/ and ends in .kt
allowed-tools: Bash, Read, Edit, Write
---

## Purpose

Guard unit-test coverage for the ViewModel that was just modified. Never touch other ViewModels or source files.

---

## Step 0 — Identify the touched ViewModel

`$ARGUMENTS` is the absolute path of the ViewModel file just written or edited.

If `$ARGUMENTS` is empty, derive the file from the most recent Edit/Write tool call in the session.

Extract:
- `VM_PATH` — absolute path, e.g. `.../feature/wallet/src/main/java/com/wiom/csp/feature/wallet/viewmodel/WalletViewModel.kt`
- `VM_NAME` — class name without `.kt`, e.g. `WalletViewModel`
- `MODULE_SEGMENT` — the `feature/<name>` segment, e.g. `feature/wallet`
- `GRADLE_MODULE` — Gradle path `:feature:<name>`, e.g. `:feature:wallet`
  - Special case: `feature/my-team` → `:feature:my-team`
- `PACKAGE` — derive from the `package` declaration at the top of the file

---

## Step 1 — Locate or create the test file

Test mirror path:

```
src/main/java/com/wiom/csp/.../viewmodel/WalletViewModel.kt
  →
src/test/java/com/wiom/csp/.../viewmodel/WalletViewModelTest.kt
```

Check whether the test file exists:

```bash
ls "<TEST_PATH>"
```

**If it exists:** read it, proceed to Step 2.

**If it does not exist:** create it using the template below, then proceed to Step 2.

### New test file template

```kotlin
package <PACKAGE>

import io.mockk.mockk
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.test.StandardTestDispatcher
import kotlinx.coroutines.test.resetMain
import kotlinx.coroutines.test.runTest
import kotlinx.coroutines.test.setMain
import org.junit.After
import org.junit.Before
import org.junit.Test

@OptIn(ExperimentalCoroutinesApi::class)
class <VM_NAME>Test {

    private val testDispatcher = StandardTestDispatcher()

    // TODO: add mocked dependencies here

    @Before
    fun setUp() {
        Dispatchers.setMain(testDispatcher)
    }

    @After
    fun tearDown() {
        Dispatchers.resetMain()
    }

    private fun createViewModel() = TODO("instantiate <VM_NAME> here")
}
```

Replace `TODO` blocks by reading the ViewModel constructor and mirroring its dependencies (repositories → `mockk(relaxed = true)`, DataStores → real instances, analytics/screen context → `mockk(relaxed = true)`).

---

## Step 2 — Audit coverage and add missing tests

Read the ViewModel source. For every **public function** and every **public StateFlow / SharedFlow**, verify a test exists covering:

| ViewModel element | Required tests |
|---|---|
| `init` / constructor | Initial `uiState` value |
| `fun load*()` / `fun refresh*()` | Success path (mock returns data) + failure path (mock throws) |
| `fun on*()` event handlers | State change asserted after call + `advanceUntilIdle()` |
| `SharedFlow` nav events | Turbine `navEvent.test { ... }` asserting emitted value |
| Any `suspend` function | Both Result.success and Result.failure branches |

Rules for writing new tests:
- Name: `` `should <expected behaviour> when <condition>` ``
- Use `runTest(testDispatcher)` + `testDispatcher.scheduler.advanceUntilIdle()` after calls
- Mock all external dependencies with `coEvery { ... } returns ...`
- Never mock DataStore — use real instances
- `analytics` / `screenContext` → always `mockk(relaxed = true)`

Add missing tests to the test file with `Edit`.

---

## Step 3 — Run the module tests

```bash
cd /Users/adityakumarsingh/workspace/partner/wiom-csp-app-apr09
./gradlew <GRADLE_MODULE>:test --tests "*.viewmodel.<VM_NAME>Test" --rerun-tasks 2>&1 | tail -60
```

Capture output. Proceed based on result:

- **BUILD SUCCESSFUL** → go to Step 5 (report).
- **BUILD FAILED / test failures** → go to Step 4.

---

## Step 4 — Fix failing tests (max 2 attempts per test)

Parse the failure output to identify each failing test method name and the assertion/exception message.

### Fixing rules

**Fix the test, never the production ViewModel code.**

Common fixes:
| Symptom | Fix |
|---|---|
| `NullPointerException` on mock | Add `every { mock.field } returns ...` in setUp |
| `UninitializedPropertyAccessException` | Move dependency init before `createViewModel()` call |
| Wrong state asserted | Re-read ViewModel logic; update expected value in test |
| `MissingMethodCallException` / `MockKException` | Change `mockk()` to `mockk(relaxed = true)` |
| `advanceUntilIdle` not called | Add `testDispatcher.scheduler.advanceUntilIdle()` after action |
| Turbine `No items were emitted` | Ensure the triggering action is called before `awaitItem()` |
| Compilation error in test | Fix import or type mismatch in the test file only |

Apply fix → re-run the same Gradle command → check result.

### Attempt tracking

Keep a count per failing test:
- **Attempt 1 failed → attempt 2.**
- **Attempt 2 failed → remove the test method** (delete the entire `@Test fun` block from the test file, not the test class).

Log which tests were removed and why in the final report.

---

## Step 5 — Report

Print a summary:

```
## VM Test Guard — <VM_NAME>

Test file: <TEST_PATH>

### Tests added
- `should ...` (new)
- ...

### Results
- Passed: N
- Failed (removed after 2 tries): M
  - `should foo when bar` — <reason>

### Removed tests
<list, or "none">

### Status
All remaining tests pass. / N test(s) still failing — manual review needed.
```

---

## Constraints

- **Only modify** the test file for the touched ViewModel. No other test or source files.
- **Never edit** production ViewModel code.
- Gradle module path uses `:feature:<folder-name>` — match the folder name exactly (including hyphens, e.g. `my-team`).
- If the ViewModel lives in `core/` instead of `feature/`, derive the Gradle module as `:core:<folder-name>`.
- Do not run the full `./gradlew test` — scope to the specific module to keep it fast.
