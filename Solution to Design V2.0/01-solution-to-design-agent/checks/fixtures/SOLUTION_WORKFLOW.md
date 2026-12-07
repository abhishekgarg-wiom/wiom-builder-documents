# Solution Workflow — example-payout-delay

Status: DRAFT v1.r0
PRD of record: source/PRD_EXAMPLE.md v1.0 SHA-256 0123456789ab · Trace: PRD_TRACE.md v1 · Apps: CSP · Builder: Example Builder
Built on: CODE_TRUTH_REPORT.md 2027-01-02 10:30 · SHIPPED_BASELINE.md 2027-01-02 10:30 · PERSONA_BRIEF.md 2027-01-02 10:40

## §0 Review brief

A partner whose payout is late will see it in the app with the new date, from a push or from the earnings screen, and can ask once for a call back.

### 1. The problem

Today a late payout looks the same as no payout. The partner sees nothing in the app, so they phone support or their area manager to ask. The PRD gives no count of these calls; support says payout questions are their most common call in the first week of the month.

### 2. The objective

Every partner whose payout is late knows it, knows the new date, and can ask for a call without phoning. The measure: the share of late payouts the partner learns about in the app. Today it is zero.

### 3. Who the customer is

The partner owner runs a small shop and its connections. Hindi first, a mid-range Android phone, often on the move. The payout is their income for the month: a late one means a late rent or salary. They fear the money is lost, and they do not trust a delay with no date.

### 4. Jobs to be done

- **Functional:** When my payout is late, I want to see the new date in the app, so I can plan my rent and salaries.
- **Emotional:** When the money does not come, I want to know it is only late and not lost, so I feel calm enough to keep working.
- **Social:** When my staff ask about their salary, I want to show them the date, so I can keep their trust.

### 5. Today's journey

1. The payout day passes and no money comes.
2. The partner opens the earnings screen: it shows the last payout only, nothing about this one.
3. They call support and wait. This is where it breaks: the app says nothing.

![Today: the earnings screen, no word of the delay](csp/baseline/earnings.png)

### 6. The new journey

1. A push says the payout is late and gives the new date.
2. The partner opens it and sees the delay and the date on the earnings screen.
3. If they still want to talk, they ask for a call back once, and the app confirms it.

![Draft: the delay and its date on the earnings screen](storyboard/delay-details.png)

What changes from today: the earnings screen gains the delay and its date; the push and the call-back confirmation are new.

### 7. How it helps

| Job or measure | How the new journey helps |
|---|---|
| See the new date | the date is in the push and on the earnings screen |
| Know the money is not lost | the screen says "late", with a date, not silence |
| Share of delays learnt in the app | every delay sends a push, so it can reach all of them |
| Who else benefits | support takes fewer "where is my money" calls; finance gets one call-back list |

### 8. Decisions for you

**1. Is the call-back confirmation its own screen, or a panel over the delay?**
**A.** A panel over the delay details (suggested). One step; the partner stays where they were.
**B.** Its own screen. More room for what happens next, one more step back.
*Why A:* the partner is busy and on the move; fewer steps.

| | A | B |
|---|---|---|
| Effect on the goal | Not measured | Not measured |
| Customer effort | One step | One more step back |
| Risk | None recorded | None recorded |
| Team effort | A panel on the delay screen | A new screen |

**Decided already**
- The date is always shown with a delay: the PRD says so.
- The payout itself and its timing stay with finance.

### 9. Risks and open items

| Risk or open item | Who owns it |
|---|---|
| Can a delay ever come without a date? Until answered, the app always shows one. | Example PM |
| A partner offline when the delay is raised sees it only when back online. | Backend team |

### 10. Links

- Working prototype (sign off here): [Review 1 prototype](REVIEW1_PROTOTYPE.html)
- Draft screens: [the draft-screens page](STORYBOARD.html)
- Technical details: the folded "Details for the team" below on this page

## §1 Who acts

| Actor | App | What they can do in this solution | PRD ids |
|---|---|---|---|
| CSP owner | CSP | see a delay and its date; ask for a callback once | R1, R2 |

