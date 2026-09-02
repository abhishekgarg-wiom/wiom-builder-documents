The test case file path is: $ARGUMENTS

---

## Help

If the sole argument is `help`, `-h`, or `--help`, print the following and stop immediately.

```
/dev:run-test — Execute QA acceptance tests and generate a final HTML report

USAGE
  /dev:run-test <path-to-test-case.md>

ARGUMENTS
  <path-to-test-case.md>   Path to a test case markdown file (required).
                           This file defines the service, acceptance criteria,
                           unit test references, E2E checks, and DB/Datadog evidence points.

OPTIONS
  help | -h | --help     Show this help and exit.
  --dry-run | -n         Parse the test case file and show exactly what would be run —
                         Maven command, every HTTP call, every DB query, every Datadog search —
                         without executing any of them. Then asks: "Run tests? (yes/no)"

WHAT IT DOES
  1. Parses the test case MD for service, acceptance criteria, and checks.
  2. Runs unit tests via Maven against the service module.
  3. Executes E2E acceptance criteria by hitting QA REST endpoints (no data seeding).
  4. Verifies DB state via the RDS MCP tools or psql.
  5. Queries Datadog for log/span evidence.
  6. Generates a styled HTML report at docs/os/<feature>-qa-report.html matching the
     WIOM QA report standard (scorecard, AC cards, timeline, unit table, coverage summary).

TEST CASE MD FORMAT
  See the format specification in Step 1 below.

EXAMPLES
  /dev:run-test docs/test-cases/restore-attention-model-test-cases.md
  /dev:run-test docs/test-cases/pdp-auth-service-test-cases.md
```

---

## Step 0 — Argument validation

**Step 0a — Strip flags first**

Before resolving the file path, scan all tokens for flags:
- `--dry-run` or `-n` → set `DRY_RUN=true`, remove from token list
- `--help` / `-h` / `help` → already handled above

If no path token remains after stripping: print usage and stop.

Resolve the remaining argument as a file path:
```bash
ls "<path>" 2>/dev/null && echo EXISTS || echo NOT_FOUND
```
If the file does not exist: print error and stop.
```
Error: test case file not found — <path>
```

---

## Step 1 — Parse the test case file

Read the entire test case markdown file. The file MUST follow this structure:

```markdown
# Test Suite: <Feature Name>
## Service: <service-folder-name>         # e.g. csp-tas-service
## Spec: <spec-file-path-or-name>         # e.g. restore-attention-model-spec-v1.0
## Environment: QA
## Tester: <name>                         # e.g. Rahul Nijhawan

---

## Infrastructure
<!-- Optional section: describe QA infra relevant to this test suite -->
- Endpoint: <url-or-path>
- Auth: <auth method>
- <any other infra notes>

---

## Test Data
<!-- Describe existing test data to use — NO seeding; observe only -->
- Connection ID: <id>
- CSP ID: <id>
- <any other relevant IDs or state preconditions>

---

## Acceptance Criteria

### <AC-ID> · <B.R. ref>
**Title**: <one-line description>
**Given**: <precondition>
**When**: <action or trigger>
**Then**:
- <outcome 1>
- <outcome 2>

**E2E Checks**:
- [ ] <check: what to call / query / observe and what to assert> [evidence: <DB table or log keyword>]

**Unit Tests**: <TC-01, TC-02, ...>   # reference names from the unit test suite

---
<!-- Repeat for each acceptance criterion -->
```

Extract from the parsed file:
- `SERVICE` — the service folder name (e.g. `csp-tas-service`)
- `SPEC` — the spec name for the report header
- `TESTER` — tester name for the report footer
- `INFRA` — infra metadata list (may be empty)
- `TEST_DATA` — test data entries (may be empty)
- `ACCEPTANCE_CRITERIA` — list of AC objects:
  - `id` — e.g. `AC-01`
  - `br_ref` — e.g. `B.R.2`
  - `title`
  - `given`, `when`, `then` — narrative text
  - `e2e_checks` — list of check items (what to call/query and what to assert)
  - `unit_tests` — list of TC references
