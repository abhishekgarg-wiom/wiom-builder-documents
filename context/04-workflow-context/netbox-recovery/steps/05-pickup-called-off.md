# Step 5 · Pickup called off: recharge, cancel, bind or supersede

Workflow step 5 of 8 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

- **Entry:** Connection: PENDING_DEACTIVATION, with Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF.
  The pickup task is open, or [step 3](03-field-recovery.md) or [step 4](04-photo-review.md) closed it.
- **What feeds it:** a customer recharge, or a plan staff give without payment; a customer cancel of the return; an install of the same Netbox on a new
  connection; a new recovery start for the same Netbox ([step 1](01-pickup-raised.md)).
- **Exit, rescued:** Connection: PENDING_DEACTIVATION → ACTIVE or PAUSED; Netbox custody: CUSTOMER_RECOVERY_PENDING,
  LOST, WRITTEN_OFF → DEPLOYED on its last connection; Pickup task: PENDING_PICKUP, IN_PROGRESS,
  VERIFICATION_PENDING → CANCELLED (reason rescued), if still open. The customer backend closes the account's order
  and the open legacy pickup record of the recharged connection.
- **Exit, bind:** the open task is CANCELLED with the same reason. Netbox custody stays CUSTOMER_RECOVERY_PENDING
  until the install completes.
- **Exit, supersede:** TAS cancels the old task with the same reason and opens a new one.
- **Exit, not called off:** the call-off fails a gate, and the recovery carries on. After a recharge the customer
  backend has already closed the order and, when the recharge is on this connection, closed the legacy record with
  resolution retained, and never learns the outcome: the customer has paid, the CSP still collects, and a later
  collection never releases the refund. If TAS's customer-addressed recovery event is routed to the customer
  backend's picked route (UNKNOWN), that collection marks the paying customer's account removed and archives it
  (ISS-NBREC-27 (Critical), [step 7](07-customer-refund.md)).
