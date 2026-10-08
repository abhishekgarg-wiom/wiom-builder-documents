# Step 5 · Escalation and platform takeover

Workflow step 5 of 7 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

**Entry.** Service task: ASSIGNED with its first-response or deadline timer armed (step 2), and no resolution yet.
Every timer in this step runs on Support Resolution OS's task scheduler, which is off in prod config; if nothing
overrides that, this step does not happen, and only the TAT breach signal and TAS's urgency marks remain.

| Exit | Who acts | Service task (Support Resolution OS) | Next |
|---|---|---|---|
| Back with the same CSP, no restore task | Support Resolution OS | Service task: ESCALATED → ASSIGNED | waits (nobody works it) |
| Platform takeover | Support Resolution OS | Service task: ESCALATED → ASSIGNED, platform executor | waits (no work surface) |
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
    Note over SR,QO: TAT breach timer runs on the callback scheduler, on in prod config
    SR->>QO: breach signal at the deadline, if still open with a CSP executor
    TM->>SR: deadline timer (tier 1)
    alt below the maximum escalation count
        Note over SR: Service task: ASSIGNED → ESCALATED, tier 1
        SR->>TAS: escalated
        alt restore task awaiting verification
            Note over TAS: Restore task: AWAITING_VERIFICATION → IN_PROGRESS
        else otherwise
            TAS->>APP: unread count up
        end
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
4. At the deadline, the deadline timer escalates (tier 1). TAS bumps the card, or moves a restore task awaiting
   verification back to IN_PROGRESS.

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
- **Hand-off.** Below the limit, nothing changes but the status; at the limit, the platform takes over. With the
  code defaults (limit 3) a single task reaches the limit only after three reassignments, so takeover depends on
  the live limit.
- **Tier 1.** At the deadline, below the maximum escalation count; at the maximum, nothing happens and no end state
  is set.
- **TAT breach signal.** Once per task, at the deadline, for seven class and subtype pairs with a CSP executor. It
  is the one escalation-related signal that runs in prod config.
- **What the CSP sees.** An unread bump only; no push for escalation, breach, reassignment, takeover or
  cancellation, and a cancelled task's drilldown reads "Issue resolved".
- **Money.** None directly. Breached tasks count against the CSP's resolution timeliness and long-open metrics in
  Quality OS.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Task scheduler | Off (prod config); Parameter Store may override | Deploy setting | Whether the ladder runs |
| First-response window | Env; code default 4 hours | Deploy setting | When tier 0 fires |
| Hand-off window | Env; code default 2 hours | Deploy setting | When the hand-off check runs |
| Hand-off limit | Env; code default 3 | Deploy setting | Whether takeover is reachable |
| Maximum escalation count | Env; code default 3 | Deploy setting | When the deadline timer stops |
| Breach pairs | Seven class and subtype pairs (code default; Parameter Store may override) | Deploy setting | Which tasks send the breach signal |
| New executor on reassignment | None named (rule in Support Resolution OS) | Code change | Whether another CSP ever gets the case |
| Platform work surface | None | Product change | Whether a platform task is worked |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 2's timers; step 3's (missing) first response.
- **Why it exists** (`inferred`): to move a stalled case to someone who will act, and to score delays.
- **Depends on it:** Quality OS (breach signal); step 4 (a task in verification reopens to IN_PROGRESS).
- **Systems touched:** Support Resolution OS, its task and callback schedulers, TAS, CSP app, Quality OS.
- **Other workflows:** CSP reassignment (no sender today); CSP quality and earnings. Full list: core §8.
- **Precedents.** TAS's own urgency marks and the CSP attention framework's overdue banner run beside this ladder
  and do not talk to it.

## 6. Design hazards

- ISS-SERVICE-02 · the timer routes accept any caller when no token is configured, and the shared permission check
  passes any token · must not let a design depend on escalation timers being genuine.

## 7. Unknowns

- Is the task scheduler on in prod, and with what windows and limits? Settles: Parameter Store and the scheduler's
  schedule group.
- Who works a platform task (owner ruling: UNKNOWN). Settles: the owner.
- Does anything else send the reallocation event in prod? Settles: the routing registry's data.
