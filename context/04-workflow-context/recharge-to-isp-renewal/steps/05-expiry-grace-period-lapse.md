# Step 5 · Plan expiry, grace period and lapse

Workflow step 5 of 8 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

- **Entry:** the customer's plan end draws near (Timeline event: ACTIVE for the pre-expiry messages).
- **What feeds it:** the plan end from [step 2](02-customer-recharge.md) or [step 1](01-first-plan-at-install.md); the
  expiry row from [step 4](04-recharge-validated.md).
- **Exit, recharged:** the customer recharges at any point; the timeline restarts from the new end
  ([step 2](02-customer-recharge.md)).
- **Exit, lapsed:** the day-15 lapse check finds the computed status not paid and starts netbox recovery:
  Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION (netbox-recovery step 1).
- **Exit on the CSP platform:** Customer access: CAEO_STATE_ENABLED → CAEO_STATE_BLOCKED and Supply obligation: OPEN →
  DISSOLVED, but only if the expiry poll runs and the access cut-off delay has passed when its event arrives.
- **Who owns the truth here:** the customer backend owns the plan end, the messages and the lapse check. What actually
  stops the customer's internet at expiry is not in the repos read (UNKNOWN).

## 2. Flow

```mermaid
sequenceDiagram
  participant EX as timeline executor
  participant CB as customer backend
  participant MO as message orchestrator
  participant C as Customer
  participant CA as customer app
  participant POLL as expiry poll caller
  participant CRV as Customer Recharge Validator
  participant CAEO as Customer Access Entitlement OS
  participant TAS as TAS
  participant CLO as Connection Lifecycle OS
  EX->>CB: pre-expiry, 2 and 1 days before
  CB->>MO: reminder workflows
  MO->>C: chat message, push
  EX->>CB: expiry-eve, then expiry
  CB->>MO: expiry workflows
  Note over CA: banner still "Live" on the expiry day
  EX->>CB: post-expiry, days 1, 2, 5 and 8
  CB->>MO: post-expiry workflows
  Note over CA: banner "Net inactive" with a recharge button
  opt the expiry poll is called
    POLL->>CRV: expiry poll
    CRV->>CAEO: customer entitlement expired
    alt access cut-off delay passed
      CAEO->>CAEO: Customer access: CAEO_STATE_ENABLED → CAEO_STATE_BLOCKED
      CAEO->>TAS: ISP renewal no longer needed, customer expired
    else access cut-off delay not passed
      Note over CAEO: returns, nothing sends it again
    end
  end
  EX->>CB: day-15 lapse check
  alt computed status not paid
    CB->>CLO: lapse deactivation request, labelled a customer request
    Note over CLO: Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION, netbox-recovery
  else paid, a queued plan counts
    Note over CB: nothing happens
  end
```

Actions:

1. **An outside timeline executor** (UNKNOWN) fires the customer backend's timeline events at their times.
2. **The customer backend** runs a message workflow for each, at the times in
   [Measures and clocks](../02-lifecycles.md#measures-and-clocks) (PayG plans also on days 0, 11, 15, 16 and 19).
3. **The message orchestrator** sends chat messages and pushes ([01-actions.md](../01-actions.md#customer)).
4. **For plans of 28 days or more**, the customer backend runs the due chain and downgrades the stored status:
   Customer status: PAID, OVERDUE, OVERDUE_INTEREST → DUE_ON two days before, DUE_ON → OVERDUE at the end, then
   OVERDUE, PAID → OVERDUE_INTEREST on day 7.
5. **When called**, Customer Recharge Validator's expiry poll sends *customer entitlement expired* for each connection
   whose newest expiry row has passed, and Customer Access Entitlement OS blocks access if the access cut-off delay is
   over.
6. **At the day-15 lapse check**, the customer backend asks Connection Lifecycle OS to deactivate the connection and
   raises a legacy pickup record, plus a deposit refund order when the customer has a deposit or migrated.
   Netbox-recovery takes over.

Business branches:

- **Recharge inside the grace period (before day 15)** → the new plan; every timeline event moves; nothing lapses.
- **Recharge after the grace period (after day 15)** → the rescue of [step 4](04-recharge-validated.md).
- **Autopay customer** → the day-24 event schedules the debit and the day-7 lapse event instead of the due reminder.
- **Customer access blocked while a proactive ISP renewal task is open** → the obligation dissolves and TAS resolves
  the task with reason customer expired: the CSP no longer owes an ISP renewal for a customer who stopped paying.
- **Connection paused for a missed ISP renewal (a reactive task open)** → the expiry changes nothing, because the record
  is blocked by supply, not enabled; the task stays open for the lapsed customer ([step 8](08-isp-renewal-outcome.md)).
- **Expiry poll never called** (no caller in the snapshot) → the access record stays enabled and an open ISP renewal
  task stays for a lapsed customer.

## 3. Rules, timers and money

- **Timeline:** set on every plan slice from the plan end; the full list is in
  [the terminology file](../RECHARGE-TO-ISP-RENEWAL-TERMINOLOGY.md). The executor is outside the repos read.
- **Status the customer sees:** the server status reads live through the expiry day and the grace status from the next
  day on. The grace status is meant to mark the grace period, but the customer backend never uses the grace period's end it
  works out: the status holds until the customer security deposit order changes or the Netbox is detached, and it is
  also the answer when no plan is found and on any error (ISS-RECHARGE-29 (High)). The app has no countdown.
- **Status the lapse check reads:** the customer backend's wallet-policy status, computed per read: paid until two
  days before the latest end of any plan row (queued plans count), then due, overdue, overdue with interest from about
  day 6, disconnected from about day 22.
- **Status stored:** written only by the due chain; never set back to paid.
- **Grace period:** the owner treats it as a configurable parameter that may differ by zone, 15 days as set today
  (ruling TP-N3). The code has no zone input. Two values decide two different things:
  - **When the pickup starts:** each recharge arms the day-15 lapse check at the plan-end date plus 15 days, a number
    written in the code. The day-11 lapse event re-arms it at its own firing time plus 4 days, also written in the
    code. Neither reads the plan or any zone, so no setting moves the pickup start; only a customer backend release
    does.
  - **What the customer backend computes as the grace period end:** plan end plus the plan's grace period days, else
    15 (`code default`). Only the server status (which never uses it, ISS-RECHARGE-29 (High)) and the computed
    customer state read it. A plan set to anything but 15 gives a computed end that differs from the pickup start
    (ISS-NBREC-110 (Medium)). The code also declares a second default of 21 and reads it nowhere (ISS-NBREC-260 (Medium)).
- **Access cut-off delay on the CSP platform:** meant as a day; its `code default` is 86400 with no unit, which the
  code reads as 86,400 milliseconds, so 86 seconds after the customer entitlement end; checked once, when the expiry
  arrives.
- **Internet:** the customer backend writes plan ends and tells the Netbox's session service only when a plan starts;
  no call at expiry was found. No service receives Customer Access Entitlement OS's block signal.
- **Money:** none moves here; netbox-recovery prices the lapse.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Message days | database setting; defaults 2 and 1 before, 1, 2, 5, 8 after | Wiom Product team (UNKNOWN) | Reminder cadence |
| Day-15 lapse check offset | Plan-end date plus 15 days; the day-11 lapse event re-arms it at plus 4 days. The code holds both numbers itself; no plan or zone input (ISS-NBREC-260 (Medium)) | Engineering, by customer backend release | When a pickup starts |
| Grace period days | Per plan, else 15 (`code default`); no zone input | Plan data; Engineering for the fallback | The grace period end the customer backend computes; not when the pickup starts (ISS-NBREC-110 (Medium)) |
| Access cut-off delay | 86400 with no unit, read as 86,400 milliseconds: 86 seconds (`code default`) | Engineering, by config | When the CSP platform blocks a lapsed customer |
| Expiry poll caller | none in the repos read; the CSP gateway exposes the trigger with no token | Engineering | Whether the CSP platform learns of lapses |
| Due chain | plans of 28 days or more only; code | Engineering | Stored status for PayG plans never moves |

## 5. Upstream, downstream and interfaces

- **Fed by:** [step 2](02-customer-recharge.md) and [step 3](03-autopay.md) (plan ends), [step 4](04-recharge-validated.md)
  (expiry rows).
- **Why it exists** (`inferred`): to win the recharge before the Netbox has to come back.
- **Feeds:** [step 2](02-customer-recharge.md) (recharges), netbox-recovery (the lapse), [step 8](08-isp-renewal-outcome.md)
  (an obligation dissolved for a lapsed customer).
- **Other workflows:** netbox-recovery owns everything after the lapse deactivation request; the Wiom CX team
  handles customers who call (not read here).
- **Precedents:** the customer backend's four status computations each answer "is this customer paid"
  differently; any new rule should name which one it uses.

## 6. Design hazards

- ISS-RECHARGE-33 · the timeline executor's route checks no caller, so a lapse check can be fired early · must not add
  money or pickups to timeline events without a caller check.
- ISS-NBREC-81 (netbox-recovery) · Connection Lifecycle OS stores every lapse as the customer's own request, and the
  rescue and staff-cancel gates trust that reason · must not widen rescue or cancel rules on it.
- ISS-RECHARGE-09 · the expiry poll route needs no token · must not rely on its cadence or its caller.

## 7. Unknowns

- Who fires the customer backend's timeline events, and how late (infrastructure owners).
- What stops a lapsed customer's internet, and when (network owners).
- The reminder message texts (message templates).
