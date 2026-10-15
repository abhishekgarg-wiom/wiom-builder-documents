# Step 5 · Escalation and platform takeover

Workflow step 5 of 7 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

**Entry.** Service task: ASSIGNED with its first-response or deadline timer armed (step 2), and no resolution yet,
whether or not a restore task exists (an exiting CSP gets none).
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
    else already ESCALATED by the deadline timer
        SR->>SR: tier 0 skipped
    end
    Note over SR,QO: TAT breach timer runs on the callback scheduler (off by code default)
    SR->>QO: breach signal at the deadline, if still open with a CSP executor
    TM->>SR: deadline timer (tier 1)
    alt below the maximum escalation count
        Note over SR: Service task: ASSIGNED, ESCALATED → ESCALATED, tier 1
        SR->>TAS: escalated
        TAS->>APP: unread count up
    else at the maximum
        SR->>SR: nothing
    end
    TM->>SR: hand-off timer, after each escalation
    alt below the hand-off limit
        SR->>TAS: reassigned, no new executor
        Note over TAS: any live restore task → CANCELLED
        Note over SR: Service task: ESCALATED → ASSIGNED, same executor; Assignment: → REASSIGNED, count up
    else at the hand-off limit (only with a limit of 2 or less)
        SR->>TAS: platform takeover
        Note over SR: Service task: ESCALATED → ASSIGNED, platform; Assignment: (new) → OPEN
        SR->>TAS: task created for the platform, refused
    end
```

Actions:
1. At the first-response window, if the service task is still ASSIGNED, Support Resolution OS escalates it (tier
   0), marks the assignment REASSIGNED and tells TAS, naming no new executor. TAS cancels the CSP's restore task and
   creates no replacement.
2. After the hand-off window, Support Resolution OS sets the service task ASSIGNED again: under the same executor
   while below the hand-off limit, running the same auto-reassignment as tier 0 (so TAS cancels any card still
   live), or to the platform at the limit (platform takeover).
3. At the deadline, independently, the callback scheduler sends Quality OS the breach signal when the task is still
   open with a CSP executor.
4. At the deadline, the deadline timer escalates (tier 1) and TAS bumps the card. (A restore task left in
   AWAITING_VERIFICATION by a failed system-check call goes back to IN_PROGRESS on any escalation below tier 2:
   [02-lifecycles.md](../02-lifecycles.md#restore-task).)

Business branches:
- **CSP resolves before a timer** → the timer finds the task resolved and does nothing → step 4.
- **Customer denial** → only on the verification-response route, which nothing calls. It raises the tier by one
  and arms the check at the new tier after the intervention window. From tier 0 it reaches tier 1 and the CSP keeps
  the card; only a task already at tier 1 reaches tier 2, where TAS cancels the card and the tier-2 check, below the
  maximum escalation count, closes the assignment and gives the case to the platform. Nothing else reaches tier 2
  ([02-lifecycles.md](../02-lifecycles.md#service-task)).
- **Reclassify to the platform** → a CSP route with evidence, inside the reclassification window; no caller in the
  code read. It is no quality correction: a breach already recorded stays on the CSP, and Quality OS skips the
  platform's later resolution (ISS-SERVICE-33 (Medium)).
- **System anomaly at intake** → the platform executor from the start; TAS creates nothing. No sender in the code
  read produces this class ([step 2](02-service-task-created.md)), so on the main path no case reaches the platform
  executor at all (ISS-SERVICE-13 (High)).
- **Exiting CSP at intake** → no card from the start; the ladder runs on a task nobody holds
  ([step 2](02-service-task-created.md), ISS-SERVICE-64 (High)).
- **CSP reassignment** → Support Resolution OS would move the executor to the new CSP on a reallocation event, but
  no code sends one, and TAS ignores it.

## 3. Rules, timers and money

- **Tier 0.** Fires at intake plus the first-response window only while the service task is ASSIGNED and no
  first-response stamp exists; the stamp never arrives from TAS, so any task not resolved in the window escalates.
- **Auto-reassignment.** Names no executor; the only effect is cancelling the CSP's restore task. It runs at tier 0
  and again at every hand-off below the limit. Tier 0 needs the task still ASSIGNED, so when the deadline timer
  fires first, Support Resolution OS skips tier 0 and the card goes at the tier-1 hand-off instead (the deadline plus the hand-off
  window). The two timers can fire at the same moment: for subtypes without a configured window the deadline is 4
  working hours and the first-response window 4 hours (both `code default`).
- **Hand-off.** Below the limit, the status returns to ASSIGNED and the auto-reassignment runs again; at the limit,
  the platform takes over. Each tier's hand-off fires once and the code arms only tiers 0 and 1, so with the
  code-default limit (3) no hand-off ever reaches the limit: the ladder ends with the case ASSIGNED to the same CSP, no open assignment and the card
  cancelled. Takeover needs a limit set to 2 or less.
- **Tier 1.** At the deadline, below the maximum escalation count; at the maximum, nothing happens and no end state
  is set.
- **TAT breach signal.** Once per task, at the deadline, for seven class and subtype pairs with a CSP executor. It
  runs on the callback scheduler, not the task scheduler, so it fires or not independently of the ladder.
- **What the CSP sees.** An unread bump only; no push for escalation, breach, reassignment, takeover or
  cancellation. After auto-reassignment the card line reads "Reassigned" ("given to someone else") though nobody
  else holds it, and the drilldown reads "Issue resolved".
- **Money.** None directly. A task counts in the CSP's resolution timeliness and long-open only once Quality OS
  holds a resolution score row for it, and an open task gets one only from the TAT breach signal. Under the code
  default, then, a task left with nobody costs the CSP nothing in Quality OS while it stays open
  (ISS-SERVICE-62 (High)). It costs a long-open breach once it resolves more than 48 hours after classification, or as soon as a
  connection deactivation ends it unresolvable and those 48 hours have passed, unless its subtype is on Quality OS's
  exclusion list (ISS-SERVICE-66, below;
  [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks)).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Task scheduler | On (code default) | Deploy setting | Whether the ladder runs |
| Callback scheduler | Off (code default) | Deploy setting | Whether the TAT breach signal fires, and so whether an open task counts in quality at all |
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
- ISS-SERVICE-66 · a task the ladder leaves with nobody counts as a long-open breach against the CSP once
  Connection Lifecycle OS deactivates its connection, whatever the cause, unless its subtype is on Quality OS's
  exclusion list · must not treat long-open as a count of stalled work, or end
  stalled tasks unresolvable, without keeping unresolvable ends out of long-open.

## 7. Unknowns

- Who works a platform task: [core §9](../00-core.md).
- Does code outside the snapshot send the reallocation event? Nothing in the code read does. Settles: the routing
  registry's data.
