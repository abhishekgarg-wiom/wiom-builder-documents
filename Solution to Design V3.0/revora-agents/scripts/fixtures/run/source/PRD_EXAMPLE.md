# Example PRD: payout delay notice (synthetic fixture, not a real PRD)

| | |
|---|---|
| **Owner** — Example PM | **Version** — v1.0 · 1 Jan 2027 |

## 2. Objective & Guardrails

**Objective.** A CSP whose payout is late knows it, knows the new date, and can ask for a call.

**B1** The payout itself and its timing are owned by Finance and are not changed here.

| ID | Guardrail | One line | Anchors |
|---|---|---|---|
| G1 | **Every delay has a date** | A delay is shown with its expected date. | R1a |

## 3. Stories, Rules & Acceptance Criteria

| ID | Story | MUST | MUST NOT |
|---|---|---|---|
| R1 | As a CSP owner, I want to see that my payout is late. | **(a)** Show the delay and its expected date within C-01. **(b)** Send a push when a delay is raised. | **(i)** Show a delay without a date. |
| R2 | As a CSP owner, I want to ask for a call about a delay. | **(a)** Let the owner ask for a callback once per delay. | **(i)** Accept a second callback request for the same delay. |
| R3 | As a Finance user, I want to raise a delay. | **(a)** Raise a delay from the finance tool with a date. | **(i)** Raise a delay with a date in the past. |

| AC | Given / When / Then | Verifies | Status |
|---|---|---|---|
| AC-R1-1 | **Given** a delay to 5 Jan, **When** the owner opens the app, **Then** they see the delay and 5 Jan. | R1a | Settled |
| AC-R2-1 | **Given** a callback was asked, **When** the owner asks again, **Then** it is refused and they see it is already asked. | R2 MUST NOT (i) | Settled |
| AC-FAIL-1 | **Given** no network, **When** the owner asks for a callback, **Then** the request is kept and sent when online. | R2a | Settled |

## 5. System Behaviour

```mermaid
stateDiagram-v2
    [*] --> OnTime : T1 · no delay raised / R3
    OnTime --> Delayed : T2 · Finance raises a delay / R3a
    Delayed --> OnTime : T3 · the payout is made / B1
```

## 6. Configurability

| ID | Parameter | Value / Default | Kind | Range |
|---|---|---|---|---|
| C-01 | Time from a delay to the app showing it | 1 minute | Fixed | — |

## Not asked

| Location (section · ID) | What is still open |
|---|---|
| R2a · callback | Who calls back, and how fast. |

## MVP trade-offs accepted

| # | Trade-off | What happens | Who closes it |
|---|---|---|---|
| T-1 | No reminder if the date passes again | The notice stays | Finance |

## Open questions (as of v1.0)

| # | Question | Owner | Blocks |
|---|---|---|---|
| 1 | Is the expected date ever unknown? | Finance | R1a |