- **Exit, too late:** a recharge after the CSP already holds the Netbox (Netbox custody: IDLE or RETRIEVAL_PENDING)
  still revives the connection, which stays PENDING_DEACTIVATION until a warehouse return. Asset Custody OS
  restores nothing, so the connection goes live with no Netbox, the CSP's payout stands and the refund is gone.
  The same follows a Netbox found by a custody scan after it was LOST: see Netbox custody: LOST, WRITTEN_OFF →
  IDLE in [02-lifecycles.md](../02-lifecycles.md#netbox).
- **Who owns the truth here:** Connection Lifecycle OS owns the connection and its stored reason. Customer Access
  Entitlement OS owns the rescue intent. The Renewal Validator owns the ISP renewal window. Asset Custody OS owns
  custody and binding. TAS owns the task. The customer profile service owns the order. The legacy tickets service owns the
  legacy pickup record.

## 2. Flow

**Recharge or cancel reaches Connection Lifecycle OS**

```mermaid
sequenceDiagram
  participant C as Customer
  participant CA as customer app
  participant CB as customer backend
  participant CPS as customer profile service
  participant LEG as legacy tickets service
  participant BR as bridge service
  participant CRV as Customer Recharge Validator
  participant CAEO as Customer Access Entitlement OS
  participant CLO as Connection Lifecycle OS
  alt Customer recharges
    C->>CA: Customer app: recharge
    CA->>CB: payment captured, through the payment queue
    CB->>CPS: Customer security deposit order: CREATED, PROCESSING, FAILED, SUCCESSFUL, ROUTER_PICKED_BUT_NO_UPI → CLOSED
    CB->>LEG: Legacy pickup record: OPEN → CLOSED, resolution retained, this NAS ID only
    CB->>BR: recharge paid
    BR->>CRV: recharge paid
    CRV->>CRV: picks the customer's newest connection, any state
    CRV->>CAEO: recharge confirmed for that connection
    opt it knows the connection, its copy reads PENDING_DEACTIVATION, recharge not stale
      CAEO->>CLO: rescue intent
    end
  else Customer cancels the return
    C->>CA: Customer app: cancel the return
    CA->>CB: cancel the pickup
    CB->>CB: needs an open legacy record, then checks the plan end
    alt Plan still running
      CB->>CLO: staff cancel of the pending deactivation
      CB->>CPS: Customer security deposit order: CREATED → CLOSED, no refund
      CB->>LEG: Legacy pickup record: OPEN → CLOSED
    else Plan ended or lookup failed
      CB->>C: cancel message only
      Note over CB: still answers cancelled
    end
    CB-->>CA: reply
  end
```

**Rescue, bind and supersede inside the CSP platform**

```mermaid
sequenceDiagram
  participant CLO as Connection Lifecycle OS
  participant RV as Renewal Validator
  participant CAEO as Customer Access Entitlement OS
  participant CCO as Capacity Coverage OS
  participant ACO as Asset Custody OS
  participant TAS as TAS
  participant PSO as Payment Settlement OS
  participant CSPA as CSP app
  alt Rescue from a recharge or a cancel
    CLO->>CLO: checks the rescue gate
    CLO->>RV: ISP renewal window
    RV-->>CLO: window end, or none, so Connection Lifecycle OS uses its own copy
    alt Window in the future
      CLO->>CLO: Connection: PENDING_DEACTIVATION → ACTIVE
    else Window past or unknown
      CLO->>CLO: Connection: PENDING_DEACTIVATION → PAUSED, pause clock reset
      CLO->>CAEO: rescued, landed paused
      CAEO->>CAEO: blocked by supply, supply obligation if entitlement remains
    end
    CLO->>CCO: connection rescued
    CLO->>ACO: connection rescued
    alt Same connection and same CSP as the Netbox record
      ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED
      ACO->>TAS: Netbox rescued
      TAS->>TAS: Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED
      opt Netbox was LOST or WRITTEN_OFF
        ACO->>PSO: loss reversal request
      end
    else CSP differs
      Note over ACO: refuses, nothing restored
    else Netbox custody IDLE or RETRIEVAL_PENDING
      Note over ACO: logs it, nothing restored, the connection is live with no Netbox
    end
  else Bind to a new connection
    CSPA->>TAS: CSP app: install on a new connection
    TAS->>ACO: Netbox bound to the new connection
    alt Install's CSP holds the Netbox
      ACO->>ACO: records the new connection, state unchanged
      opt Netbox custody CUSTOMER_RECOVERY_PENDING
        ACO->>TAS: Netbox rescued
        TAS->>TAS: Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED
      end
      TAS->>ACO: install completed on the customer's code
      ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED
      opt Netbox was LOST
        ACO->>PSO: loss reversal request
      end
    else Another CSP holds it
      Note over ACO: bind refused
    end
  else Supersede
    ACO->>TAS: Netbox entered recovery for a newer connection
    TAS->>TAS: older task to CANCELLED, reason rescued
    TAS->>TAS: Pickup task: (new) → PENDING_PICKUP
  end
```

Actions:

1. **The customer** takes Customer app: recharge ([01-actions.md](../01-actions.md#customer)).
2. **The customer backend** creates the plan and makes Customer security deposit order: CREATED, PROCESSING,
   FAILED, SUCCESSFUL, ROUTER_PICKED_BUT_NO_UPI → CLOSED.
3. **The customer backend** asks the legacy tickets service to close the open legacy pickup record, and any
   cash-collection record, of the recharged connection's NAS ID (Legacy pickup record: OPEN → CLOSED, resolution
   retained). Records on the account's other connections stay open.
4. **The bridge service** passes the recharge to Customer Recharge Validator, which picks the customer's newest
   connection in any state.
5. **Customer Access Entitlement OS** sends a rescue intent when it holds a record for that connection, its copy
   reads PENDING_DEACTIVATION, and the recharge is not older than its stored entitlement.
6. **Connection Lifecycle OS** checks the rescue gate and makes Connection: PENDING_DEACTIVATION → ACTIVE or
   PAUSED by the ISP renewal window.
7. **Asset Custody OS** makes Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED and emits
   *Netbox rescued*. For a LOST or WRITTEN_OFF Netbox it also requests a loss reversal.
8. **TAS** cancels the open pickup task as rescued. **Capacity Coverage OS** adds the connection back to the zone
   count.
9. **Payment Settlement OS** handles the reversal request; see [step 6](06-csp-money.md).

Business branches:

- **A plan given without payment** → a bulk outage-compensation plan, which staff give through the customer
  backend, runs the same plan activation as a paid recharge: it closes the order and the recharged connection's
  legacy record, publishes the same recharge event to the bridge service, and runs actions 4 to 9. The free-trial
  and free-plan claims written beside it have no caller in the code read.
- **Customer cancels, plan running** → the customer backend calls Connection Lifecycle OS's staff cancel route,
  which skips Customer Access Entitlement OS and runs actions 6 to 9. The customer backend then closes the order
  with no refund and closes the legacy record.
- **Customer cancels, plan ended** → the customer backend sends a message, answers "cancelled" and changes nothing
  else; the recovery carries on. Every lapse pickup has an ended plan, since the day-15 lapse check fires after
  expiry, so a cancel never stops one.
- **Connection lands PAUSED** → Customer access moves to CAEO_STATE_BLOCKED_BY_SUPPLY and a supply obligation opens,
  which becomes ISP renewal work for the CSP ([02-lifecycles.md](../02-lifecycles.md#customer-access-record)).
- **CSP on the connection differs from the Netbox's CSP** → Asset Custody OS restores nothing; the Netbox state,
  any charge and any open task stay.
- **Recharge after the CSP holds the Netbox** → the connection revives with no Netbox; the payout stands; the order
  and legacy record are already closed, so no refund follows.
- **Recharge whose rescue fails a gate** → the pickup goes on while the customer side reads retained; a later
  collection releases no refund, and may remove the account through the picked route (see "Exit, not called
  off").
- **Plan on another connection of the same account** → the account's order closes, but the old Netbox's legacy
  record and pickup task stay open. If that record later closes with resolution picked, the release's
  account-wide effects (Legacy pickup record: OPEN → CLOSED in [02-lifecycles.md](../02-lifecycles.md#legacy-pickup-record)) hit
  a customer live on the new connection, and the refund release finds no open order and fails, untold.
- **Bind:** the CSP or a Technician names a Netbox in CUSTOMER_RECOVERY_PENDING, LOST or WRITTEN_OFF on a new install in the
  CSP app → TAS cancels the pickup, and Asset Custody OS makes the Netbox DEPLOYED on the new connection when the
  customer gives the install code.
- **Supersede:** see Pickup task: (new) → PENDING_PICKUP in [02-lifecycles.md](../02-lifecycles.md#pickup-task). A CSP exit's
  deactivation can trigger it.
- **Exit-started pickup** → no call-off applies: Exit OS's reasons fail the rescue gate, and the customer backend
  holds no order or legacy record to close.

## 3. Rules, timers and money

- **Rescue gate and staff cancel:** their conditions sit on Connection: PENDING_DEACTIVATION → ACTIVE in
  [02-lifecycles.md](../02-lifecycles.md#connection); what the rescue intent reads is the Customer access and
  Connection copy lifecycles there. Because the staff cancel makes up the prior state, Customer Access
  Entitlement OS's own checks never run on it. The time limit on rescue is removed in code, so a rescue reverses a
  start however late.
- **Plan check on cancel.** The customer backend treats the plan as running only if its end time is in the future;
  a failed lookup counts as ended.
- **What a recharge closes.** The customer backend closes the order by customer account after every plan
  activation. It closes legacy pickup records only for the recharged connection's NAS ID.
- **Which connection a recharge rescues.** Customer Recharge Validator takes the newest connection the customer
  has, in any state, so an older PENDING_DEACTIVATION connection is not rescued when a newer one exists.
- **Landing state.** Connection Lifecycle OS asks the Renewal Validator for the ISP renewal window and uses its own
  stored copy when it gets none. A PAUSED landing also adds one to the pause count.
- **Restore match.** Asset Custody OS also restores on any later activation of the same connection; there it skips
  a CSP mismatch without an error.
- **What a restore resets.** Asset Custody OS clears the recovery clock and method and resets carry fee. For a LOST
  or WRITTEN_OFF Netbox it also zeroes the loss amount and adds the Netbox back to the Outstanding Netbox Count.
- **No recovery payout.** Compensation OS pays only on a recovery confirmation, which a rescue or bind never sends.
- **Bind checks.** Which custody states each app's install form accepts: [01-actions.md](../01-actions.md#csp-owner).
  Asset Custody OS refuses a bind unless the install's CSP holds the Netbox.
- **Bind money.** An install from LOST requests a reversal; an install from WRITTEN_OFF requests none.
- **Customer-side money.** A cancel on a running plan closes the order with no refund; what a recharge does to the
  order is in [step 7](07-customer-refund.md).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Rescue-eligible reasons | customer request, pause exceeded; code | Engineering | Which starts a recharge or cancel can reverse |
| Rescue time limit | removed in code | Engineering | A rescue reverses a start however late |
| ACTIVE or PAUSED landing | ISP renewal window from the Renewal Validator, own copy as fallback; code | Engineering | A paused landing delays service and opens CSP work |
| Restore match on CSP and connection | code | Engineering | A cross-CSP return restores nothing |
| Staff cancel reason | customer request only; code | Engineering | Which starts a cancel can reverse |
| Recharge close keys | order by customer account, legacy record by the recharged NAS ID; code | Engineering | Which records a recharge on another connection leaves open |
| Plan check on cancel | plan end in the future; a lookup error counts as ended; code | Engineering | Who can call off a pickup by cancelling |
| Install-form custody states | CSP app five states, Technician App two; app code | Engineering, by app release | Who can redeploy a Netbox under recovery |
| Write-off reversal | Asset Custody OS requests it on rescue, not on bind; code | Engineering | No money moves, since Payment Settlement OS holds no due for a write-off |

## 5. Upstream, downstream and interfaces

- **Fed by:** [step 1](01-pickup-raised.md) (the stored reason, the order, the legacy record);
  [step 2](02-pickup-assignment.md) to [step 4](04-photo-review.md) (the task); a report unable or timed loss in
  [step 3](03-field-recovery.md) (a LOST Netbox to restore).
- **Why it exists** (`inferred`): to stop a pickup when the customer stays, and to undo a loss charge that no
  longer applies.
- **Feeds:** [step 6](06-csp-money.md) (loss reversals); [step 7](07-customer-refund.md) (the order closed with no
  refund); [step 8](08-after-recovery.md) (a revived connection, or a Netbox already IDLE).
- **Other workflows:** recharge-to-isp-renewal sends the recharge in; a paused landing hands ISP renewal work to
  the CSP; address-to-install drives the bind; CSP exit starts pickups this step cannot call off; restore and
  shifting read the revived connection.
- **Precedents:** recharge reclaim restores written-off Netboxes on any activation. Install cancels and restore
  recalls send the CSP a push; a called-off pickup sends none. The chat bot already answers a cancel request on an
  ended plan with "recharge to cancel" ([01-actions.md](../01-actions.md#customer)).

## 6. Design hazards

- ISS-NBREC-54 · a CSP mismatch on a rescue restores nothing, so the loss charge and the open task stay with no
  reconciler · must not rely on a recharge or cancel to restore custody, reverse a charge or cancel the task.
- ISS-NBREC-81 · lapse starts pass the rescue and staff cancel gates because they are stored as customer requests
  ([step 1](01-pickup-raised.md)) · must not widen either gate on the stored reason.
- ISS-NBREC-257 · a recharge closes the account's order but only the recharged connection's legacy record, so a
  later close as picked on the other connection removes and archives a live account · must not key the order, the
  legacy record and the release to different things.

## 7. Unknowns

- Whether a second connection booked under the same name and phone lands on the same customer account (booking
  owners; customer records). Settles the reach of the account-wide release.
- How often recharges miss the rescue, or land paused (production data).
- Whether a paid recharge can arrive with no payment reference, which Customer Recharge Validator rejects (payment
  logs).
- Whether any message tells the customer that a recharge closed an order owing a refund (message orchestrator
  workflow templates, not readable).
- Whether a tool outside the repos read calls the staff cancel route for Wiom Ops (internal gateway owners).
- How restore and shifting react to a connection revived after its Netbox reached IDLE (those workflows' owners).