- `feature_name` — derived from the test suite title (kebab-case)

If the file is missing any of `Service:` or `Acceptance Criteria` section: print error and stop.

Print a parse summary:
```
Parsed test case file: <path>
  Service      : <service-folder>
  Spec         : <spec-name>
  Feature      : <feature-name>
  Environment  : QA
  Tester       : <tester>
  AC count     : N
  E2E checks   : N
  Unit TC refs : N
```

---

## Step 1b — Dry-run output (only when DRY_RUN=true)

If `DRY_RUN=true`, print the following preview and **stop — do not run any test, query, or HTTP call yet**:

```
DRY RUN — /dev:run-test
════════════════════════════════════════════════════════
No tests will be executed yet. This is a preview only.

Test case file : <path>
Service        : <service-folder>
Spec           : <spec-name>
Environment    : QA · https://<service>-qa.i2e1agents.in

── Unit Tests ───────────────────────────────────────────
Command that WOULD run:
  mvn test -f services/<service-folder>/pom.xml -q

TC references in test case file:
  TC-01  <method-name>  (B.R.N)
  TC-02  <method-name>  (B.R.N)
  ...  (N total)

── E2E Acceptance Criteria ──────────────────────────────
N acceptance criteria, N total checks:

  AC-01 · B.R.N  "<title>"
    [ ] HTTP  <METHOD> https://<host>/<path>  → expect <status>
    [ ] DB    SELECT <cols> FROM <table> WHERE id='<placeholder>'
    [ ] Log   Datadog: service:<service> keyword "<keyword>"

  AC-02 · B.R.N  "<title>"
    [ ] DB    SELECT <cols> FROM <table> WHERE id='<placeholder>'
    ...

  (⏸ Gated: N checks blocked on dependencies)
  (⏳ Pending: N checks require manual action)

── Report ───────────────────────────────────────────────
Would write: docs/os/<feature-name>-qa-report.html

════════════════════════════════════════════════════════
Run tests? (yes / no)
```

If the user answers **"yes"**: continue to Step 2 and execute the full test run.
If the user answers **"no"**: stop — nothing has been executed.

---

## Step 2 — Resolve service paths and infrastructure

Derive paths:
- **Service module**: `services/<SERVICE>/`
- **Service pom**: `services/<SERVICE>/pom.xml`

Verify the service module exists:
```bash
ls services/<SERVICE>/pom.xml 2>/dev/null && echo EXISTS || echo MISSING
```
If pom.xml is missing: print a warning but continue (unit test phase will fail gracefully).

Identify the QA base URL for the service. Map service folder to QA hostname:
```
csp-tas-service                   → csp-tas-service-qa.i2e1agents.in
csp-gateway-service               → csp-gateway-service-qa.i2e1agents.in
csp-support-resolution-service    → csp-support-resolution-service-qa.i2e1agents.in
csp-compensation-service          → csp-compensation-service-qa.i2e1agents.in
csp-quality-service               → csp-quality-service-qa.i2e1agents.in
csp-capacity-coverage-service     → csp-capacity-coverage-service-qa.i2e1agents.in
csp-demand-allocation-service     → csp-demand-allocation-service-qa.i2e1agents.in
csp-connection-lifecycle-service  → csp-connection-lifecycle-service-qa.i2e1agents.in
csp-visibility-service            → csp-visibility-service-qa.i2e1agents.in
csp-enforcement-service           → csp-enforcement-service-qa.i2e1agents.in
csp-exit-service                  → csp-exit-service-qa.i2e1agents.in
csp-asset-custody-service         → csp-asset-custody-service-qa.i2e1agents.in
csp-registry-service              → csp-registry-service-qa.i2e1agents.in
```
For any unlisted service, derive: `<SERVICE>-qa.i2e1agents.in`.

Check health endpoint:
```bash
curl -s https://<QA_HOST>/public/health
```
Record the health response. If service is unreachable, mark all E2E checks as `⏳ UNREACHABLE` but continue with unit tests.

