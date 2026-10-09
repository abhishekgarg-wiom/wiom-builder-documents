# Step 8 · The ISP renewal is confirmed, or the window runs out

Workflow step 8 of 8 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

- **Entry, confirmed:** the Renewal Validator sends *ISP renewal confirmed* after a claim ([step 7](07-csp-isp-renewal.md))
  or for the install ([step 1](01-first-plan-at-install.md)).
- **Entry, missed:** an ISP renewal window ends with no later window, and a sweep runs, or a customer recharge reveals
  it (the blind window, [step 4](04-recharge-validated.md)).
- **Exit, ISP renewal succeeded:** Connection: ACTIVE with a later stored window end, or Connection: PAUSED → ACTIVE;
  Supply obligation: OPEN → RESOLVED; ISP renewal task: ACTION_REQUIRED → RESOLVED; the ISP renewal payout credited
  (earnings takes over). The next window's warning starts [step 6](06-isp-renewal-task.md) again.
- **Exit, ISP renewal failed:** Connection: ACTIVE → PAUSED; Customer access moves to CAEO_STATE_BLOCKED_BY_SUPPLY; a
  reactive obligation and task ask the CSP again ([step 7](07-csp-isp-renewal.md)). The connection stays PAUSED until an
  ISP renewal is confirmed, the customer's lapse deactivates it, or a rescue lands.
- **Exit, customer gone:** the customer's entitlement ended, so the obligation dissolves and the task resolves with
  reason customer expired, even when the CSP did renew.
- **Who owns the truth here:** the Renewal Validator owns the window, Connection Lifecycle OS the connection state,
  Customer Access Entitlement OS the obligation, Compensation OS the payout.

## 2. Flow

```mermaid
sequenceDiagram
  participant SW as sweep caller
  participant RV as Renewal Validator
  participant CLO as Connection Lifecycle OS
  participant CAEO as Customer Access Entitlement OS
  participant TAS as TAS
  participant COMP as Compensation OS
  participant NOT as CSP notification service
  alt ISP renewal confirmed
    RV->>CLO: ISP renewal confirmed
    alt connection ACTIVE
      CLO->>CLO: stores the later window end
      CLO->>CAEO: connection activated, source ISP renewal
      CAEO->>CAEO: Supply obligation: OPEN → RESOLVED
    else connection PAUSED
      CLO->>CLO: Connection: PAUSED → ACTIVE
      CLO->>CAEO: connection activated, resume
      alt customer entitlement left
        CAEO->>CAEO: Customer access: CAEO_STATE_BLOCKED_BY_SUPPLY → CAEO_STATE_ENABLED, obligation resolved
      else customer entitlement ended
        CAEO->>CAEO: Customer access: CAEO_STATE_BLOCKED_BY_SUPPLY → CAEO_STATE_BLOCKED, obligation dissolved
      end
    end
    CAEO->>TAS: supply renewal resolved
    TAS->>TAS: ISP renewal task: ACTION_REQUIRED → RESOLVED
    RV->>COMP: ISP renewal confirmed
    COMP->>COMP: ISP renewal payout credit, full rate
    COMP->>TAS: payout credit issued
    TAS->>TAS: ISP renewal payout claim → DISBURSED, every open task of the connection, else every resolved one
    COMP->>NOT: payout push to the Owner and Manager Plus
  else window ran out
    SW->>RV: window sweeps
    RV->>CLO: ISP renewal window expired
    alt ACTIVE and no later window stored
      CLO->>CLO: Connection: ACTIVE → PAUSED
      CLO->>CAEO: connection paused
      CAEO->>CAEO: Customer access → CAEO_STATE_BLOCKED_BY_SUPPLY
      opt customer entitlement left
        CAEO->>TAS: supply renewal needed, reactive
        Note over TAS: a new task, or the open one kept
      end
    else a later window stored, or not ACTIVE
      Note over CLO: discarded
    end
  end
```

Actions:

1. **Connection Lifecycle OS** takes *ISP renewal confirmed*: on an ACTIVE connection it stores the later window end and
   sends *connection activated* with source ISP renewal; on a PAUSED one it makes Connection: PAUSED → ACTIVE and sends
   *connection activated* as a resume.
