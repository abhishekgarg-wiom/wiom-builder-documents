# Coverage — example-payout-delay (CSP)

Status: v1 · Checker: solution-critic-agent, COVERAGE mode
APK: build/example.apk SHA-256 0123456789ab · Capture: prototype/capture/flow.json 2027-01-04 · Trace: PRD_TRACE.md v1 · Workflow: SOLUTION_WORKFLOW.md v1 · Corner cases: CORNER_CASES.md v1

## §0 Verdict

Verdict: PASS

## §1 PRD items

| PRD id | Status | Shown in | Evidence | Note |
|---|---|---|---|---|
| G1 | SHOWN | hf1-details | dump: "5 Jan" | |
| R1 | SHOWN | hf1-details | | |
| R1a | SHOWN | hf1-details | | |
| R1b | SHOWN | hf1-push | | |
| R1 MUST NOT (i) | SHOWN | hf1-details | | |
| R2 | SHOWN | hf2-asked | | |
| R2a | SHOWN | hf2-asked | | |
| R2 MUST NOT (i) | SHOWN | cc1-already | | |
| AC-R1-1 | SHOWN | hf1-details | | |
| AC-R2-1 | SHOWN | cc1-already | | |
| AC-FAIL-1 | SHOWN | cc2-offline | | |
| T1 | SHOWN | hf1-details | | |
| T2 | SHOWN | hf1-push | | |
| T3 | OUT | — | workflow §8 | |
| T-1 | OUT | — | workflow §8 | |

## §2 Corner cases

| CC-<n> | Status | Shown in | Note |
|---|---|---|---|
| CC-1 | SHOWN | cc1-already | |
| CC-2 | SHOWN | cc2-offline | |
| CC-3 | WAITING PRD-2 | cc3-date-passed | shows the old date meanwhile |

## §3 Findings

None.