---

## Step 3 — Run unit tests

Run Maven test against the service module:
```bash
mvn test -f services/<SERVICE>/pom.xml -q 2>&1 | tail -60
```

Parse the output to extract:
- **Total test count** — from `Tests run: N, Failures: 0, Errors: 0`
- **Pass count** and **fail count**
- **Test class names and method names** that appear in the output
- **Any failures** — capture the full failure message

For each TC reference listed in the test case file under `Unit Tests:`, check whether a corresponding test method name appears in the Maven output (partial match on TC name is acceptable).

Record per AC:
- Which referenced unit TCs passed
- Which referenced unit TCs had no match in output (mark as `⚠️ TC not found in output`)

Store the full unit test summary:
```
Unit tests: N total, N passed, N failed
Classes run: <class1>, <class2>, ...
```

If Maven is not available or pom.xml is missing: record `Unit tests: SKIPPED (pom.xml not found)`.

---

## Step 4 — Execute E2E acceptance criteria checks

For each acceptance criterion:
1. Parse each `E2E check` item to determine what action is needed:
   - If the check references a URL, method, or endpoint → construct and execute the HTTP call
   - If the check references a DB table/column → query it via MCP RDS tool or psql
   - If the check references a log keyword or Datadog → query Datadog logs/spans
   - If the check is observational (no explicit action) → record as `Manual observation required`

### 4a — HTTP endpoint checks

For each HTTP check, construct the curl command:
```bash
curl -s -w '\nHTTP:%{http_code}' \
  -X <METHOD> https://<QA_HOST>/<path> \
  -H 'Content-Type: application/json' \
  [-H 'Authorization: Bearer <token>'] \
  [-d '<body>']
```

Rules:
- If the check specifies a correlation ID, inject it as `X-Correlation-Id`
- If the check requires a Bearer token but none is provided in the test case file, note `Auth: requires bearer token — skipped or use test CSP JWT`
- Record: HTTP status code, response body excerpt (first 500 chars), timestamp

### 4b — Database state checks

For each DB check referencing a table:
- Use the appropriate MCP RDS tool (`mcp__rds-<service>__query`) for the service
- Query only — never INSERT, UPDATE, or DELETE (E2E observational only)
- Query the relevant table for the record matching the test data IDs from the test case file
- Record: exact column values observed, timestamp

Map service to RDS MCP tool:
```
csp-tas-service                  → mcp__rds-csp-tas-service__query
csp-gateway-service              → mcp__rds-csp-gateway-service__query
csp-support-resolution-service   → mcp__rds-support-resolution-service__query
csp-compensation-service         → mcp__rds-csp-compensation__query
csp-quality-service              → mcp__rds-csp-quality-service__query
csp-capacity-coverage-service    → mcp__rds-csp-capacity-coverage-service__query
csp-demand-allocation-service    → mcp__rds-demand-allocation-service__query
csp-connection-lifecycle-service → mcp__rds-csp-connection-lifecycle-service__query
csp-enforcement-service          → mcp__rds-csp-enforcement-service__query
csp-exit-service                 → mcp__rds-csp-exit-service__query
csp-visibility-service           → mcp__rds-csp-visibility-service__query
```

### 4c — Datadog log/span checks

For each check referencing logs or Datadog, use `mcp__datadog__datadog_list_logs` or `mcp__datadog__datadog_list_spans`:
- Filter by `service:<SERVICE>` and any keyword from the check description
- Time range: last 24 hours unless the test data specifies a specific timestamp
- Record: matching log line excerpts (first 3 hits), timestamp, severity

### 4d — Score each check

After executing all checks, score each E2E check as:
- `✅ PASS` — assertion confirmed via HTTP response, DB query, or Datadog evidence
- `❌ FAIL` — assertion contradicted by evidence
- `⏳ PENDING` — requires manual action (e.g. user interaction, app-team sign-off)
- `⏸ GATED` — blocked on another PRD or feature that hasn't shipped
- `⚠️ SKIPPED` — infrastructure unreachable or auth required

