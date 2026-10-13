# Step 6 · The ISP renewal window approaches and the CSP gets an ISP renewal task

Workflow step 6 of 8 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

- **Entry:** an ISP renewal window is open for a connection (from [step 1](01-first-plan-at-install.md) or
  [step 8](08-isp-renewal-outcome.md)) and its end is 48 hours away; or the connection was paused for a missed ISP
  renewal and its customer still has days (the reactive path, [step 8](08-isp-renewal-outcome.md)).
- **What feeds it:** the Renewal Validator's window sweeps; Customer Access Entitlement OS's record of the customer
  entitlement end and the connection copy.
- **Exit, task raised:** Supply obligation: (new) → OPEN and ISP renewal task: (new) → ACTION_REQUIRED; the CSP gets a
  push, a home feed batch card and a "pending recharge" group in Connections.
- **Exit, no task:** no sweep ran; the customer entitlement ends before the window does; the connection is pending
  deactivation; or the access record never got a customer entitlement. An exiting or suspended CSP still gets tasks.
- **Who owns the truth here:** the Renewal Validator owns the window; Customer Access Entitlement OS owns the
  obligation; TAS owns the task.

## 2. Flow

```mermaid
sequenceDiagram
  participant SW as sweep caller
  participant RV as Renewal Validator
  participant CAEO as Customer Access Entitlement OS
  participant TAS as TAS
  participant NOT as CSP notification service
  participant AF as Unified Attention Framework (UAF)
  participant GW as CSP gateway
  participant CSPA as CSP app
  SW->>RV: window sweeps
  RV->>RV: windows ending within 48 hours, warning not yet sent
  RV->>CAEO: ISP renewal window approaching
  alt customer entitlement ends after the window, connection not deactivating, none open
    CAEO->>CAEO: Supply obligation: (new) → OPEN, proactive
    CAEO->>TAS: supply renewal needed
    Note over AF: registered under another name, receives nothing
    alt a task already open for the obligation
      Note over TAS: no new task
    else
      TAS->>TAS: ISP renewal task: (new) → ACTION_REQUIRED
      TAS->>NOT: ISP renewal task created
      NOT->>CSPA: push to the Owner, Manager Plus and Manager
    end
  else otherwise
    Note over CAEO: no obligation, no task
  end
  CSPA->>GW: home feed
  GW->>TAS: open ISP renewal tasks for the CSP
  GW-->>CSPA: one batch card, never archived, two-working-hour countdown
```

Actions:

1. **An outside caller** (UNKNOWN; the scheduler is removed in code) runs the Renewal Validator's window sweeps, on the
   Renewal Validator or through the CSP gateway, which exposes both sweeps with no token.
2. **The Renewal Validator** marks each window ending within 48 hours and sends *ISP renewal window approaching*.
3. **Customer Access Entitlement OS** opens a proactive supply obligation when its conditions hold
   (Supply obligation: (new) → OPEN in [02-lifecycles.md](../02-lifecycles.md#supply-obligation)) and sends *supply
   renewal needed*.
4. **TAS** makes ISP renewal task: (new) → ACTION_REQUIRED for the CSP named on the event, with the claim window
   and countdown, and announces it.
5. **The CSP notification service** pushes the new task to the CSP's Owner, Manager Plus and Manager.
6. **The CSP gateway** shows the CSP's open tasks as one batch card on the home feed and as the "pending recharge"
   group in Connections ([01-actions.md](../01-actions.md#csp-owner)).

Business branches:

- **Reactive path** → a missed ISP renewal pauses the connection ([step 8](08-isp-renewal-outcome.md)); Customer access
  moves to blocked by supply and a reactive obligation and task open the same way.
- **Customer recharges after the warning went out** → the Renewal Validator re-sends the warning when Customer Access
  Entitlement OS reports the refreshed end ([step 4](04-recharge-validated.md)), so a late recharge can still raise a
  proactive task.
- **Customer's days end first** → no proactive task; after the window expires and the connection pauses, no reactive
  task either. The customer's next recharge on the paused connection raises one ([step 4](04-recharge-validated.md)).
- **CSP exiting or suspended** → TAS still makes the task: its suppression check reads a cache that nothing fills (the
  exit and enforcement subscriptions it needs are never registered).
- **Customer migration from Wiom Hub** → connections, access records, obligations and tasks inserted directly, in any
  state, with no ISP renewal window: no sweep can raise a proactive task for a migrated connection until its first
  claim writes one.
- **Connection ends with a task open** → the task stays open; nothing closes it.

## 3. Rules, timers and money

- **Warning lead:** 48 hours before the window end, code default; only when a sweep runs.
- **Proactive conditions:** the connection copy is not pending deactivation or deactivated; the customer entitlement
  end is after the window end; no open obligation for the connection.
- **One task per obligation:** a repeat *supply renewal needed* for the same obligation is dropped.
- **Which CSP:** the one on the event (Customer Access Entitlement OS's live lookup); TAS's allocation cache is always
  empty.
- **Claim window on the task:** fixed at creation ([Measures and clocks](../02-lifecycles.md#measures-and-clocks)). The CSP app sends it back
  as the new window when the CSP claims ([step 7](07-csp-isp-renewal.md)).
- **Countdown:** two working hours from creation, advisory. Urgent and overdue timers are never scheduled.
- **Shown payout:** ₹300 per ISP renewal (TAS's code default), on the education screen and when the CSP marks done.
- **Batch banner:** the Unified Attention Framework's (UAF) home feed banner speaks for ISP renewal batches of 5 or
  more, code default.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Warning lead | 48 hours, code default | Engineering, by config | How early the CSP is asked |
| Sweep cadence | none in code; an outside caller | Engineering | Whether any proactive task is raised |
| Proactive conditions | Customer Access Entitlement OS code | Engineering | ISP renewals asked only for customers with days left |
| Claim window offsets | 1 and 29 days, code default | Engineering, by config | The next window's length |
| Shown payout | ₹300, code default | Engineering, by config | What the CSP expects |
| Push roles | Owner, Manager Plus, Manager; notification config | Engineering | Who hears of new work |

## 5. Upstream, downstream and interfaces

- **Fed by:** [step 1](01-first-plan-at-install.md) and [step 8](08-isp-renewal-outcome.md) (window ends),
  [step 4](04-recharge-validated.md) (customer entitlement ends, re-sent warnings).
- **Why it exists** (`inferred`): to ask the CSP to renew the ISP plan only where the customer is still paying.
- **Feeds:** [step 7](07-csp-isp-renewal.md).
- **Other workflows:** CSP exit and enforcement are meant to stop new tasks but do not; the UAF's banner; earnings
  (the payout shown).
- **Precedents:** install, restore and pickup tasks in TAS use the same card, batch and badge model; their timers run
  (where the scheduler is on), this family's never do.

## 6. Design hazards

- ISS-RECHARGE-05 · the task list with customer names and phone numbers is open to any token holder · must not add
  customer data to this feed.
- ISS-RECHARGE-09 · the sweep routes and TAS's handlers accept any caller · must not let a new design depend on who
  calls the sweeps.

## 7. Unknowns

- Who calls the Renewal Validator's sweeps in prod, and how often (infrastructure owners; logs).
- How many open tasks belong to ended connections (TAS data).
- Which CSPs are on the automation flow and who sets it (CSP gateway data).
