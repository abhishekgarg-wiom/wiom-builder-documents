# Corner Cases — example-payout-delay (CSP)

Status: v1 · Scanner: corner-case-agent (cold)
Scanned: SOLUTION_WORKFLOW.md v1 · PRD_TRACE.md v1 · JOURNEY_MAP.md 2027-01-03 · prototype/capture 2027-01-03

## §0 Verdict

Cases: 3 (MUST 2 · SHOULD 1 · COULD 0)
PRD-silent: 1
New beyond the workflow's §4: 1

## §1 Coverage map

| Class | HF-1 | HF-2 |
|---|---|---|
| K1 | N/A — nothing to refuse when only reading | CC-1 |
| K2 | N/A — no limits on reading | N/A — once per delay is K11 |
| K3 | N/A — read only | N/A — one owner per CSP in this PRD |
| K4 | CC-3 | N/A — no timer |
| K5 | N/A — covered by K6 here | CC-2 |
| K6 | N/A — cached notice | CC-2 |
| K7 | N/A — owner only | N/A — owner only |
| K8 | N/A — one delay at a time | N/A — one delay at a time |
| K9 | N/A — push opens details | N/A — no deep link |
| K10 | N/A — no other surface named | N/A — no other surface named |
| K11 | N/A — nothing to undo | CC-1 |
| K12 | N/A — the date answers the question | N/A — confirmation is shown |

## §2 Cases

| CC-<n> | Class | From | Trigger | PRD says | The user must be able to | Owner | Severity | Source |
|---|---|---|---|---|---|---|---|---|
| CC-1 | K11 | HF-2 step 1 | asks again | R2 MUST NOT (i) "Accept a second callback request" | know it is already asked | journey, copy | MUST | WORKFLOW §4 |
| CC-2 | K6 | HF-2 step 1 | no network | AC-FAIL-1 "the request is kept" | know it will be sent | journey | MUST | WORKFLOW §4 |
| CC-3 | K4 | HF-1 step 3 | the expected date passes | PRD-SILENT | know the payout is still coming | PRD owner | SHOULD | NEW — T-1, PRD-1 |

## §3 Questions for the PRD owner

| PRD-<n> | CC ids | Question |
|---|---|---|
| PRD-2 | CC-3 | What does the CSP see when the expected date passes and nothing came? |
