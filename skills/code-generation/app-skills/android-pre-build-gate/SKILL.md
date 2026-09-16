---
name: android-pre-build-gate
description: Mandatory pre-build verification gate. Agent MUST run this before every ./gradlew assembleDebug. No exceptions. Catches skill violations before they reach the user's phone.
---

# Pre-Build Gate

**This is not optional. Run before EVERY build. No exceptions.**

The agent writes code, then builds. Between those two steps, this gate runs. If any check fails, fix before building. The user should NEVER see a skill violation on their phone.

---

## Why This Exists

Skills exist but the agent violates them because:
1. Skills are read at task start, then forgotten during implementation
2. No verification step between code writing and APK building
3. Violations are only caught when the user reports broken UI

This gate closes that gap. It's the agent's responsibility to run it, not the user's to catch bugs.

---

## The Gate (run ALL checks before building)

### Check 1: Label keys exist in JSON

```bash
python3 -c "
import json, re, glob
labels = {}
for f in glob.glob('app/src/main/assets/*_labels_*.json') + glob.glob('app/src/main/assets/*_hi_en.json'):
    labels.update(json.load(open(f)))
violations = []
for f in sorted(glob.glob('feature/*/src/main/java/**/*.kt', recursive=True)):
    content = open(f).read()
    for m in re.finditer(r'WiomLabels\.(?:get|format)\(\"([^\"]+)\"', content):
        key = m.group(1)
        if key not in labels:
            line = content[:m.start()].count('\n') + 1
            violations.append(f'{f.split(\"/\")[-1]}:{line} — \"{key}\" not in JSON')
if violations:
    print(f'BLOCKED — {len(violations)} missing keys:')
    for v in violations: print(f'  {v}')
else:
    print('CHECK 1 PASSED: All label keys exist in JSON')
"
```

### Check 2: Parameterized labels use format() not get()

```bash
python3 -c "
import json, re, glob
labels = {}
for f in glob.glob('app/src/main/assets/*_labels_*.json') + glob.glob('app/src/main/assets/*_hi_en.json'):
    labels.update(json.load(open(f)))
param_keys = {k for k, v in labels.items() if '{' in v.get('hi', '') or '{' in v.get('en', '')}
violations = []
for f in sorted(glob.glob('feature/*/src/main/java/**/*.kt', recursive=True)):
    content = open(f).read()
    for m in re.finditer(r'WiomLabels\.get\(\"([^\"]+)\"\)', content):
        key = m.group(1)
        if key in param_keys:
            line = content[:m.start()].count('\n') + 1
            violations.append(f'{f.split(\"/\")[-1]}:{line} — get(\"{key}\") but label has placeholders')
if violations:
    print(f'BLOCKED — {len(violations)} Rule 7 violations:')
    for v in violations: print(f'  {v}')
else:
    print('CHECK 2 PASSED: No get() on parameterized labels')
"
```

### Check 3: No raw hex colors in screen files (android-rendering Rule 2)

```bash
grep -rn 'Color(0x' feature/ --include="*Screen.kt" --include="*Content.kt" --include="*Sheet.kt" && echo "BLOCKED — raw hex colors found" || echo "CHECK 3 PASSED: No raw hex colors"
```

### Check 4: Text input screens have imePadding (android-system-ui)

```bash
for f in $(grep -rl 'TextField\|TextInput\|KeyboardOptions' feature/ --include="*.kt"); do
    grep -q 'imePadding' "$f" || echo "BLOCKED — $f has text input but no imePadding()"
done
echo "CHECK 4 DONE"
```

### Check 5: No per-type task screens (android-rendering Rule 3)

```bash
find feature/ -name "*InstallScreen*" -o -name "*RestoreScreen*" -o -name "*NetboxScreen*" | grep . && echo "BLOCKED — per-type screens found" || echo "CHECK 5 PASSED"
```

### Check 6: Mock mode covers all operations (android-mock-data-governance Rule 1)

```bash
# Every repository call in ViewModel should have a useMockData guard
for f in $(grep -rl 'repository\.' feature/ --include="*ViewModel.kt"); do
    unguarded=$(grep -n 'repository\.' "$f" | grep -v 'useMockData' | grep -v '//' | head -5)
    if [ -n "$unguarded" ]; then
        echo "WARNING — $f has repository calls without mock guard:"
        echo "$unguarded"
    fi
done
echo "CHECK 6 DONE"
```

### Check 7: Repository flows have flowOn(Dispatchers.IO)

```bash
# Every Flow-returning function in a repository must have flowOn
violations=0
for f in $(grep -rl 'fun.*Flow<' core/data/ --include="*.kt" 2>/dev/null); do
    missing=$(grep -n 'fun.*Flow<' "$f" | while read line; do
        linenum=$(echo "$line" | cut -d: -f1)
        # Check if flowOn appears anywhere in the function body (next 20 lines)
        tail -n +"$linenum" "$f" | head -20 | grep -q 'flowOn' || echo "$f:$linenum"
    done)
    if [ -n "$missing" ]; then
        echo "BLOCKED — Flow without flowOn: $missing"
        violations=1
    fi
done
[ "$violations" -eq 0 ] && echo "CHECK 7 PASSED: All repository flows have flowOn(Dispatchers.IO)"
```

