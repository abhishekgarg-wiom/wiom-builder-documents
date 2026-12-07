# PRD format

Written for the engineering and design agents first, and the owner's Gate 2 check second. The behaviour grid is the body. **Behaviour is stated in the grid and nowhere else**: every other section points to rows by ID. Plain English.

```
# <Idea name>: PRD

**Approved at Gate 1:** <date, link> · **Map:** map.md · **Decisions:** ledger D-list
**OS change this rests on:** <none, or the changed rule text, who approved it, who merges it into the OS and by when>
**For the owner (Gate 2):** <3 lines: does it still solve your problem; defaults and open decisions to confirm>

## Problem and goal
One short paragraph each, from the Gate 1 page. Success measure and check metrics.

## Scope
In scope (first slice). Out of scope.

## Terms and values
| V | Term or value | Meaning, unit | Code record it maps to (repo@commit:path) |
Each term used in the grid, once, with one meaning.

## New behaviours
| N | New behaviour (one line: a new state, rule, money move, message or screen) | Traces to (Gate 1 section, D or A) |

## Behaviour grid
One row per situation: a new behaviour meeting one map item, or a group of items that share every cell. Group rows under a sub-heading per new behaviour, main path first. Keep a cell under 40 words: code evidence stays in the map, reasons stay in the ledger. A builder reads only this file, so name each map item in words beside its ID, and where a row keeps today's behaviour, say what today's behaviour is.
| G | N | Meets | Situation (start state and event) | System does | Customer sees | CSP and others see | End state | Kind | Core | Test |

- **Meets**: map IDs. One row may cover several map items only when every cell is the same for all of them. `main` for the main path of the new behaviour itself.
- **System does**: the outcome, with exact values and limits. Not how to build it. For a failed call or a timer: the retry limit, and at the limit an end state plus who is told. A log line alone is not an outcome.
- **Customer sees**, **CSP and others see**: exact screen state or message key, or `nothing`.
- **End state**: a state named in Terms or in the map.
- **Kind**: `new` (behaviour changes), `today` (today's behaviour stays, stated), `never` (must never happen: say what guards it), `decision` (a person's answer, or a fact only a person has: D-id, or `open: <person or role>`). An open row states the outcome on each answer and which one is built until the person answers; for an OS question that is always the OS as written.
- **Core**: `yes` when the row touches money, service state, a device, the CSP, or what the customer sees.
- **Test**: for every `yes` row, the observable result a tester checks, with exact values. The row is the acceptance test: Situation is the start and action, Test is the result.

## Unchanged
Where a new behaviour meets a map item and today's behaviour stays exactly as it is. Use a grid row instead if a builder could get it wrong.
| N | Map IDs | Today's behaviour that stays (one line, stated) |

## Does not meet
| N | Map IDs | Why this new behaviour cannot meet them (evidence) |

## Flow
One Mermaid diagram of the main path and its states. Each arrow carries a grid row ID. The diagram adds nothing the grid lacks.

## Rollout, data and non-functional needs
Who gets it first, how to switch it off, data changes, events for the measure, scale, timing of messages, security, personal data, monitoring, dependencies with owners. "None: reason" where it does not apply.

## Decide before build
| Item | Who | By when |

## Design brief
The brief may carry copy, look and layout. It states no behaviour: each screen or message points to the grid rows that produce it.
| Screen or message | States to design (by grid row) | Copy, in each language users need | Must not change |

## Evidence
Code locations and saved queries not already in the map.
```
