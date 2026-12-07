# PRD Trace — example-payout-delay

Status: v1 · Source: source/PRD_EXAMPLE.md v1.0 SHA-256 0123456789ab · Companions: none · Read: 2027-01-02 10:00 · Reader: prd-reader-agent
IDs: 22 · App-facing: 12 · Open: 2

## §1 Trace

| ID | Kind | Section | What it says | Actor | App | Shows | Status |
|---|---|---|---|---|---|---|---|
| B1 | BOUNDARY | §2 | The payout and its timing are owned by Finance and not changed here. | Finance | Backend | NONE | SETTLED |
| G1 | GUARDRAIL | §2 | A delay is shown with its expected date. | CSP owner | CSP | SEES | SETTLED |
| R1 | STORY | §3 R1 | See that my payout is late. | CSP owner | CSP | SEES | SETTLED |
| R1a | MUST | §3 R1 | Show the delay and its expected date within C-01. | CSP owner | CSP | SEES | SETTLED |
| R1b | MUST | §3 R1 | Send a push when a delay is raised. | CSP owner | CSP | TOLD | SETTLED |
| R1 MUST NOT (i) | MUST-NOT | §3 R1 | Show a delay without a date. | CSP owner | CSP | SEES | SETTLED |
| R2 | STORY | §3 R2 | Ask for a call about a delay. | CSP owner | CSP | DOES | SETTLED |
| R2a | MUST | §3 R2 | Let the owner ask for a callback once per delay. | CSP owner | CSP | DOES | SETTLED |
| R2 MUST NOT (i) | MUST-NOT | §3 R2 | Accept a second callback request for the same delay. | CSP owner | CSP | REFUSED | SETTLED |
| R3 | STORY | §3 R3 | Raise a delay. | Finance user | Hub | NONE | SETTLED |
| R3a | MUST | §3 R3 | Raise a delay from the finance tool with a date. | Finance user | Hub | NONE | SETTLED |
| R3 MUST NOT (i) | MUST-NOT | §3 R3 | Raise a delay with a date in the past. | Finance user | Hub | NONE | SETTLED |
| AC-R1-1 | AC | §3 R1 | Delay to 5 Jan: the owner sees the delay and 5 Jan. | CSP owner | CSP | SEES | SETTLED |
| AC-R2-1 | AC | §3 R2 | A second callback ask is refused and the owner sees it is already asked. | CSP owner | CSP | REFUSED | SETTLED |
| AC-FAIL-1 | AC | §3 | No network: the callback request is kept and sent when online. | CSP owner | CSP | WAITS | SETTLED |
| T1 | TRANSITION | §5 | No delay raised: on time. | CSP | CSP | SEES | SETTLED |
| T2 | TRANSITION | §5 | Finance raises a delay. | CSP | CSP | TOLD | SETTLED |
| T3 | TRANSITION | §5 | The payout is made: back to on time. | CSP | CSP | WAITS | SETTLED |
| C-01 | CONFIG | §6 | Time from a delay to the app showing it: 1 minute. | — | Backend | NONE | SETTLED |
| NA-1 | NOT-ASKED | Not asked | Who calls back, and how fast. | Finance | Backend | NONE | OPEN |
| T-1 | TRADEOFF | trade-offs | No reminder if the date passes again; the notice stays. | CSP owner | CSP | WAITS | SETTLED |
| OQ-1 | OPEN | Open questions | Is the expected date ever unknown? | Finance | Backend | NONE | OPEN |

## §2 Questions for the PRD owner

| PRD-<n> | Where (IDs) | Question | Why the design needs it | Blocks |
|---|---|---|---|---|
| PRD-1 | OQ-1, R1a | Can a delay have no expected date? | The notice must say something when it has none. | R1a |

## §3 Terms the app will show

| Term | PRD meaning | PRD owner of the term | In the glossary? |
|---|---|---|---|
| payout | money Wiom pays the CSP | Finance | yes |

## §4 Companions

None.

## §F Flags

None.

## §G Revision log

v1 — 2027-01-02 10:00 — first trace
