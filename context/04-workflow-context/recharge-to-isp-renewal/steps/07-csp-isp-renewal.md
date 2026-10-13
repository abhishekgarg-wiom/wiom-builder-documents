# Step 7 · The CSP renews the ISP plan and claims

Workflow step 7 of 8 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

- **Entry:** ISP renewal task: ACTION_REQUIRED for the CSP ([step 6](06-isp-renewal-task.md)).
- **What feeds it:** the CSP's flow (manual claim flow unless someone set automation outside the code); the CSP's
  ISP portal and its wallet balance there; for automation, the CSP's saved ISP portal logins.
- **Exit, claimed:** the Renewal Validator accepts the claim, records the new ISP renewal window and sends *ISP
  renewal confirmed* ([step 8](08-isp-renewal-outcome.md)).
- **Exit, refused:** the Renewal Validator refuses a connection (not ACTIVE or PAUSED, a window still open after the
  claimed start, a reference already used), which fails the whole batch.
- **Exit, not claimed:** the CSP never marks the connection, or a portal run succeeded and the CSP never collected; the
  window runs out ([step 8](08-isp-renewal-outcome.md)).
- **Who owns the truth here:** the ISP portal owns whether the ISP plan was really renewed (outside Wiom); the Renewal
  Validator owns the accepted window; TAS owns the task and the portal run's outcome on it.

## 2. Flow

**Manual claim flow**

```mermaid
sequenceDiagram
  participant CSP as CSP or Admin
  participant ISP as ISP portal
  participant CSPA as CSP app
  participant GW as CSP gateway
  participant TAS as TAS
  participant RV as Renewal Validator
  CSP->>ISP: renews the ISP plan, outside Wiom
  CSP->>CSPA: CSP app: open the ISP renewal list
  CSPA->>GW: open tasks
  GW->>TAS: ISP renewal task: ACTION_REQUIRED for the CSP
  CSP->>CSPA: CSP app: mark ISP renewals done
  CSPA->>GW: amount for the selected connections
  GW->>TAS: the shown payout for each
  Note over CSPA: dialog with no way out but one button, "₹X commission will be transferred in some time"
  CSP->>CSPA: CSP app: tap the payout dialog's only button, "Recharge Now" or "Check Other Tasks"
  CSPA->>GW: claim, for each connection the CSP, task reference and claim window
  GW->>RV: batch claim
  RV->>RV: for each connection, fields, reference unused, connection ACTIVE or PAUSED, no window after the claimed start
  alt every connection passes
    RV->>RV: new ISP renewal window per connection, the CSP named in the claim
    Note over RV: ISP renewal confirmed, step 8
    RV-->>CSPA: results
    Note over CSPA: nothing shown, the list reloads after two seconds
  else any connection fails
    RV-->>CSPA: error, nothing saved
    Note over CSPA: "Could not release commission"
  end
```

**Automation flow**

```mermaid
sequenceDiagram
  participant CSP as CSP or Admin
  participant CSPA as CSP app
  participant GW as CSP gateway
  participant TAS as TAS
  participant CAEO as Customer Access Entitlement OS
  participant RA as recharge automation
  participant ISP as ISP portal
  participant RV as Renewal Validator
  CSP->>CSPA: CSP app: save an ISP portal login
  CSPA->>GW: check the login
  GW->>RA: validate and save
  CSP->>CSPA: CSP app: run automation on a connection
  CSPA->>GW: run, task and portal
  GW->>TAS: run
  TAS->>TAS: ISP renewal payout claim: UNCLAIMED, FAILED → IN_PROGRESS
  TAS->>CAEO: customer entitlement end
  TAS->>RA: run, with the connection's identifier and the portal
  RA->>RA: Portal run: (new) → PROCESSING, login by portal
  RA->>ISP: find the subscriber, renew the ISP plan
  ISP-->>RA: result
  RA->>TAS: result
  TAS->>TAS: ISP renewal payout claim: IN_PROGRESS → SUCCESS or FAILED
  CSPA->>GW: task status, every 5 seconds for 2 minutes
  alt success
    CSP->>CSPA: CSP app: collect the payout
    CSPA->>GW: claim for this connection
    GW->>RV: claim
    Note over RV: as in the manual flow
  else failure
    Note over CSPA: reason screen, retry or fix balance, login or plan
  end
```