## §2 What the user can be in

```mermaid
stateDiagram-v2
    [*] --> OnTime
    OnTime --> Delayed : T2
    Delayed --> OnTime : T3
```

| State | What the user should understand in it (intent, never copy) | PRD ids |
|---|---|---|
| On time | nothing is late | T1 |
| Delayed | the payout is late, and when it will come | T2, G1 |

## §3 Happy flows

### HF-1 · See a delay from the push

| App | Actor | Starts from | Ends in | PRD ids |
|---|---|---|---|---|
| CSP | CSP owner | push | Delayed, understood | R1a, R1b, T2, AC-R1-1, G1, R1 |

Steps
1. app — a push says a payout is late — S-1
2. CSP owner — opens it — S-2
3. app — shows the delay and its date — S-2

```mermaid
flowchart TD
  P[push] --> D[delay details]
```

### HF-2 · Ask for a callback

| App | Actor | Starts from | Ends in | PRD ids |
|---|---|---|---|---|
| CSP | CSP owner | delay details | callback asked | R2, R2a |

Steps
1. CSP owner — asks for a callback — S-2
2. app — confirms the request — S-3

```mermaid
flowchart TD
  D[delay details] --> C[callback asked]
```

## §4 Corner cases known now

| CC-<n> | Class | From | Trigger | PRD says | Outcome |
|---|---|---|---|---|---|
| CC-1 | K11 | HF-2 step 1 | asks again for the same delay | R2 MUST NOT (i), AC-R2-1 | refused; sees it is already asked |
| CC-2 | K6 | HF-2 step 1 | no network | AC-FAIL-1 | request kept, sent when online |

## §5 Screens and surfaces

| S-<n> | Name | App | New or extends | Flows | Entry points |
|---|---|---|---|---|---|
| S-1 | delay push | CSP | New | HF-1 | — |
| S-2 | delay details | CSP | Extends earnings screen (baseline row 1) | HF-1, HF-2 | push, home card |
| S-3 | callback confirmation | CSP | New | HF-2 | — |

## §6 Design decisions for the builder

### DD-1 · Is the callback confirmation a screen or a sheet?

Why open: "Let the owner ask for a callback once per delay." — R2a (the PRD fixes what, not how)
Options:
- (a) a sheet over the delay details — one step, the owner stays in context
- (b) a new screen — room for what happens next
Recommendation: (a) — fewer steps for a busy owner (PERSONA_BRIEF §7)
PRD ids: R2a
Ruling: pending

## §7 Questions for the PRD owner

| PRD-<n> | Question | Owner | Blocks | Meanwhile |
|---|---|---|---|---|
| PRD-1 | Can a delay have no expected date? | Example PM | HF-1 step 3 | the build shows a date always |

## §8 Trace map

| PRD id | Covered by | Note |
|---|---|---|
| G1 | HF-1 | |
| R1 | HF-1 | |
| R1a | HF-1, S-2 | |
| R1b | HF-1, S-1 | |
| R1 MUST NOT (i) | HF-1 | the date is always shown |
| R2 | HF-2 | |
| R2a | HF-2 | |
| R2 MUST NOT (i) | CC-1 | |
| AC-R1-1 | HF-1 | |
| AC-R2-1 | CC-1 | |
| AC-FAIL-1 | CC-2 | |
| T1 | S-2 | |
| T2 | HF-1 | |
| T3 | OUT — the payout itself is Finance's (B1); the notice clears with the next sync | |
| T-1 | OUT — accepted trade-off, no reminder in this release | |

## §9 Out of scope

| What | Why (PRD id or boundary) | Who owns it |
|---|---|---|
| raising a delay | R3 is the finance tool | Finance |

## §10 Build notes

Mock: one delay to 5 Jan; a callback endpoint that answers OK. Scenarios: CC-1 already asked; CC-2 offline.

## §F Flags

None.

## §G Revision log

v1.r0 — 2027-01-02 11:00 — first version