Score each AC overall:
- `✓ Pass — E2E` — all E2E checks pass
- `✓ Unit` — no E2E checks, but unit TCs all pass
- `✓ Pass — E2E + Unit` — both pass
- `⏳ Pending` — at least one check is PENDING with no FAIL
- `⏸ Gated` — at least one check is GATED
- `✗ Fail` — at least one check FAILED

---

## Step 5 — Build the scorecard

Compute:
- `logic_verified` — count of ACs with overall status `✓ Pass — E2E` or `✓ Pass — E2E + Unit`
- `unit_tests_pass` — total Maven unit test count (from Step 3)
- `e2e_pass` — count of ACs with E2E pass
- `gated` — count of ACs with status `⏸ Gated`
- `pending` — count of ACs with status `⏳ Pending`
- `total_checks` — total E2E check items across all ACs
- `checks_passed` — count with status PASS

---

## Step 6 — Build the E2E timeline

From the timestamps collected in Step 4 (HTTP calls, DB observations, Datadog log timestamps), reconstruct a chronological event timeline:
- Each event: timestamp (UTC), event name, brief description + evidence reference
- Order by ascending timestamp
- If no timestamps are available, skip the timeline section

---

## Step 7 — Generate the HTML report

Generate a single self-contained HTML file at:
```
docs/os/<feature-name>-qa-report.html
```

The report MUST match the visual style of the WIOM QA report standard (described below). It must open in a browser without a build server.

### 7.1 — HTML structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>QA Report — <feature-name> (Final)</title>
  <style>
    /* Full CSS from §7.2 */
  </style>
</head>
<body>

  <!-- HEADER -->
  <div class="header">
    <div class="header-meta">
      <span class="badge badge-env">QA · ap-south-2</span>
      <!-- One badge per dimension: E2E result, unit test count, report status -->
    </div>
    <h1><Feature Name> — Final QA Report</h1>
    <p>
      Spec: <strong><spec-name></strong> &nbsp;·&nbsp;
      Service: <strong><service-folder></strong> &nbsp;·&nbsp;
      Date: <strong><today-YYYY-MM-DD></strong> &nbsp;·&nbsp;
      Tester: <strong><tester> + Claude Code</strong>
    </p>
  </div>

  <div class="container">

    <!-- SCORECARD -->
    <!-- LEGEND -->
    <!-- INFRA SETUP (if infra section was in test case file) -->
    <!-- TEST DATA (if test data section was in test case file) -->
    <!-- ACCEPTANCE CRITERIA LIST -->
    <!-- E2E TIMELINE (if timestamps available) -->
    <!-- UNIT TEST SUMMARY TABLE -->
    <!-- SPEC COVERAGE SUMMARY TABLE -->
    <!-- FOOTER -->

  </div>
