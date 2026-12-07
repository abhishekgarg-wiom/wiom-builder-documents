# Ledger format

The only file that holds the run's state (what was decided, what is waiting, what is out). `chat.md` and `evidence.md` hold the record. Short. Update the header lines as you go. In the lists, add rows; never edit old ones (except Outcome in F).

```
# Ledger: <idea name>

**Access check:** <passed / which rows failed> · **Linear:** <live / offline mode> · **Last Linear item read:** <link or file, or none>
**Gate 1 judges:** <names> · **Repos read:** <repo@commit (why), ...>
**Sub-agents out:** <who, round, started; or none>
**Status:** <problem-chat | drafting-gate-1 | checking-gate-1 | waiting-gate-1 | mapping | waiting-os-text | grid | checking-grid | finishing-prd | waiting-gate-2 | done | stopped: not worth doing | stopped: blocked on OS owner | stopped: <what is missing>>
**Waiting on:** <who and what, or nothing>
**Linear issue:** <id or none> · **Questions used:** clarifying n/20, decisions n/7 · **Check round:** <gate, n>

## Decisions (D)
| D | Question | Answer, as given | Who | Date | Source |

## Defaults (A)
| A | What I decided | Why | Shown on |

## Settled findings (F)
| F | Check | Finding (short) | Outcome: fixed (row or section) / cut / default A<n> / rejected (why) / open for <who> | Round |
```
