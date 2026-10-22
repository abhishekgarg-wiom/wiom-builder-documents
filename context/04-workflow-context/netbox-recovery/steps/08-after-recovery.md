# Step 8 · Netbox back to Wiom: CSP stock, hand-back, warehouse return and end states

Workflow step 8 of 8 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

This workflow step follows the Netbox after it leaves Netbox custody: CUSTOMER_RECOVERY_PENDING: into CSP stock,
back to the warehouse, back into service, or to an end as LOST or WRITTEN_OFF.

- **Entry:**
  - Netbox custody: IDLE, after a scan or a Wiom Ops photo approval ([step 3](03-field-recovery.md),
    [step 4](04-photo-review.md));
  - Netbox custody: RETRIEVAL_PENDING, after a CSP return, an accepted self-drop, a carry-fee cap recall, exit
    retrieval at CSP exit: S5, or a committed Netbox swap that took this Netbox out of a home
    (service-task-to-resolution);
  - Netbox custody: LOST or WRITTEN_OFF ([step 6](06-csp-money.md)).
- **Exits:** Netbox custody: RETURNED after a warehouse return from any state; DEPLOYED after an install on a new
  connection; LOST after the hand-back window; WRITTEN_OFF after the write-off window or exit completion.
- **Who owns the truth:** Asset Custody OS owns custody, the returner and the sweeps. The inventory system owns
  physical stock and the CSP's eligible stock limit. Connection Lifecycle OS owns the connection's end.
  Compensation OS owns the payout and carry fee; Payment Settlement OS owns the deposit and exit write-off.

## 2. Flow

Warehouse return:

```mermaid
sequenceDiagram
  actor CSP
  participant APP as CSP app
  participant ACO as Asset Custody OS
  actor COL as Collector
  participant WH as Warehouse
  participant INV as Inventory system
  participant BR as bridge service
  participant CLO as Connection Lifecycle OS
  participant COMP as Compensation OS
  Note over ACO: Netbox custody IDLE, Carry fee opens where eligible
  alt CSP installs it on a new connection
    CSP->>ACO: install completed with this Netbox
    ACO->>ACO: Netbox custody: IDLE, CUSTODIED → DEPLOYED
  else CSP raises a return
    CSP->>APP: CSP app: return this Netbox
    APP->>ACO: return request, through the CSP gateway
    ACO->>ACO: Netbox custody: IDLE, CUSTODIED → RETRIEVAL_PENDING, CSP as starter
    ACO->>ACO: Carry fee: WITHIN_THRESHOLD, EXEMPT, PENDING_CADENCE, CARRY_FEE_ACTIVE → PAUSED
    Note over ACO: return-requested goes out, no service listens
    opt CSP cancels before collection
      CSP->>ACO: CSP app: cancel the return
      ACO->>ACO: Netbox custody: RETRIEVAL_PENDING → IDLE, carry fee resumes
    end
  end
  Note over COL: who collects, and from where, is UNKNOWN. The CSP app calls them a Wiom agent
  COL->>WH: hand over the Netbox
  WH->>INV: Inventory system: log a return by CSP, or by third party
  INV->>INV: mark in warehouse. By CSP raises the eligible limit, by third party logs a loss against the CSP
  INV->>BR: one returned message per batch
  BR->>ACO: confirm return, once per Netbox
  ACO->>ACO: Netbox custody: RETRIEVAL_PENDING → RETURNED (from any state), returner type, anomaly flags
  ACO->>CLO: Netbox returned, for its current or last connection
  CLO->>CLO: Connection: PENDING_DEACTIVATION → DEACTIVATED, or from ACTIVE or PAUSED
  opt Netbox was still CUSTOMER_RECOVERY_PENDING
    ACO->>COMP: recovery confirmed, returned to warehouse
    COMP->>COMP: recovery payout to the holding CSP, inside the payout cut-off
  end
  opt Stock order later picks this Netbox
    ACO->>ACO: re-dispatch in a new custody episode
  end
```

Hand-back that ends without a return:

```mermaid
sequenceDiagram
  actor CSP
  participant EXIT as Exit OS
  participant ACO as Asset Custody OS
  participant PSO as Payment Settlement OS
  participant COMP as Compensation OS
  participant SCH as Outside scheduler
  alt Carry-fee cap reached on CSP stock
    ACO->>ACO: Carry fee: CARRY_FEE_ACTIVE → HARD_CAP_REACHED
    ACO->>ACO: recall, Netbox custody: IDLE, CUSTODIED → RETRIEVAL_PENDING as a system return
    ACO->>ACO: Carry fee: PAUSED → HARD_CAP_REACHED turns paused CSP returns into system returns
  else CSP accepts a customer's drop-off
    CSP->>ACO: CSP app: accept a self-drop
    ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → RETRIEVAL_PENDING as a system return
  else Exit reaches S5
    EXIT->>ACO: CSP exit: S4 → S5
    ACO->>ACO: Netbox custody: IDLE, CUSTODIED → RETRIEVAL_PENDING, and DEPLOYED → RETRIEVAL_PENDING
    EXIT->>PSO: CSP exit: S4 → S5
    PSO->>PSO: release the Security Deposit balance and complete the exit
    PSO->>ACO: exit completed
    ACO->>ACO: Netbox custody: RETRIEVAL_PENDING → WRITTEN_OFF, for every Netbox there
    ACO->>PSO: liability settled
    PSO->>PSO: post a ₹0 deposit forfeiture
  end
  opt Hand-back window passes with no return
    SCH->>ACO: run the hand-back sweep
    ACO->>ACO: Netbox custody: RETRIEVAL_PENDING → LOST, loss reason hand-back timeout
    ACO->>COMP: Netbox lost
    COMP->>COMP: price the loss as Path A (step 6)
    Note over CSP: hears nothing until the deduction posts
  end
  opt Write-off window passes and a caller runs that sweep
    ACO->>ACO: Netbox custody: RETRIEVAL_PENDING → WRITTEN_OFF on its own window
  end
```

Actions:

1. **Asset Custody OS** holds the recovered Netbox in IDLE and opens a carry-fee spell where eligible.
2. **The CSP** installs it on a new connection, keeps it, or takes CSP app: return this Netbox
   ([01-actions.md](../01-actions.md#csp-owner)); **Asset Custody OS** makes Netbox custody: IDLE, CUSTODIED →
   RETRIEVAL_PENDING, marks the CSP as starter and pauses carry fee.
3. **A collector** (UNKNOWN who) takes the Netbox to the warehouse.
4. **The warehouse** logs the batch as returned by CSP or by third party; **the inventory system** marks it in the
   warehouse and sends one message per batch.
5. **The bridge service** asks Asset Custody OS to confirm the return of each Netbox in the message.
6. **Asset Custody OS** makes Netbox custody: RETRIEVAL_PENDING → RETURNED (from any state), records the returner
   type, flags anomalies, and closes the carry fee and the custody episode.
7. **Asset Custody OS** tells Connection Lifecycle OS the Netbox is back; **Connection Lifecycle OS** makes
   Connection: PENDING_DEACTIVATION → DEACTIVATED for the current, else last, connection.
8. **Asset Custody OS** can later re-dispatch a RETURNED Netbox on a stock order, in a new episode.

Business branches:

- **Redeployed** → Netbox custody: IDLE, CUSTODIED → DEPLOYED; the step ends.
- **CSP cancels its own return** → Netbox custody: RETRIEVAL_PENDING → IDLE (or CUSTODIED) and carry fee resumes.
- **Carry-fee cap recall, accepted self-drop, exit retrieval** → a system return the CSP cannot cancel, with the
  exit-retrieval exception on Netbox custody: RETRIEVAL_PENDING → IDLE ([02-lifecycles.md](../02-lifecycles.md#netbox)). An
  accepted self-drop works only once recovery has started, never on a DEPLOYED Netbox.
- **Returned by third party** → the custody episode closes with liability disposition lost, and the inventory
  system logs a loss against the CSP.
- **Return of a Netbox still CUSTOMER_RECOVERY_PENDING** → Compensation OS pays the holding CSP the recovery payout.
- **CSP exit: S5** → hand-back for every Netbox with a legal move, then write-off of all of them on exit
  completion.
- **Hand-back window passes** → Netbox custody: RETRIEVAL_PENDING → LOST, priced as Path A
  ([step 6](06-csp-money.md)).

## 3. Rules, timers and money

- **Accept-all:** the warehouse return's conditions sit on Netbox custody: RETRIEVAL_PENDING → RETURNED in
  [02-lifecycles.md](../02-lifecycles.md#netbox). Only the returner type reaches Asset Custody OS from the
  warehouse, not who returned the Netbox.
- **Returner type:** by CSP counts as the CSP; by third party counts as a third party; an unknown type counts as
  the CSP.
- **Disposition and flags:** a CSP return closes the custody episode as returned; a third-party return closes it
  as lost. Asset Custody OS flags every third-party return and any return of a DEPLOYED Netbox. No readable service
  reads the flags.
- **Money:** a return of a Netbox in CUSTOMER_RECOVERY_PENDING pays the holding CSP's recovery payout, whoever
  returned it, if inside the payout cut-off (30 days, code default). A return from any other state pays nothing
  and reverses no loss charge or write-off.
- **Carry fee:** a spell opens when the Netbox reaches IDLE (Carry Fee Idle Days Threshold 7 days and cap 25 units, code defaults). The spell's states are the Carry fee lifecycle in
  [02-lifecycles.md](../02-lifecycles.md#netbox), which also lists what closes it. A charge date (the 1st and 16th
  of the month, `code default`) only starts charging. From then on, each daily carry-fee run charges one unit for
  each day since the last charge, at most the missed-run catch-up window (3 days, `code default`), and never past the
  cap. The run never charges missed days beyond that window. It goes by custody state, not by where the Netbox is,
  so it charges and then recalls a Netbox that a Wiom Hub swap put in a home (ISS-SERVICE-65 (Critical,
  service-task-to-resolution)).
- **Inventory system:** a by-CSP return raises the CSP's eligible stock limit when the Netbox's earlier status
  allows. A by-third-party return logs a loss against the CSP. Its check for an active plan on returns is removed
  in code.
- **Hand-back timeout:** the sweep reads state and start date alone, so a slow collection counts against the CSP.
- **Write-off:** a second sweep takes the same Netboxes on its own window. Asset Custody OS sets the liability to
  capped carry fee plus Netbox value; Payment Settlement OS posts a ₹0 deposit forfeiture. The CSP gateway routes
  the hand-back sweep for an outside scheduler; no route exists for the write-off sweep.
- **Cancel:** who can cancel which hand-back, including the stale starter left for exit retrieval, sits on
  Netbox custody: RETRIEVAL_PENDING → IDLE and Netbox custody: IDLE, CUSTODIED → RETRIEVAL_PENDING in
  [02-lifecycles.md](../02-lifecycles.md#netbox).
- **Exit:** at CSP exit: S5 Asset Custody OS moves every Netbox with a legal move to RETRIEVAL_PENDING, skipping
  CUSTOMER_RECOVERY_PENDING, LOST and WRITTEN_OFF. For a skipped Netbox in CUSTOMER_RECOVERY_PENDING the pickup task
  stays open with the exiting CSP, and the loss timer runs on.
- **Half-built exit path for Netboxes in recovery:** it exists in code, and none of it runs (ISS-NBREC-37 (High)).
  Asset Custody OS has a per-Netbox exit retrieval that would also cancel the loss timer of a Netbox in
  CUSTOMER_RECOVERY_PENDING. No readable service sends it, and its state rules have no move from
  CUSTOMER_RECOVERY_PENDING to RETRIEVAL_PENDING, so it would refuse such a Netbox. TAS cancels an open pickup task
  with reason exit escalation on a custody move to RETRIEVAL_PENDING that carries the retrieval reason exit during
  recovery. Asset Custody OS's custody change event has no field for that reason, so TAS never meets it.
- **Exit completion:** on the same move, Payment Settlement OS completes the exit, and Asset Custody OS writes off
  every Netbox then in RETRIEVAL_PENDING. Exit OS's own Netbox gate never passes (the Exit Netbox gate lifecycle), so
  only the forced closure takes an exit to S6. Exit OS arms that closure only when an environment sets its
  offboarding absolute cap, whose `code default` is empty: with no cap, the exit stays at S5. Exit OS reads a bare
  number for the cap as milliseconds. An exit that does reach S6 records Exit financial status: WRITTEN_OFF
  ([02-lifecycles.md](../02-lifecycles.md#csp-exit), ISS-NBREC-271 (High)).
- **Connection end:** Connection Lifecycle OS's deactivation timer is removed in code, and no readable service
  sends the completion that would close a pending deactivation. For a recovered connection, a warehouse return is
  the one readable path that deactivates it; for the custody scan, see Netbox custody: LOST, WRITTEN_OFF → IDLE
  ([02-lifecycles.md](../02-lifecycles.md#netbox)) and the "too late" exit in [step 5](05-pickup-called-off.md).
- **Re-dispatch:** Asset Custody OS re-dispatches only a RETURNED Netbox.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Hand-back window | Set at deployment, no code default | Engineering | When Netbox custody: RETRIEVAL_PENDING → LOST fires, Path A |
| Write-off window | Set at deployment, no code default | Engineering | When Netbox custody: RETRIEVAL_PENDING → WRITTEN_OFF fires |
| Shown hand-back date | 7 days, CSP gateway code default | Engineering | The deadline the CSP believes |
| Carry Fee Idle Days Threshold | 7 days, code default | Engineering | When stock starts to cost the CSP |
| Carry-fee cap | 25 units, code default | Engineering | Cap, then recall |
| Charge dates | The 1st and 16th of the month, `code default` | Engineering | When charging starts after the Carry Fee Idle Days Threshold |
| Missed-run catch-up window | 3 days, `code default` | Engineering | How many missed days one run may still charge |
| Free allowance and its age limit | Computed monthly per CSP; the age limit is set at deployment, no `code default` | Engineering | How many stock Netboxes a CSP holds free, and for how long |
| Custodied carry-fee switch | Off, `code default` | Engineering | Whether the run charges and recalls never-installed CUSTODIED stock |
| Free-stock threshold | Set at deployment per Netbox type, no code default | Engineering | Ordering room taken by held stock |
| Returner type | Chosen per batch at the warehouse | Warehouse staff | Payout, disposition, loss log |
| Unknown returner = CSP | Rule in code | Engineering | Payout, disposition |
| No charge reversal on return | Rule in code | Engineering | Earlier charges stand |
| Exit retrieval at CSP exit: S5 only | Rule in code | Engineering | When exit hand-back starts |

## 5. Upstream, downstream and interfaces

- **Feeds it:** steps 3 and 4 (stock), step 6 (LOST), step 1 (exit pickups), the carry-fee cap recall, and a
  committed Netbox swap (service-task-to-resolution), whose old Netbox enters hand-back here.
- **Why it exists** (`inferred`): one warehouse return closes custody, ends the connection and lowers the CSP's
  Outstanding Netbox Count ([02-lifecycles.md](../02-lifecycles.md#measures-and-clocks)).
- **Depends on it:** step 6 (payout, Path A), ordering, re-dispatch and CSP exit: S6. A warehouse return reaches
  the refund in [step 7](07-customer-refund.md) only when a pickup task is still open: TAS then completes it and
  emits its customer-addressed recovery event, which releases the refund only if it is routed to the customer
  backend's picked route (UNKNOWN).
- **Interfaces** (no folder yet): out to `netbox-warehouse-return`, which owns hand-back and collection; shared
  with `netbox-stock-order` (free stock, re-dispatch), `carry-fee-accrual` (spell, recall) and `shifting-flow`
  (the open connection); in from `csp-exit-journey` and `platform-initiated-exit` (offboarding retrieval,
  write-off).
- **Precedents:**
  - **The CSP gateway** already turns a CSP's "damaged" report on a held Netbox into a plain return request.
  - **Asset Custody OS's confirm-return** already accepts a returner type and a returner identifier; the warehouse
    message carries none.

## 6. Design hazards

- ISS-SERVICE-66 · the warehouse return ends the connection, and each open service task it makes unresolvable
  counts in Quality OS as a long-open breach against the CSP (service-task-to-resolution) · must not end a
  connection's service tasks this way, or read those breaches as the CSP's.
- ISS-NBREC-13 · A third-party return of a Netbox in CUSTOMER_RECOVERY_PENDING pays the holding CSP · must not
  treat this payout as proof of a CSP recovery; gate on return type.
- ISS-NBREC-79 · A failed hand-off between the inventory system, the bridge service and Asset Custody OS is logged
  and dropped, so a Netbox in the warehouse can time out and charge the CSP · must not treat custody state as
  warehouse truth, or charge on timeout without checking warehouse returns.
- ISS-NBREC-245 · Return messages carry their type as reference, so Asset Custody OS drops a re-dispatched
  Netbox's second return of the same type · must not extend warehouse returns as a trigger without a unique
  identifier per message.
- ISS-NBREC-191 · A past holder can start or cancel a return on another CSP's Netbox · must not reuse the CSP
  gateway's state read as an ownership check.
- ISS-NBREC-188 · CSP exit: S5 sends every held Netbox, DEPLOYED included, to hand-back and then write-off · must not
  rely on custody state for an exited CSP's Netboxes, or extend the fan-out.
- ISS-NBREC-52 · An exiting CSP gets its wallet and Security Deposit with an open Netbox charge uncollected · must
  not treat a clean exit as settled debt.
- ISS-NBREC-55 · An internal-team recovery would open carry fee on a CSP that never held the Netbox · must not
  build "Wiom collects it" on that route until charging reads the flag.
- ISS-SERVICE-65 · A Wiom Hub swap that installs a Netbox from the CSP's stock leaves custody holding it IDLE or
  CUSTODIED, so carry fee charges the CSP for a Netbox at a home and the cap recall sends it to a hand-back the CSP
  cannot meet without taking it off the home, which the hand-back sweep can turn into a Path A loss
  (service-task-to-resolution) · must not read a carry-fee charge, cap recall or hand-back loss as proof the CSP
  holds the Netbox.

## 7. Unknowns

- Who collects a Netbox, who schedules the visit, and which returner type the warehouse logs for a Wiom agent.
  Warehouse data settles it.
- How many exits sit at CSP exit: S5 with no way on. Exit OS data settles it.
