# The problem-solving loop

```mermaid
flowchart LR
 O[Observe] --> P[Prioritise]
 P --> D[Define problem]
 D --> C[Conceptual solution]
 C --> I[Implementation design + code]
 I --> R[Release]
 R --> M[Measure + learn]
 M --> O
```

| Stage | Question | Guide |
|---|---|---|
| 1 | What is happening? | [Observe](01-observe/README.md) |
| 2 | What matters most now? | [Prioritise](02-prioritise/README.md) |
| 3 | What problem must we solve? | [Define](03-define-problem/README.md) |
| 4 | What should change in the system? | [Concept](04-conceptual-solution/README.md) |
| 5 | How will the complete behaviour work? | [Implement](05-implement/README.md) |
| 6 | How will it reach people safely? | [Release](06-release/README.md) |
| 7 | Did it help the objective? | [Learn](07-measure-learn/README.md) |

Carry [shared Wiom context](../foundation/README.md), add [relevant system knowledge](../systems/README.md), use a stage guide only when it helps. Keep one mission record. A check is not automatically a meeting, new agent or human approval.

**The arrows show relationships, not required execution order.** The agent can combine questions, reuse existing answers and choose another route. Stage folders organise knowledge; they do not create work queues, document requirements or handoffs.

People choose priorities and accept problems in V1. Enter at the appropriate stage with existing evidence; do not repeat completed work. Return to earlier decisions when new evidence contradicts them. Conceptual design chooses the mechanism using persona and system constraints; implementation design expresses it in UI, copy, contracts and code.