Actions, manual claim flow:

1. **The CSP** renews the ISP plan on its ISP's portal, outside any Wiom interface.
2. **The CSP** opens the ISP renewal list, selects connections and marks them done
   ([01-actions.md](../01-actions.md#csp-owner)). **TAS** returns its shown payout per connection ([step 6](06-isp-renewal-task.md)).
3. **The CSP** taps the only button on the payout dialog that follows, which sends the claim; the dialog cannot be
   closed any other way. **The CSP app** sends, per connection, the CSP from its own session, the task as the reference and
   the task's claim window as the window.
4. **The Renewal Validator** checks each connection and, if all pass, saves a window per connection and sends *ISP
   renewal confirmed*. The CSP app shows nothing on success and reloads the list.

Actions, automation flow:

1. **The CSP** saves the ISP portal login once; recharge automation checks it.
2. **The CSP** runs automation on one connection. **TAS** moves the payout claim to in progress, asks Customer Access
   Entitlement OS for the customer entitlement end and asks recharge automation to run.
3. **Recharge automation** logs in to the portal with the saved login, finds the subscriber by PPPoE ID, fixed internet
   address or hardware address, renews the ISP plan and reports the result to TAS.
4. **The CSP app** polls TAS and shows success or the failure reason. On success **the CSP** collects, which sends the
   same claim as the manual flow for that connection.

Business branches:

- **Low ISP wallet balance or no plan selected** → Portal run: PROCESSING → PARTNER_ACTION_REQUIRED (one portal family
  writes SYSTEM_ACTION_REQUIRED for a low balance; the screen follows the sub-status either way); ISP renewal payout
  claim: IN_PROGRESS → FAILED. The CSP tops up or picks a plan on the portal and ticks, which starts a new run.
- **Subscriber suspended on the portal** → the CSP can retry, allowing an inactive subscriber.
- **Customer not found on the portal** → "Change portal" returns to the list, but the failed row only shows the error
  again.
- **Any other reason** (wrong login, locked or deactivated account, unregistered or wrong portal address, several
  matching records, no expiry found, page changed, browser or network error, timeout) → the technical-issue screen,
  which promises Wiom will finish the ISP renewal and credit the earnings. Nothing does, and the CSP cannot run again
  or claim by hand on the automation flow; the window runs out.
- **Portal matches no known family** → recharge automation tries each family; if all fail, it records the run as a
  success without renewing anything, and the CSP's collect is paid.
- **Portal success, no collect** → the ISP plan is renewed but the window is not; the collect stays offered on the task's row while the task is open, but the row looks done, so the connection can pause at window end.
- **A portal run on a closed task** → TAS checks only the payout claim field, so a run can start on a task already
  resolved or cancelled.
- **ISP plan did not need renewing** (the portal's expiry already reaches the customer entitlement end TAS sends) →
  the run reports success without paying the ISP; the CSP can collect, and Compensation OS pays the ISP renewal
  payout (section 3).
- **Older release route** (TAS's commission release, still open on the CSP gateway; the current app does not call
  it) → confirmations go straight to Connection Lifecycle OS and Compensation OS, with no Renewal Validator check.
- **Claim on a task whose connection ended** → refused, the batch fails.

## 3. Rules, timers and money

- **What the Renewal Validator checks:** fields present and the start before the end; the reference not used before
  for the connection; the connection exists and is ACTIVE or PAUSED; no window for the connection ends after the
  claimed start. It does not check the CSP, the task, the caller or any proof. It takes the claimed start as "now".
- **The new window:** the claim window TAS fixed when it made the task
  ([Measures and clocks](../02-lifecycles.md#measures-and-clocks)); the start plus 29 days when no end is sent. It does not run from the claim: a claim after the claim window's end writes a window
  already over, which the next expired sweep pauses again (step 8). The Renewal Validator records the period as 30
  days.
- **Payout per window covered** (owner ruling, 2026-10-10): the ISP renewal payout pays for each window the CSP's ISP
  plan covers, not for a purchase. A window the CSP's existing ISP plan already covers (a portal run that finds no
  renewal needed, then a collect) is paid like one renewed in it. The run itself pays nothing; the collect sends the
  same claim as a manual mark-done, and nothing downstream reads the run's sub-status.
- **The batch** is one transaction: one failure refuses all.
- **Automation:** one connection at a time; the app polls for 2 minutes; the portal login is found by portal id alone.
- **Money:** the CSP pays its ISP from its own ISP portal wallet; Wiom pays the CSP the ISP renewal payout in
  [step 8](08-isp-renewal-outcome.md). The CSP is told TAS's shown payout ([step 6](06-isp-renewal-task.md)); Compensation OS pays its base rate (prod UNKNOWN).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Flow per CSP | manual claim (database default) or automation; a CSP gateway setting no code in the repos read writes | Whoever edits the CSP gateway's data (UNKNOWN) | Which CSPs get portal automation |
| Supported portals | portal families seeded in recharge automation | Engineering | Which ISPs can be automated |
| Claim checks | Renewal Validator code; the third check empty | Engineering | Whether a claim needs proof or ownership |
| Batch transaction | Renewal Validator code | Engineering | All-or-nothing claims |

## 5. Upstream, downstream and interfaces

- **Fed by:** [step 6](06-isp-renewal-task.md).
- **Why it exists** (`inferred`): Wiom holds no ISP relationship; only the CSP can renew the ISP plan, and the claim is
  how the platform learns it happened.
- **Feeds:** [step 8](08-isp-renewal-outcome.md).
- **Other workflows:** earnings (the payout and the Bonus count); the CSP's wallet.
- **Precedents:** the Installation ISP renewal proof of [step 1](01-first-plan-at-install.md) asks for photo proof of an
  ISP renewal and a review. Portal automation already stores ISP-side evidence for each run: the portal's plan expiry
  before and after, and whether it renewed or found no renewal needed; TAS keeps the latest run's reference, status and
  sub-status on the task, so automation collects can already be joined to that evidence through the task. A bypass run
  that renewed nothing (ISS-RECHARGE-54) stores no such reading. The wallet's "Recharge" filter is the CSP's only record
  of paid ISP renewals (Owner and Manager Plus only, [01-actions.md](../01-actions.md#csp-owner)). An ISP renewal
  history screen exists in the CSP app with fixed sample rows, a to-do in place of its data call, and no way to reach
  it; it must not ship as it is.

## 6. Design hazards

- ISS-RECHARGE-01 · the claim trusts the caller for the connection and the CSP · must not treat a confirmed ISP renewal
  as proof that the holding CSP renewed.
- ISS-RECHARGE-02 · the claim sets its own window and "now" · must not read the window as the ISP plan's validity or
  rely on the guard against repeats.
- ISS-RECHARGE-03 · TAS's older release route pays on every call · must not extend it or the source-field trust.
- ISS-RECHARGE-67 · one payout credit marks every task of the connection DISBURSED · must not read the field as "this task was paid".
- ISS-RECHARGE-54 · a portal run that renewed nothing can be recorded as a success and paid · must not treat a
  successful run as proof of an ISP renewal, or add retries or auto-collect on top of it.
- ISS-RECHARGE-06 · automation runs any task on any CSP's saved portal · must not widen automation before ownership
  checks.
- ISS-RECHARGE-07 · the manual claim pays on the CSP's word · must not pay more on claim counts without proof.
- ISS-RECHARGE-05 · the task list is readable by any token holder · must not expose more through it.
- ISS-RECHARGE-09 · named permissions pass any token · must not count them as access control.

## 7. Unknowns

- How often CSPs claim without renewing, or renew without claiming (ISP portal data against claims).
- What the legacy ISP integration service does on TAS's older release route, and whether anything still calls it.
- The base payout rate in prod (Parameter Store).
- How many CSPs are on the automation flow, and which portals they use.
