# COVERAGE.md format

Status: v1.0 DRAFT, awaiting Ashish Agrawal's lock. Written by solution-critic-agent in COVERAGE mode at E12; checked by `checks/s2dcheck.py coverage`; shown at Gate E and carried into the handoff.

## Header

```
# Coverage — <slug> (<app>)

Status: v<n> · Checker: solution-critic-agent, COVERAGE mode [— IN-SESSION, not independent]
APK: build/<file> SHA-256 <first 12> · Capture: prototype/capture/flow.json <ts> · Trace: PRD_TRACE.md v<n> · Workflow: SOLUTION_WORKFLOW.md v<n> · Corner cases: CORNER_CASES.md v<n>
```

## §0 Verdict

`## §0 Verdict`, then `Verdict: PASS | PUSHBACK | BLOCK` and the counts per status. PASS needs every app-facing PRD item and every `MUST` corner case to be `SHOWN`, `OUT`, `SERVER` or `WAITING`, with nothing `NOT BUILT`, `PARTIAL` or `BLOCKED` among them.

## §1 PRD items

`## §1 PRD items`: one row per app-facing row of the trace:

`| PRD id | Status | Shown in | Evidence | Note |`

| Status | Means | Shown in |
|---|---|---|
| `SHOWN` | The APK does what the item says, and a capture proves it | capture screen IDs from `flow.json`, comma separated (at least one) |
| `PARTIAL` | Some of it is in the APK; the note says what is missing | the screens that show the part |
| `NOT BUILT` | The item applies to this app and the APK does not do it | `—` |
| `OUT` | The workflow's §8 placed it out of scope, with its reason | `—` |
| `SERVER` | The behaviour is the server's; the mock stands in and `BUILD_REPORT.md` lists the contract | the screens that show the mocked answer |
| `BLOCKED` | The capture could not reach it; `flow.json` lists it under blocked | the blocked ID |
| `WAITING PRD-<n>` | It depends on an open PRD question; the note says what the build does meanwhile | the screens, if any |

Evidence: what in the capture proves it (the dump text, the tap, the scenario), never "looks right".

## §2 Corner cases

`## §2 Corner cases`: `| CC-<n> | Status | Shown in | Note |`, one row per case in `CORNER_CASES.md` §2, with the same statuses. Shown in names the scenario and the screen IDs.

## §3 Findings

`## §3 Findings`: numbered; each says what is missing or wrong, the PRD id or `CC-` id, the owner lane, and the question for the builder, if any.
