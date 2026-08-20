---
name: debug-api
description: Build, install, and run the app then capture and analyze API failures from OkHttp logs. Use this when investigating why specific endpoints fail, return unexpected status codes, or get canceled. Reports request/response pairs, failure reasons, and cascade effects (e.g. coroutine cancellation chains).
argument-hint: "[variant: stagingDebug|mockDebug]"
allowed-tools: Bash
---

## Task

Debug API failures in the Wiom CSP Android app by running it and analyzing OkHttp logs.

## Steps

**1. Determine build variant**

Use `$ARGUMENTS` if provided (e.g. `stagingDebug`, `mockDebug`). Default to `stagingDebug`.

**2. Build and install**

```
./gradlew :app:assemble<Variant>
adb install -r app/build/outputs/apk/<flavor>/<type>/app-<flavor>-<type>.apk
```

If the build fails, report the error and stop.

**3. Launch the app**

```
adb shell am force-stop com.wiom.csp.<flavor>
adb shell am start -n com.wiom.csp.<flavor>/com.wiom.csp.MainActivity
```

Package suffix: `staging` for stagingDebug, `mock` for mockDebug.

**4. Capture logs**

Wait ~6 seconds for the app to load, then:

```
PID=$(adb shell pidof com.wiom.csp.<flavor> | tr -d '\r')
adb logcat -d 2>&1 | grep "$PID"
```

**5. Parse and report**

Scan the captured logs and produce the report below. Focus on lines tagged `okhttp.OkHttpClient` and `Wiom::`.

---

## Report format

Print this report after capturing logs:

```
## API Debug Report — <variant> — <timestamp>

### Requests fired
| # | Method | Endpoint | Status | Duration |
|---|--------|----------|--------|----------|
| 1 | GET    | /home/strip | 200 | 480ms |
| 2 | GET    | /home/strip/quality | 500 | 473ms |
| 3 | GET    | /home/strip/connections | CANCELED | — |
...

### Failures
For each non-2xx or CANCELED request:
- **<endpoint>** → <status>
  - Response body: <body if present>
  - Cascade: <list any requests that were canceled as a consequence>
  - Likely cause: <your diagnosis>

### Repository / ViewModel logs
Paste relevant Wiom:: tagged lines (assurance, feed, refresh, error).

### Diagnosis
- Root cause: <one sentence>
- Client-side fix available: yes/no
- Recommendation: <what to fix or what to tell the backend team>
```

---

## Cascade detection

A CANCELED request is a cascade victim if:
- A sibling request in the same parallel batch failed first, AND
- The cancel happens within ~50ms of that failure

This indicates `coroutineScope` (not `supervisorScope`) was used — one failure kills all siblings.

## Notes

- The app uses OkHttp logging interceptor tagged `okhttp.OkHttpClient`
- App-level logs use `Wiom::` prefix (e.g. `Wiom::HomeViewModel::refresh`, `Wiom::CachingTaskRepository::assurance`)
- Chucker notifications appear for every intercepted request — ignore those
- Firebase/Crashlytics errors about missing API key are pre-existing noise — ignore them
- The staging flavor hits `https://csp-gateway-service-qa.i2e1agents.in`