### Check 8: No Column + verticalScroll in screen files

```bash
grep -rl 'verticalScroll' feature/ --include="*Screen.kt" --include="*Content.kt" 2>/dev/null && echo "BLOCKED — verticalScroll found in screen file. Use LazyColumn for screens with multiple cards." || echo "CHECK 8 PASSED: No verticalScroll in screen files"
```

### Check 9: No animateContentSize on list items

```bash
grep -rn 'animateContentSize' feature/ --include="*.kt" | grep -i 'Row\|Item\|Entry\|Card' && echo "BLOCKED — animateContentSize on list/row item causes layout thrashing" || echo "CHECK 9 PASSED: No animateContentSize on list items"
```

### Check 10: DTO @SerialName matches actual wire field names

Every `@SerialName` annotation in a network DTO must match the **exact** field name the server sends on the wire. A mismatch means kotlinx.serialization silently ignores the incoming value and leaves the property at its default — you get `null`, `""`, `0`, or `false` with zero indication that anything went wrong.

> **A mismatched @SerialName silently returns the default value — no crash, no error log, just empty/zero data. This is the hardest bug to detect.**

```bash
# Extract all @SerialName values from core/network/ DTOs for manual cross-reference against SC
grep -rn '@SerialName' core/network/ --include="*.kt" | sed 's/.*@SerialName("\([^"]*\)".*/\1/' | sort -u
echo "---"
echo "Cross-reference EVERY name above against the actual API wire field names (check OkHttp logcat)."
echo "If any name differs from the actual wire, fix it BEFORE building."
echo "CHECK 10 DONE — manual verification required"
```

> **The actual wire is the source of truth.** Inspect the OkHttp logging interceptor output (or `adb logcat | grep OkHttp`) to confirm the JSON field names the server actually sends. The `@SerialName` MUST match the **actual wire field name**. If a spec says `authority_entity_id` but the server sends `id`, the DTO must use `@SerialName("id")`.

---

### Check 11: Skills structure is consistent

Run only when this build's changes touched `docs/skills/` or `.claude/skills/`. Exits non-zero on
failure and prints every problem.

```bash
tools/verify-skills.sh
```

Catches: a skill whose `name:` doesn't match its directory, skill frontmatter in a file that isn't
`SKILL.md`, a skill referenced in docs but never registered in `.claude/skills/`, a dangling
symlink, and a library version quoted in `android-general-libraries` that isn't in
`gradle/libs.versions.toml`. Every one of these shipped undetected before 2026-09-14 — a skill that
cannot load fails silently, which is exactly why it needs an automated check.

---

### Check 12: Token values live in exactly one place

Run when this build's changes touched `WiomTokens.kt`, `colors.xml`, `docs/features/`, or any UI
colour. Exits non-zero on failure and prints every problem.

```bash
tools/verify-tokens.sh            # gate mode
tools/verify-tokens.sh --report   # also prints the full doc-vs-code drift
```

`WiomTokens.kt` is the single source of truth for every token value. This check enforces that
nothing else defines one: no hex restated in the Component Registry, no doc quoting a hex that
contradicts the token named beside it, no `colors.xml` drift, no new hardcoded colour literal outside
`theme/`, and no doc naming a `WiomColors`/`WiomTextStyle` member that does not exist.

Catches the 2026-09-15 finding: `statePositive` was corrected in code on 2026-04-15, the Component
Registry kept publishing the old Material value for five months, as did three Visual Specs. The
audit found 19 distinct stale values across 11 feature documents, not one.
Separately, `Install_Flow_Visual_Spec_v2.2.0` named 13 `WiomColors` members that have never existed
— zero Kotlin files use any of them, so every attempt to build from that spec produced code that
would not compile. Both failure modes were invisible to every other check in this gate.

Note Check 3 already blocks raw hex in screens; Check 12 covers the other direction — the documents
and mirrors that tell you *which* hex to use.

---

## Agent Workflow (mandatory)

```
1. Write/modify code
2. Run ALL 12 checks above
3. Fix every BLOCKED violation
4. Re-run checks — all must PASS
5. ONLY THEN: ./gradlew assembleDebug
6. Install on device
```

**If the agent skips this gate and a violation reaches the user's phone, it is a process failure — not a code bug.**

---

## When to Run

- Before EVERY `./gradlew assembleDebug`
- After EVERY code modification, before building
- After agent subprocesses complete their work (they may have introduced violations)

## When NOT to Run

- Never skip because "it's just a small change"
- Never skip because "I'm confident the code is correct"
- Never skip because "I already checked manually"

The gate runs. Every time. No exceptions.
