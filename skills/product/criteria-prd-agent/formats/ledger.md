# Ledger format

The only state file. Short. Lists are append-only: add rows, never edit old ones (except Outcome in F).

```
# Ledger: <idea name>

**Status:** <problem-chat | drafting-gate-1 | checking-gate-1 | waiting-gate-1 | drafting-prd | checking-prd | waiting-gate-2 | done | stopped: not worth doing | stopped: blocked on OS owner>
**Waiting on:** <who and what, or nothing>
**Linear issue:** <id or none> · **Questions used:** clarifying n/20, decisions n/7 · **Check round:** <gate, n>

## Decisions (D)
| D | Question | Answer, as given | Who | Date | Source |

## Defaults (A)
| A | What I decided | Why | Shown on |

## Settled findings (F)
| F | Check | Finding (short) | Outcome: fixed (where) / cut / default A<n> / rejected (why) / open for <who> | Round |
```

Checkers read the F-list and do not raise a settled finding again unless the text changed in a way that breaks it.
