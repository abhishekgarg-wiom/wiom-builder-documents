# CORNER_CASES.md format

Status: v1.0 DRAFT, awaiting Ashish Agrawal's lock. Written by corner-case-agent at E0, cold; checked by `checks/s2dcheck.py corners`; read by every pass-E lane.

Contents: 1 Header · 2 §0 Verdict · 3 Classes · 4 §1 Coverage map · 5 §2 Cases · 6 §3 Questions

## 1. Header

```
# Corner Cases — <slug> (<app>)

Status: v<n> · Scanner: corner-case-agent (cold) [— IN-SESSION, not independent]
Scanned: SOLUTION_WORKFLOW.md v<n> · PRD_TRACE.md v<n> · pass-F/JOURNEY_MAP.md <ts> · pass-F/SCREEN_HIERARCHY.md <ts> · pass-F/BUILD_REPORT.F.md · prototype/capture <ts> · CODE_TRUTH_REPORT.md <ts>
```

## 2. §0 Verdict

`## §0 Verdict`, then three lines: `Cases: <n> (MUST <a> · SHOULD <b> · COULD <c>)`, `PRD-silent: <k>`, `New beyond the workflow's §4: <m>`; then up to five highlights, most serious first.

## 3. Classes

The scan walks every happy flow against every class. The list is closed; a case that fits none is `K0`, with a line in §0 saying why the list missed it (a proposal for this file).

| Class | Name | Look for |
|---|---|---|
| K1 | Refusal | Every MUST NOT and validation the server or the app refuses, and what the user must learn from the refusal |
| K2 | Boundary | Limits, minimums, maximums, windows, the exact edge of each configured value (`C-` ids) |
| K3 | Race and duplicate | Two people (owner and Admin), two devices, a double tap, a request that arrives after the state moved |
| K4 | Timing | Expiry, a scheduled start or end passing while the screen is open, a stale screen, a reminder that comes late |
| K5 | Failure | Server error, timeout, partial success, retry, a call that succeeded but whose answer was lost |
| K6 | Offline and slow | No network on open, network lost mid-flow, slow load, what is cached |
| K7 | Role and permission | Who may act (owner, Admin, technician, a role with no right), system permission prompts, a revoked role |
| K8 | Data shape | None, one, many, a very long text, a missing field, an unknown server state, old data from before the release |
| K9 | Entry and re-entry | Opened from a push or deep link, cold start, Back, process death, an app update mid-flow, leaving and coming back |
| K10 | Collision with another feature | Another banner, full-page notice, task or flow wanting the same moment or surface |
| K11 | Reversal | Edit, cancel, undo, change of mind after submitting, the same action done twice in a row |
| K12 | Silence and understanding | The user does nothing; the first time; low literacy; a likely misreading; a shared phone |

## 4. §1 Coverage map

`## §1 Coverage map`: one row per class, one column per happy flow: `| Class | HF-1 | HF-2 | … |`. Each cell holds the case IDs found there, or `N/A — <reason>` (at most 12 words). No empty cell.

## 5. §2 Cases

`## §2 Cases`: one row per case, or per group:

`| CC-<n> | Class | From | Trigger | PRD says | The user must be able to | Owner | Severity | Source |`

| Column | Values |
|---|---|
| CC-<n> | The workflow's §4 IDs keep their numbers; new cases take the numbers the launch gives (one series per run, shared by both apps). A group row lists each id (`CC-1, CC-4, CC-24`), never a range |
| Class | `K0`–`K12` |
| From | `HF-<n> step <k>`, or `S-<n>` |
| Trigger | What makes the case happen, in one line |
| PRD says | The PRD id and its words (at most 20), or `PRD-SILENT` |
| The user must be able to | What the user needs to know or do in the case: intent, never copy, never a screen design |
| Owner | The lane that must design it: `journey` · `hierarchy` · `ui-elements` · `motion` · `spec-author` · `copy` · `attention` · `comms` · `measurement`, and on the customer side `payment-flows` · `recharge-understanding` · `belief-stabilization`; or `backend` (the server must behave; the app shows it) · `PRD owner` (only the PRD can decide). Several owners are comma-separated |
| Severity | `MUST` (a PRD rule or a guardrail depends on it, or the user is stuck or misled without it) · `SHOULD` (likely, costly to the user, and it changes a screen or a promise) · `COULD` (rare, cheap to leave, or served by a state already designed) |
| Source | `WORKFLOW §4`, or `NEW — <evidence>`: a PRD id, a capture id, a code reference (`repo file:line @ commit`) |

**Groups.** Cases whose user lands on the same state (one failed state, one "already done" state) are one group row: the lanes design that state once, and coverage still finds each id. **Size.** Lanes design states, not rows: for a PRD under about 10 screens, expect about as many rows as distinct states, not as causes.

A case the PRD names is never `PRD-SILENT`. A `MUST` case is never left without an owner.

## 6. §3 Questions

`## §3 Questions for the PRD owner`: `| PRD-<n> | CC ids | Question |` for every `PRD-SILENT` case whose right behaviour is a product rule rather than a design choice. The operator ledgers each and logs `PRD QUESTION`.
