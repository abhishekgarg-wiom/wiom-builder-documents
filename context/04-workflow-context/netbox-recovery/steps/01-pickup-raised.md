# Step 1 · Pickup raised

Workflow step 1 of 8 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

- **Entry:** Connection: ACTIVE or Connection: PAUSED, with Netbox custody: DEPLOYED on that connection.
- **Four doors in:** a return request from the customer app (the Manage page or a chat link); the day-15 lapse
  check; the legacy pickup-created message; a CSP exit. The day-25 lapse event also raises a pickup, but only from
  day-25 lapse events queued before the day-15 lapse check replaced it: no code schedules the day-20 lapse
  event that starts its chain.
- **Exit:** Connection: PENDING_DEACTIVATION and Netbox custody: CUSTOMER_RECOVERY_PENDING; Asset Custody OS emits
  *Netbox entered recovery* to TAS. Step 2 follows.
- **Records written, by door:** a return request writes Legacy pickup record: (new) → OPEN and Customer security
  deposit order: (new) → CREATED. The day-15 lapse check and the day-25 lapse event write both when the customer has a deposit or
  is migrated, else only the legacy record. The legacy message writes only the legacy record. A CSP exit writes
  neither.
- **Not doors:** a booking cancel after a CSP accepted, and install retry exhaustion, move a never-installed
  connection to PENDING_DEACTIVATION, with no Netbox to recover. A Wiom Hub customer exit archives the customer and frees the
  Netbox in the Netbox remote service; it starts no recovery. At CSP exit: S5, Asset Custody OS sends an exiting CSP's held
  Netboxes to Netbox custody: RETRIEVAL_PENDING with no pickup task: see [step 8](08-after-recovery.md).
