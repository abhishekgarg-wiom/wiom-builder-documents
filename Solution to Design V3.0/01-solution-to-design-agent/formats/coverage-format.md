# COVERAGE.md format

Status: v1.1 DRAFT, awaiting Ashish Agrawal's lock (pre-check added 2026-11-25). Written by solution-critic-agent in COVERAGE mode at E12; checked by `checks/s2dcheck.py coverage`; shown at Gate E and carried into the handoff.

## Header

```
# Coverage — <slug> (<app>)

Status: v<n> · Checker: solution-critic-agent, COVERAGE mode [— IN-SESSION, not independent]
APK: build/<file> SHA-256 <first 12> · Build report: BUILD_REPORT.E.md · Capture: prototype/capture/flow.json <ts> · Trace: PRD_TRACE.md v<n> · Workflow: SOLUTION_WORKFLOW.md v<n> · Corner cases: CORNER_CASES.md v<n>
```

**Pre-check (`COVERAGE.PRE.md`).** The same format, written while the prototype is being captured (procedure §8). The header's `Capture:` names the build's capture folder from `BUILD_REPORT.E.md` instead of `flow.json`, and "Shown in" holds those capture ids. The checker is not run on a pre-check; Gate E reads only `COVERAGE.md`.

## §0 Verdict

`## §0 Verdict`, then `Verdict: PASS | PUSHBACK | BLOCK` and the counts per status. PASS needs every app-facing PRD item and every `MUST` corner case to be `SHOWN`, `OUT`, `SERVER`, `WAITING PRD-<n>` or `RULED`, with nothing `NOT BUILT`, `PARTIAL` or `BLOCKED` among them. An item the builder has ruled on (a block accepted, a case ruled out of scope) is `RULED`, so a gap no lane can close still has a way to Gate E: the builder's own words.

## §1 PRD items

`## §1 PRD items`: one row per app-facing row of the trace:

`| PRD id | Status | Shown in | Evidence | Note |`

| Status | Means | Shown in |
|---|---|---|
| `SHOWN` | The APK does what the item says, and a capture proves it | capture screen IDs from `flow.json`, comma separated (at least one) |
| `PARTIAL` | Some of it is in the APK; the note says what is missing | the screens that show the part |
| `NOT BUILT` | The item applies to this app and the APK does not do it | `—` |
| `OUT` | The workflow's §8 placed it out of scope, with its reason | `—` |
| `SERVER` | The behaviour is the server's; the mock stands in and `BUILD_REPORT.F.md` or `BUILD_REPORT.E.md` lists the contract | the screens that show the mocked answer |
| `BLOCKED` | The capture could not reach it; `flow.json` lists it under blocked | the blocked ID |
| `WAITING PRD-<n>` | It depends on an open PRD question; the note says what the build does meanwhile | the screens, if any |
| `RULED` | The builder ruled on it before Gate E (a block accepted, a case ruled out); the note cites the `RULING` line's time | the screens, if any |

Evidence: what in the capture proves it (the dump text, the tap, the scenario), never "looks right".

## §2 Corner cases

`## §2 Corner cases`: `| CC-<n> | Status | Shown in | Note |`, one row per row in `CORNER_CASES.md` §2 (a group row lists the same ids), with the same statuses. Shown in holds capture screen IDs only; the scenario that opens the case goes in Note.

## §3 Findings

`## §3 Findings`: numbered; each says what is missing or wrong, the PRD id or `CC-` id, the owner lane, and the question for the builder, if any.
