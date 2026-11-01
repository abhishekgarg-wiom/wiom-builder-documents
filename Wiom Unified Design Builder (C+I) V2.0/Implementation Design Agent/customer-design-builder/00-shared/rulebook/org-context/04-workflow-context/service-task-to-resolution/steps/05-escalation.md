# Step 5 · Escalation and platform takeover

Workflow step 5 of 7 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Service task: ASSIGNED with its first-response or deadline timer armed (step 2), and no resolution yet.
Every timer in this step runs on Support Resolution OS's task scheduler (on by code default); with its setting off,
the code arms none of them and this step does not happen. The TAT breach timer runs on the separate callback
scheduler (off by code default).

| Exit | Who acts | Service task (Support Resolution OS) | Next |
|---|---|---|---|
| Back with the same CSP, no restore task | Support Resolution OS | Service task: ESCALATED → ASSIGNED | waits (nobody works it) |
| Platform takeover (needs a hand-off limit set to 2 or less) | Support Resolution OS | Service task: ESCALATED → ASSIGNED, platform executor | waits (no work surface) |
| Resolved meanwhile | as step 4 | Service task: ASSIGNED, ESCALATED → RESOLVED | step 4 |

**Owners of the truth here.** Support Resolution OS owns the ladder; TAS reacts by cancelling or bumping the
restore task; Quality OS hears only the TAT breach signal.

## 2. Flow

```mermaid
sequenceDiagram
    participant TM as Task scheduler
    participant SR as Support Resolution OS
    participant TAS
    participant APP as CSP app
    participant QO as Quality OS
    TM->>SR: first-response timer (tier 0)
    alt still ASSIGNED
        Note over SR: Service task: ASSIGNED → ESCALATED; Assignment: OPEN → REASSIGNED
        SR->>TAS: first response missed
        TAS->>APP: unread count up
        SR->>TAS: reassigned, no new executor
        Note over TAS: Restore task: ACCEPTED → CANCELLED, no replacement
        TM->>SR: hand-off timer
        alt below the hand-off limit
            Note over SR: Service task: ESCALATED → ASSIGNED, same executor; Assignment: REASSIGNED → REASSIGNED
        else at the hand-off limit
            SR->>TAS: platform takeover
            Note over SR: Service task: ESCALATED → ASSIGNED, platform; Assignment: (new) → OPEN
            SR->>TAS: task created for the platform, refused
        end
    end
    Note over SR,QO: TAT breach timer runs on the callback scheduler (off by code default)
    SR->>QO: breach signal at the deadline, if still open with a CSP executor
    TM->>SR: deadline timer (tier 1)
    alt below the maximum escalation count
        Note over SR: Service task: ASSIGNED → ESCALATED, tier 1
        SR->>TAS: escalated
        TAS->>APP: unread count up
    else at the maximum
        SR->>SR: nothing
    end
```

Actions:
1. At the first-response window, if the service task is still ASSIGNED, Support Resolution OS escalates it (tier
   0), marks the assignment REASSIGNED and tells TAS, naming no new executor. TAS cancels the CSP's restore task and
   creates no replacement.
2. After the hand-off window, Support Resolution OS sets the service task ASSIGNED again: under the same executor
   while below the hand-off limit, or to the platform at the limit (platform takeover).
3. At the deadline, independently, the callback scheduler sends Quality OS the breach signal when the task is still
   open with a CSP executor.
4. At the deadline, the deadline timer escalates (tier 1) and TAS bumps the card. (A restore task left in
   AWAITING_VERIFICATION by a failed system-check call goes back to IN_PROGRESS on any escalation below tier 2:
   [02-lifecycles.md](../02-lifecycles.md#restore-task).)

Business branches:
- **CSP resolves before a timer** → the timer finds the task resolved and does nothing → step 4.
- **Tier 2** → only through a customer denial, which nothing calls; it would close the assignment and create a
  platform one.
- **Reclassify to the platform** → a CSP route with evidence, inside the reclassification window; no caller in the
  code read.
- **System anomaly at intake** → the platform executor from the start; TAS creates nothing.
- **CSP reassignment** → Support Resolution OS would move the executor to the new CSP on a reallocation event, but
  no code sends one, and TAS ignores it.

## 3. Rules, timers and money

- **Tier 0.** Fires at intake plus the first-response window only while the service task is ASSIGNED and no
  first-response stamp exists; the stamp never arrives from TAS, so any task not resolved in the window escalates.
- **Auto-reassignment.** Names no executor; the only effect is cancelling the CSP's restore task.
- **Hand-off.** Below the limit, nothing changes but the status; at the limit, the platform takes over. Each
  tier's hand-off fires once and only tiers 0 and 1 are armed, so with the code-default limit (3) no hand-off ever
  reaches the limit: the ladder ends with the case ASSIGNED to the same CSP, no open assignment and the card
  cancelled. Takeover needs a limit set to 2 or less.
- **Tier 1.** At the deadline, below the maximum escalation count; at the maximum, nothing happens and no end state
  is set.
- **TAT breach signal.** Once per task, at the deadline, for seven class and subtype pairs with a CSP executor. It
  runs on the callback scheduler, not the task scheduler, so it fires or not independently of the ladder.
- **What the CSP sees.** An unread bump only; no push for escalation, breach, reassignment, takeover or
  cancellation. After auto-reassignment the card line reads "Reassigned" ("given to someone else") though nobody
  else holds it, and the drilldown reads "Issue resolved".
- **Money.** None directly. Breached tasks count against the CSP's resolution timeliness in Quality OS; long-open
  runs on Quality OS's own clock ([02-lifecycles.md](../02-lifecycles.md#measures-and-clocks)).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Task scheduler | On (code default) | Deploy setting | Whether the ladder runs |
| Callback scheduler | Off (code default) | Deploy setting | Whether the TAT breach signal fires |
| First-response window | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | When tier 0 fires |
| Hand-off window | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | When the hand-off check runs |
| Hand-off limit | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | Whether takeover is reachable |
| Maximum escalation count | Code default 3 | Deploy setting | When the deadline timer stops |
| Breach pairs | Seven class and subtype pairs (code default) | Deploy setting | Which tasks send the breach signal |
| New executor on reassignment | None named (rule in Support Resolution OS) | Code change | Whether another CSP ever gets the case |
| Platform work surface | None | Product change | Whether a platform task is worked |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 2's timers; step 3's (missing) first response.
- **Why it exists** (`inferred`): to move a stalled case to someone who will act, and to score delays.
- **Depends on it:** Quality OS (breach signal); step 4 (a task in verification reopens to IN_PROGRESS).
- **Systems touched:** Support Resolution OS, its task and callback schedulers, TAS, CSP app, Quality OS.
- **Other workflows:** CSP reassignment (no sender today); CSP quality and earnings. Full list: core §8.
- **Precedents.** TAS's own urgency marks and the Unified Attention Framework's (UAF) overdue banner run beside this ladder
  and do not talk to it.

## 6. Design hazards

- ISS-SERVICE-02 · the timer routes accept any caller with no token set (the code default), and the shared permission check
  passes any token · must not let a design depend on escalation timers being genuine.

## 7. Unknowns

- Who works a platform task: [core §9](../00-core.md).
- Does code outside the snapshot send the reallocation event? Nothing in the code read does. Settles: the routing
  registry's data.