</body>
</html>
```

### 7.2 — CSS (copy verbatim into every report)

```css
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
body {
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  background: #f4f6f9; color: #1a1d23; line-height: 1.6;
}
.header {
  background: linear-gradient(135deg, #1a1d23 0%, #2d3748 100%);
  color: #fff; padding: 40px 48px 36px;
}
.header-meta { display: flex; align-items: center; gap: 12px; margin-bottom: 12px; flex-wrap: wrap; }
.badge {
  display: inline-flex; align-items: center; gap: 6px;
  font-size: 11px; font-weight: 600; letter-spacing: .5px; text-transform: uppercase;
  padding: 4px 10px; border-radius: 20px;
}
.badge-env  { background: #2563eb22; color: #93c5fd; border: 1px solid #2563eb55; }
.badge-pass { background: #16a34a22; color: #86efac; border: 1px solid #16a34a55; }
.badge-fail { background: #dc262622; color: #fca5a5; border: 1px solid #dc262655; }
.badge-unit { background: #7c3aed22; color: #c4b5fd; border: 1px solid #7c3aed55; }
.header h1  { font-size: 28px; font-weight: 700; margin-bottom: 6px; }
.header p   { font-size: 14px; color: #94a3b8; }
.container  { max-width: 1100px; margin: 0 auto; padding: 36px 24px 64px; }
.scorecard  {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 16px; margin-bottom: 36px;
}
.score-card {
  background: #fff; border-radius: 12px; padding: 20px 24px;
  box-shadow: 0 1px 3px rgba(0,0,0,.08); border-top: 4px solid var(--color);
}
.score-card .num { font-size: 36px; font-weight: 700; color: var(--color); }
.score-card .lbl { font-size: 12px; color: #64748b; margin-top: 2px; text-transform: uppercase; letter-spacing: .4px; }
.section { background: #fff; border-radius: 12px; padding: 28px 32px; margin-bottom: 24px; box-shadow: 0 1px 3px rgba(0,0,0,.07); }
.section-title {
  font-size: 15px; font-weight: 700; text-transform: uppercase; letter-spacing: .6px;
  color: #475569; border-bottom: 2px solid #f1f5f9; padding-bottom: 12px; margin-bottom: 20px;
  display: flex; align-items: center; gap: 8px;
}
table { width: 100%; border-collapse: collapse; font-size: 13.5px; }
thead th {
  background: #f8fafc; text-align: left; padding: 10px 14px;
  font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: .5px;
  color: #64748b; border-bottom: 2px solid #e2e8f0;
}
tbody tr { border-bottom: 1px solid #f1f5f9; }
tbody tr:last-child { border-bottom: none; }
tbody td { padding: 11px 14px; vertical-align: top; }
tbody tr:hover { background: #fafbfd; }
.chip {
  display: inline-flex; align-items: center; gap: 5px;
  padding: 3px 10px; border-radius: 20px;
  font-size: 11.5px; font-weight: 600; white-space: nowrap;
}
.chip-pass     { background: #dcfce7; color: #15803d; }
.chip-unit     { background: #ede9fe; color: #6d28d9; }
.chip-e2e-pend { background: #fef3c7; color: #92400e; }
.chip-gated    { background: #f1f5f9; color: #475569; }
.chip-fail     { background: #fee2e2; color: #991b1b; }
.chip-info     { background: #eff6ff; color: #1d4ed8; }
.chip-skip     { background: #f0fdf4; color: #166534; }
code {
  font-family: "SF Mono", "Fira Mono", monospace;
  font-size: 12px; background: #f1f5f9; color: #0f172a;
  padding: 2px 6px; border-radius: 4px;
}
.code-block {
  background: #0f172a; color: #e2e8f0; padding: 16px 20px;
  border-radius: 8px; font-family: "SF Mono", "Fira Mono", monospace;
  font-size: 12.5px; line-height: 1.7; overflow-x: auto; margin: 12px 0;
}
.code-block .key { color: #7dd3fc; }
.code-block .val { color: #86efac; }
.code-block .cmt { color: #64748b; }
.code-block .url { color: #f9a8d4; }
.ac-list { display: flex; flex-direction: column; gap: 16px; }
.ac-card { border: 1px solid #e2e8f0; border-radius: 10px; overflow: hidden; }
.ac-card-header {
  display: flex; align-items: center; justify-content: space-between;
  padding: 14px 18px; background: #f8fafc;
}
.ac-id    { font-size: 11px; font-weight: 700; color: #64748b; text-transform: uppercase; letter-spacing: .5px; }
.ac-title { font-size: 14px; font-weight: 600; color: #1e293b; margin-top: 2px; }
.ac-body  { padding: 16px 18px; }
.ac-body .given { color: #475569; font-size: 13px; margin-bottom: 8px; }
.ac-body .given strong { color: #1e293b; }
.ac-checks { display: flex; flex-direction: column; gap: 8px; margin-top: 12px; }
.ac-check {
  display: flex; align-items: flex-start; gap: 10px;
  padding: 10px 12px; background: #f8fafc; border-radius: 7px; font-size: 13px;
}
.ac-check .check-icon { font-size: 15px; margin-top: 1px; flex-shrink: 0; }
.ac-check .check-text { flex: 1; color: #374151; }
.ac-check .check-evidence { font-size: 11.5px; color: #64748b; margin-top: 3px; }
.ac-check.unit-bg { background: #f5f3ff; }
.db-snap { background: #0f172a; border-radius: 8px; overflow: hidden; margin-top: 12px; }
.db-snap-header {
  background: #1e293b; padding: 8px 14px;
  font-size: 11px; font-weight: 600; color: #94a3b8; text-transform: uppercase; letter-spacing: .5px;
}
.db-snap table { color: #e2e8f0; font-family: "SF Mono", monospace; font-size: 12px; }
.db-snap thead th { background: #1e293b; color: #7dd3fc; border-bottom: 1px solid #334155; }
.db-snap tbody tr { border-bottom: 1px solid #1e293b; }
.db-snap td { color: #e2e8f0; }
.db-snap td.highlight { color: #86efac; font-weight: 600; }
.timeline { position: relative; padding-left: 28px; }
.timeline::before { content: ''; position: absolute; left: 9px; top: 6px; bottom: 6px; width: 2px; background: #e2e8f0; }
.tl-item { position: relative; margin-bottom: 20px; }
.tl-item::before {
  content: ''; position: absolute; left: -24px; top: 5px;
  width: 12px; height: 12px; border-radius: 50%; border: 2px solid #fff;
  background: var(--dot-color, #94a3b8); box-shadow: 0 0 0 2px var(--dot-color, #94a3b8);
}
.tl-item .tl-time  { font-size: 11px; color: #64748b; font-family: monospace; }
.tl-item .tl-event { font-size: 13.5px; font-weight: 600; color: #1e293b; margin: 2px 0; }
.tl-item .tl-desc  { font-size: 12.5px; color: #64748b; }
.infra-grid { display: grid; grid-template-columns: 1fr 2fr; gap: 0; }
.infra-grid .ig-key {
  padding: 10px 14px; background: #f8fafc; font-size: 12.5px; font-weight: 600; color: #475569;
  border-bottom: 1px solid #f1f5f9; border-right: 1px solid #f1f5f9;
}
.infra-grid .ig-val {
  padding: 10px 14px; font-size: 13px; color: #1e293b; border-bottom: 1px solid #f1f5f9;
}
.legend { display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 20px; }
.legend-item { display: flex; align-items: center; gap: 6px; font-size: 12px; color: #475569; }
.result-pass  { color: #15803d; font-weight: 700; }
.result-fail  { color: #991b1b; font-weight: 700; }
.result-pend  { color: #92400e; font-weight: 700; }
.result-gated { color: #475569; font-weight: 700; }
.footer { text-align: center; margin-top: 48px; font-size: 12px; color: #94a3b8; }
.footer strong { color: #475569; }
@media (max-width: 640px) {
  .header { padding: 28px 20px; }
  .section { padding: 20px 16px; }
  .scorecard { grid-template-columns: repeat(2, 1fr); }
}
```

### 7.3 — Scorecard cards

Render one card per key metric. Use these colors:
- Logic verified / E2E pass: `#16a34a` (green)
- Unit tests pass: `#7c3aed` (purple)
- Gated/Pending: `#475569` (slate)
- Total checks: `#2563eb` (blue)
- Timeline/Duration: `#0891b2` (cyan)
- Failures (if any): `#dc2626` (red)

### 7.4 — Acceptance criteria cards

For each AC, render an `ac-card` div containing:
- Header: AC ID + BR ref, title, overall status chip
- Body:
  - Given/When/Then narrative
  - `ac-checks` list:
    - For each E2E check: icon (✅ pass / ❌ fail / ⏳ pending / ⏸ gated / ⚠️ skipped), check description, evidence (DB table, log line, HTTP status)
    - For each unit TC: render with `unit-bg` class and 🟣 icon
  - If DB query results were obtained: render a `db-snap` table with the actual data observed
  - If all E2E checks passed: render a green confirmation banner

### 7.5 — E2E timeline section

Render only if at least 3 timestamped events were collected. Title: "End-to-End Flow". Each timeline item:
- Timestamp (UTC)
- Event name (bold)
- Description with `<code>` for IDs, states, and field values
- Dot color: blue for triggers, purple for state changes, green for passes, cyan for infrastructure

### 7.6 — Unit test summary table

Columns: TC | Test method | Spec ref | Result

- For each TC referenced in the test case file: show method name, BR ref, and pass/fail chip
- If Maven output was captured: cross-reference actual test output to confirm pass
- Row at the bottom: total count summary

### 7.7 — Spec coverage summary table

Columns: Spec Item | Description | Status | Notes

Map each AC to its spec reference (B.R., B.A., INV, etc.) and show the overall result. Add a row for:
- Unit test coverage (total pass count)
- E2E flow coverage
- Any infra setup items

### 7.8 — Header badges

Compute badge text dynamically:
- `QA · ap-south-2` (always)
- If any E2E pass: `✓ N AC E2E: PASS`
- If any E2E fail: `✗ N AC: FAIL`
- Unit count: `✓ N Unit Tests: PASS` (or `FAIL` / `SKIPPED`)
- Final Report badge

### 7.9 — Footer

```html
<div class="footer">
  Final report generated by <strong>Claude Code</strong> ·
  <strong><service-folder></strong> · <feature-name> ·
  Updated <today-YYYY-MM-DD>
</div>
```

---

## Step 8 — Save the report

Write the generated HTML to:
```
docs/os/<feature-name>-qa-report.html
```

Ensure the `docs/os/` directory exists:
```bash
mkdir -p docs/os
```

After writing, verify the file exists and print its size:
```bash
ls -lh docs/os/<feature-name>-qa-report.html
```

---

## Step 9 — Print output contract

```
═══════════════════════════════════════════════════════
/dev:run-test — QA Test Run Complete
═══════════════════════════════════════════════════════
Test case file : <input-path>
Service        : <service-folder>
Environment    : QA

Unit tests     : N passed / N total  (<PASS|FAIL|SKIPPED>)
E2E checks     : N passed / N total
  ✓ Pass (E2E) : N acceptance criteria
  ✓ Unit only  : N acceptance criteria
  ⏳ Pending   : N acceptance criteria
  ⏸ Gated      : N acceptance criteria
  ✗ Failed     : N acceptance criteria

Report saved   : docs/os/<feature-name>-qa-report.html

To open the report:
  open docs/os/<feature-name>-qa-report.html
═══════════════════════════════════════════════════════
```

---

## Error handling

| Situation | Action |
|-----------|--------|
| No argument | Print usage and stop |
| Test case file not found | Print error and stop |
| Missing `Service:` line | Print error: "Test case file must include `## Service: <service-folder>`" and stop |
| Service module pom.xml missing | Skip Maven unit tests, record `SKIPPED`, continue |
| QA service health check fails | Mark all E2E checks as `⚠️ UNREACHABLE`, continue with unit tests |
| MCP RDS tool unavailable | Record `DB check: SKIPPED (MCP unavailable)` for affected checks |
| Datadog tool unavailable | Record `Log check: SKIPPED (Datadog unavailable)` for affected checks |
| Report write fails | Print error with path; do not fail the entire run |

---

## Notes on E2E philosophy

- **No data seeding.** This command never writes to the database. All checks are read-only observations of existing QA state.
- **Evidence-based.** Every PASS verdict must cite the specific DB column value, HTTP status, or log line that confirms it.
- **Live DB only.** DB snapshots in the report reflect the actual state at the time the command ran — not expected/theoretical values.
- **Honest status.** If a check cannot be verified (infra down, auth required, gated feature), it must be marked accordingly — never silently marked PASS.
- **Unit tests are a complement.** They verify logic in isolation. E2E verifies the deployed system end-to-end. Both are required for a complete report.