2. **Customer Access Entitlement OS** resolves the open obligation, or, on a resume, moves Customer access by the
   customer entitlement (rows in [02-lifecycles.md](../02-lifecycles.md#customer-access-record)), then tells TAS.
3. **TAS** resolves the ISP renewal task.
4. **Compensation OS** credits the ISP renewal payout to the CSP named on the confirmation and announces the credit;
   **TAS** marks the payout claim disbursed on the connection's tasks (by connection, not by task: [02-lifecycles.md](../02-lifecycles.md#isp-renewal-payout-claim--tas)); **the CSP notification service** pushes it.
5. **When the window runs out** and a sweep runs, the Renewal Validator sends *ISP renewal window expired*;
   **Connection Lifecycle OS** pauses an ACTIVE connection with no later window; **Customer Access Entitlement OS**
   blocks by supply and opens a reactive obligation when the customer still has days.

Business branches:

- **Proactive success** (claimed before the end) → the connection never pauses; the expiry for the old window is
  discarded as stale.
- **Late success** (claimed after the pause) → resume; the customer was without supply, as far as the platform knows,
  from window end to claim. When the claim comes after the task's claim window ended, the window it writes is already
  over: the next expired sweep pauses the connection again and a new reactive task follows (`inferred` from the code
  paths; needs the sweeps to run).
- **Customer lapsed meanwhile** → on the proactive path the obligation dissolves when the expiry reaches an enabled
  record. On the reactive path (connection paused) the expiry changes nothing, so the task stays open until the CSP
  claims; the resume then dissolves the obligation as customer expired, and the payout still stands because it follows
  the claim.
- **No customer entitlement left at the pause** → no reactive task; the CSP is not asked; the connection waits
  paused for the customer's next recharge, which raises one ([step 4](04-recharge-validated.md)).
- **Lapse while paused** → the day-15 lapse check deactivates a PAUSED connection too; a later recharge rescues it to
  ACTIVE or PAUSED by the window ([step 4](04-recharge-validated.md)).
- **Payout refused** → for a CSP in a settled posture Compensation OS fails the event with an error; the window and the
  resume already stand.
- **Bulk obligation route** → forces records to blocked by supply and raises reactive tasks with no expiry at all.

## 3. Rules, timers and money

- **Stale guard:** an expiry earlier than the connection's stored window end is discarded.
- **Pause:** only from ACTIVE; records the pause reason and count; nothing ends a pause by time (the pause timer is
  removed in code).
- **Resume and resolve:** a confirmation on a PAUSED connection resumes it whatever the customer entitlement; Customer
  access then follows the customer entitlement.
- **ISP renewal payout:** Compensation OS writes a base payout credit per *ISP renewal confirmed*: the event's rate if
  it carries one (pilot installs), else the base rate (prod UNKNOWN; TAS shows its own fixed amount, [step 6](06-isp-renewal-task.md)). It credits the full amount even when the CSP owes a correction
  debt, and clears that debt by as much (ISS-RECHARGE-48); it refuses a settled CSP with an error; it dedupes only by
  the event's id. Each credit also counts towards the CSP's Bonus for
  the cycle (earnings).
- **What the customer gets while paused:** UNKNOWN; nothing read cuts or restores service on Customer access.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Pause on a missed window | Connection Lifecycle OS code | Engineering | Whether a missed ISP renewal changes the connection |
| Reactive obligation | only with customer entitlement left; Customer Access Entitlement OS code | Engineering | Whether the CSP is asked again |
| Base payout rate | prod UNKNOWN | Engineering, by config | The ISP renewal payout |
| Pause timer | removed in code | Engineering | Paused connections never end by time |

## 5. Upstream, downstream and interfaces

- **Fed by:** [step 7](07-csp-isp-renewal.md) (claims), [step 1](01-first-plan-at-install.md) (install confirmation),
  [step 6](06-isp-renewal-task.md) (the window it watches), [step 4](04-recharge-validated.md) (the blind window).
- **Why it exists** (`inferred`): to keep a connection's supply state and the CSP's pay in step with ISP renewals.
- **Feeds:** [step 6](06-isp-renewal-task.md) (the next window); earnings (payout, wallet, Bonus);
  restore and service work (a paused connection reads as a supply problem).
- **Other workflows:** service-task-to-resolution may meet customers whose connection is paused; netbox-recovery
  deactivates paused connections on a lapse.
- **Precedents:** the rescue in netbox-recovery uses the same window to choose ACTIVE or PAUSED.

## 6. Design hazards

- ISS-RECHARGE-57 · Wiom Hub's ISP renewal history panel shows the claim window and the payout claim field as if an
  ISP renewal happened · must not settle a refund or a CSP deduction on it; use the confirmation records and the
  network diagnostics usage instead.
- ISS-RECHARGE-67 · one payout credit marks every task of the connection DISBURSED, including tasks nobody claimed · must not use the field as the record of which ISP renewal was paid.
- ISS-RECHARGE-48 · every payout credit pays in full and clears the CSP's correction debt by as much · must not rely on
  corrections to recover wrong payouts.
- ISS-RECHARGE-01 · the confirmation can name any CSP for any connection, and the payout follows that name · must not
  route more money on the confirmation without an ownership check.
- ISS-RECHARGE-03 · confirmations from TAS's older release route reach Connection Lifecycle OS and Compensation OS
  with fresh ids · must not dedupe new payouts by event id.
- ISS-RECHARGE-08 · the bulk obligation route forces records into blocked by supply · must not reuse it.
- ISS-RECHARGE-09 · Connection Lifecycle OS trusts a caller-supplied source to pause or resume · must not rely on the
  source field.

## 7. Unknowns

- Whether connections really pause in prod, given the sweep caller is UNKNOWN (Connection Lifecycle OS data).
- What a pause does to the customer's internet (network owners).
- The base payout rate in prod, and how much correction debt confirmations have cleared (Compensation OS data).