- **Who owns the truth here:** Connection Lifecycle OS (connection state, stored reason, the connection's CSP);
  Asset Custody OS (custody state, recovery start, the non-recovery value); the customer profile service
  (the order, self-drop choice, late-fee clock); the legacy tickets service (the legacy pickup record, which drives what the
  customer sees); the customer backend (the day-15 lapse check).

## 2. Flow

Diagram A: the customer asks, or the legacy message arrives.

```mermaid
sequenceDiagram
  actor Cu as Customer
  participant CA as Customer app
  participant CPS as Customer profile service
  participant CB as Customer backend
  participant LEG as Legacy tickets service
  participant CLO as Connection Lifecycle OS
  participant ACO as Asset Custody OS
  participant TAS as TAS
  Cu->>CA: Customer app: ask for a return
  CA->>CPS: return request with choice and UPI ID
  alt an open order exists
    CPS->>CPS: updates choice and UPI ID on that order, raises nothing
  else no open order
    CPS->>CB: raise a pickup for this customer
    CB->>LEG: Legacy pickup record: (new) → OPEN
    CB->>CLO: deactivation request for the customer
    CPS->>CPS: Customer security deposit order: (new) → CREATED
  end
  CPS-->>CA: saved
  opt legacy pickup-created message
    LEG->>CB: pickup created for this customer
    CB->>LEG: Legacy pickup record: (new) → OPEN
    CB->>CLO: deactivation request, no order
  end
  CLO->>CLO: Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION
  CLO->>ACO: deactivation started, with the CSP of the connection
  alt Netbox linked and DEPLOYED
    ACO->>ACO: Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING
    ACO->>TAS: Netbox entered recovery
  else no linked DEPLOYED Netbox
    ACO->>ACO: starts nothing
  end
```

Diagram B: the lapse checks and a CSP exit.

```mermaid
sequenceDiagram
  actor Cu as Customer
  participant CB as Customer backend
  participant CPS as Customer profile service
  participant LEG as Legacy tickets service
  participant EXO as Exit OS
  participant CLO as Connection Lifecycle OS
  participant ACO as Asset Custody OS
  CB->>CB: at each recharge, arms the day-15 lapse check for plan expiry plus 15 days
  CB->>CB: any monthly recharge left unpaid, the day-24 event's chain reaches the day-7 and day-11 lapse events, which re-arm it
  CB->>CB: the day-15 lapse check fires and reads the customer status
  alt status reads paid
    CB->>CB: does nothing
  else not paid
    opt customer has a deposit or is migrated
      CB->>CPS: order request, home pickup, no UPI ID
      alt an open order exists
        CPS->>CPS: rewrites the order to home pickup, adds the pickup charge back
      else no open order
        CPS->>CB: raise a pickup, then Customer security deposit order: (new) → CREATED
        Note over CB: that raise already sends the legacy record and the deactivation, so the two below repeat
      end
    end
    CB->>LEG: Legacy pickup record: (new) → OPEN
    CB->>CLO: deactivation request for the customer
  end
  opt CSP exit
    EXO->>CLO: CSP-wide deactivation at an integrity exit start (the reallocation timeout too, only when set)
    CLO->>CLO: Connection: REQUESTED, PENDING_INSTALL, ACTIVE, PAUSED → PENDING_DEACTIVATION, exit reason
    Note over Cu: Told nothing. No order, no legacy record.
  end
  CLO->>ACO: deactivation started, per connection
  ACO->>ACO: as in diagram A, then Netbox entered recovery to TAS
```

Actions (return request):

1. The customer takes Customer app: ask for a return ([01-actions.md](../01-actions.md#customer)).
2. The customer profile service updates an open order if one exists, and raises nothing more.
3. With no open order, the customer profile service asks the customer backend to raise the pickup, then makes
   Customer security deposit order: (new) → CREATED.
4. The customer backend makes Legacy pickup record: (new) → OPEN and sends Connection Lifecycle OS a deactivation
   request keyed by customer.
5. Connection Lifecycle OS makes Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION and stores the reason customer
   request with the connection's CSP.
6. Asset Custody OS makes Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING, stamps the non-recovery value, asks for a
   loss timer and emits *Netbox entered recovery*. Step 2 follows.

Business branches:

- **Self-drop or home pickup:** the choice sets the pickup charge on the order. TAS never hears it, so the CSP gets
  a pickup task either way.
- **Second request with an order open:** the customer profile service changes the open order; no second pickup.
- **Day-15 lapse check:** a status of "paid" at fire time stops it. Otherwise the customer backend runs actions 3
  to 6 as home pickup with no UPI ID, and the customer profile service rewrites any open order to home pickup.
  With a deposit and no open order, the customer profile service's raise already sends the legacy record and the
  deactivation; the day-15 lapse check then sends both again, and the legacy window and Connection Lifecycle OS
  refuse the repeat.
- **Day-25 lapse event with a hold date:** the day-25 lapse event re-arms itself to a later hold date instead of
  raising the pickup.
- **No deposit, not migrated:** the day-15 lapse check and the day-25 lapse event raise the pickup with no order.
- **Legacy pickup-created message:** the customer backend raises the pickup with no order.
- **CSP exit:** Exit OS sends one CSP-wide deactivation at an integrity exit start, or at the reallocation timeout
  when an environment sets one (its `code default` is empty, so on the main path Exit OS never arms it). Every pickup goes to the
  exiting CSP, under an exit reason that the rescue in [step 5](05-pickup-called-off.md) refuses. No customer-side
  service hears of it. A voluntary or system-viability exit sends no deactivation on the main path: its customers
  keep service, and their Netboxes go to exit retrieval and write-off at CSP exit: S5 instead
  ([step 8](08-after-recovery.md), ISS-NBREC-188 (Critical)).
- **No linked DEPLOYED Netbox:** Asset Custody OS starts nothing; no task follows.

## 3. Rules, timers and money

- **Transition conditions:** the one-connection rule, the Netbox check and the stored reason sit with
  Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION and Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING in
  [02-lifecycles.md](../02-lifecycles.md#connection). Whether a rescue can reverse the start depends on the stored
  reason ([step 5](05-pickup-called-off.md)).
- **Which CSP:** the connection's CSP, as Connection Lifecycle OS holds it; Asset Custody OS passes that CSP to TAS
  and never compares it with the Netbox's recorded holder. The two can differ: report unable and the timed loss
  then charge the holder, not the task's CSP ([step 3](03-field-recovery.md)). A CSP reassignment does not cause
  the split. Connection Lifecycle OS changes a connection's CSP only while it is ACTIVE or PAUSED, never once a
  pickup has started, and nothing in the code read sends the event that would trigger it. Asset Custody OS never
  moves the holder on a reassignment either. A split comes from connection and custody records that already
  disagreed, most likely from their two separate migration loads (`inferred`). In the normal case the task's CSP
  is the holder, so the deposit at stake is its own.
- **Day-15 lapse check timing:** each recharge arms the day-15 lapse check at the plan-expiry date plus 15 days
  (Coordinated Universal Time). A monthly recharge also arms the day-24 event, which leads to the day-7 lapse event
  (about expiry plus 7 days) for every monthly recharge: straight away when autopay is on the version-two offering,
  otherwise through the due chain while the customer stays unpaid (recharge-to-isp-renewal). The day-7 lapse event
  arms the day-11 lapse event four days later, and the day-11 lapse event re-arms the day-15 lapse check four days
  after that, each only while the status does not read paid. A non-monthly recharge keeps the day-15 lapse check
  armed at recharge. The pickup starts at about expiry plus 15 days either way. The customer backend keeps one day-15 lapse check per customer; a later arm
  replaces the earlier one. The day-15 lapse check ignores a hold date; the day-25 lapse event honours it.
- **The order:** the return request builds its own. The day-15 lapse check and the day-25 lapse event ask for one only when the
  customer has a deposit or is migrated, always as home pickup with no UPI ID. The customer profile service
  refuses a blank name, takes the pickup charge from the deposit config, drops it on self-drop, and starts the
  late-fee clock when it creates the order. Amounts: [step 7](07-customer-refund.md).
- **One open order per customer:** the customer profile service changes an open order instead of creating one.
  On the lapse route it rewrites any open order that is not yet paid.
- **Legacy record:** one OPEN record per NAS ID; the window and replacement rule sit on Legacy pickup record:
  (new) → OPEN in [02-lifecycles.md](../02-lifecycles.md#legacy-pickup-record).
- **Pause:** Connection Lifecycle OS no longer ends a paused connection on a timer (removed in code). It ends only
  on a recharge or a deactivation request.
- **Money:** none moves here. Asset Custody OS stamps the non-recovery value on the Netbox (a deploy setting with no code
  default, set apart from Compensation OS's ₹200 charge); TAS
  shows it in [step 2](02-pickup-assignment.md) and [step 6](06-csp-money.md) decides any charge.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Day-15 lapse check offset | Plan expiry plus 15 days (code default) | Customer backend release | When a lapse becomes a pickup |
| Grace period shown | Per plan, else 15 days (code default); a second default of 21 is declared and read nowhere; no zone input | Plan data; customer backend release | What the customer is told; not when the pickup starts, which the day-15 lapse check fixes |
| Day-7 and day-11 lapse event gaps | 4 days each, for every monthly recharge left unpaid (code default) | Customer backend release | When the day-15 lapse check fires after an unpaid monthly lapse: changing a gap moves the pickup date for all monthly customers |
| Reason stored for customer-keyed starts | Always customer request (code default) | Release of both the customer backend and Connection Lifecycle OS | Whether the rescue in step 5 accepts a lapse pickup |
| Order on a lapse | Only with a deposit or migrated status (code default) | Customer backend release | Which lapse pickups get a refund order |
| Non-recovery value | Set at deployment, no code default; Compensation OS's ₹200 Path B charge is a separate code default | Asset Custody OS deploy setting | Amount shown on the task; the Path B charge (step 6) |
| Loss deadline | Set at deployment, no code default (an unused field holds 30 days) | Asset Custody OS deploy setting | When Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST fires (step 6) |
| Asset Custody scheduler flag | On (code default) | Asset Custody OS deploy setting | Whether the loss timer arms at all |
| Exit reallocation timeout | Empty (`code default`): Exit OS arms no timeout, so only an integrity exit start sends the CSP-wide deactivation | Exit OS deploy setting | Whether a voluntary or system-viability exit starts pickups or leaves its customers in service |
| Pause timer | Removed in code | Connection Lifecycle OS release | A paused connection ends only on a recharge or a request |
| Legacy record window | 50 days (code default) | Legacy tickets service release | When a new request replaces an open legacy record |

## 5. Upstream, downstream and interfaces

- **Fed by:** the customer app (Manage page, chat links); the customer backend's recharge timeline; the legacy
  pickup-created message (sender UNKNOWN); Exit OS.
- **Why it exists:** Wiom owns the Netbox, and the customer security deposit refund waits on its return
  (`inferred`).
- **Depends on it:** step 2 (the task, its CSP, Netbox and recovery start); step 5 (stored reason, legacy record);
  step 6 (non-recovery value, loss timer); step 7 (order, pickup charge, late-fee clock); step 8 (Connection:
  PENDING_DEACTIVATION until a warehouse return).
- **Workflows touched:** recharge and lapse (recharge-to-isp-renewal); CSP exit (`csp-exit-journey`,
  `platform-initiated-exit`); Netbox swap (service-task-to-resolution); the booking cancel (booking-fee-to-address) and
  install failures (address-to-install), through the lookalike deactivations; the Wiom Hub customer exit.
- **Which Netbox the pickup names.** Asset Custody OS sends into recovery the Netbox that custody links to the
  connection. Two swaps change the Netbox at a home. The app swap through Asset Custody OS moves custody when it
  commits (service-task-to-resolution). Wiom Hub's change-device action on a customer's detail goes through the
  inventory system, which has the Netbox remote service change the Netbox; nothing in the code read tells Asset
  Custody OS. After it, the pickup names the removed Netbox, and nobody asks for the one at the home
  (ISS-SERVICE-65 (Critical, service-task-to-resolution)).
- **ISP renewal work left open.** A pickup start moves only Customer Access Entitlement OS's Connection copy
  (Connection copy: ACTIVE, PAUSED → PENDING_DEACTIVATION). An open supply obligation and its ISP renewal task stay
  open: TAS's handler that would cancel the task has no registered subscription. So the CSP can still be asked to
  renew the ISP plan of a connection whose Netbox it is collecting (recharge-to-isp-renewal).
- **Two chains start here:** the CSP-platform chain (connection, custody, task) and the customer-side chain
  (legacy record, order). Only the customer backend writes to both. They meet again only if TAS's
  customer-addressed recovery event is routed to the customer backend's picked route (UNKNOWN;
  [step 7](07-customer-refund.md)).
- **Precedent:** Exit OS already raises system-started pickups under its own reason, which the rescue refuses. A
  lapse start could carry a system reason the same way.

## 6. Design hazards

- ISS-NBREC-30 · the day-15 lapse check and the day-25 lapse event rewrite an open self-drop order to home pickup and re-add the
  pickup charge, untold · must not let a lapse-timed step overwrite the customer's choice or an amount already
  sent, or read the order's amount as the payout.
- ISS-NBREC-81 · Connection Lifecycle OS stores every customer-backend start, the day-15 lapse check included, as a
  customer request · must not rely on the stored reason or initiator, or widen the rescue and cancel gates on it.
- ISS-NBREC-254 · the task goes to the connection's CSP while charges go to the Netbox's recorded holder, and
  nothing compares them · must not assume the task's CSP is the CSP charged or paid.
- ISS-NBREC-250 · the raise route takes the account from the request with no caller check, so any caller can end
  a customer's service and start a pickup · must not add return actions on these routes without a
  customer-bound caller check ([step 7](07-customer-refund.md)).
- ISS-SERVICE-42 (service-task-to-resolution) · a deactivation start fails a swap the network already made, then
  sends the old Netbox into recovery, so custody, the pickup and its charges name the wrong Netbox · must not read
  custody as truth after a failed swap.
- ISS-INSTALL-07 (address-to-install) · a Netbox already deployed can be installed at a second home, and custody
  keeps its current-connection link to the first connection · must not assume a deactivation start on either
  connection names the Netbox at that home ([02-lifecycles.md](../02-lifecycles.md#netbox)).

## 7. Unknowns

- Who sends the legacy pickup-created message, and do records the Wiom CX team makes in Kapture reach it? Settles
  whether a door exists outside the customer's control. (Legacy tickets service code and Kapture records.)
- Does a return request cut service before plan expiry? Changes what a return costs the customer. (Session data.)
- Does Connection Lifecycle OS accept Exit OS's CSP-wide deactivation? Code suggests yes: it ignores the extra
  fields Exit OS sends. (Event history.)
- Do day-25 lapse events still sit queued? Changes whether the hold-date branch matters. (Customer backend
  schedule table.)
- Does any plan set a grace period other than 15 days, and which zones should differ? The grace period is a
  configurable parameter that may differ by zone (owner, 2026-10-14), but the code reads it per plan only and ends
  it with the day-15 lapse check whatever the plan says. (Plan data; the owner.)
