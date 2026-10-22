# Step 4 · The recharge reaches the CSP platform

Workflow step 4 of 8 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

- **Entry:** the customer backend publishes *recharge paid* for a payment, an autopay debit, the install's first plan,
  a reward plan or a free outage-compensation plan ([step 2](02-customer-recharge.md)).
- **What feeds it:** [step 1](01-first-plan-at-install.md), [step 2](02-customer-recharge.md),
  [step 3](03-autopay.md).
- **Exit, enabled:** Customer access: CAEO_STATE_ENABLED with the new customer entitlement end; the Renewal Validator
  told when the end moved.
- **Exit, blocked by supply:** the connection is paused for a missed ISP renewal, so Customer access moves to
  CAEO_STATE_BLOCKED_BY_SUPPLY and an ISP renewal task opens for the CSP ([step 6](06-isp-renewal-task.md)).
- **Exit, rescued:** the connection was pending deactivation after the day-15 lapse check; the rescue intent hands the
  case to netbox-recovery step 5.
- **Exit, lost:** applied to the wrong connection, or arriving before the access record exists (or lost in transit,
  ISS-RECHARGE-21 (Medium)). The customer backend still has the plan; nothing compares the two sides.
- **Who owns the truth here:** Customer Recharge Validator owns the check, Customer Access Entitlement OS the customer
  entitlement and access state, Connection Lifecycle OS the connection.

## 2. Flow

```mermaid
sequenceDiagram
  participant CB as customer backend
  participant BR as bridge service
  participant CRV as Customer Recharge Validator
  participant CLO as Connection Lifecycle OS
  participant CAEO as Customer Access Entitlement OS
  participant RV as Renewal Validator
  participant INV as inventory system
  CB->>BR: recharge paid
  CB->>INV: recharge paid, marks the Netbox installed
  BR->>CRV: payment confirmed, a new event id each delivery
  CRV->>CLO: the customer's connections, newest first
  CRV->>CRV: takes the first, any state, writes an expiry row
  CRV->>CAEO: recharge confirmed
  alt no record, or CLOSED, or an older end
    Note over CAEO: ignored, the recharge is lost on this side
  else Connection copy reads PENDING_DEACTIVATION
    CAEO->>CLO: rescue intent
    Note over CLO: netbox-recovery step 5
  else Customer access CAEO_STATE_ENABLED
    CAEO->>CAEO: stores the later customer entitlement end
    CAEO->>RV: customer entitlement refreshed
  else CAEO_STATE_BLOCKED or CAEO_STATE_BLOCKED_BY_SUPPLY
    CAEO->>CLO: connection state, asked live
    alt connection ACTIVE
      CAEO->>CAEO: Customer access: CAEO_STATE_BLOCKED → CAEO_STATE_ENABLED
      CAEO->>RV: customer entitlement refreshed
    else connection PAUSED
      CAEO->>CAEO: Customer access: CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY, reactive obligation
    end
  end
  opt refreshed, and a window is open whose warning was already sent
    RV->>CAEO: ISP renewal window approaching, again
  end
  opt refreshed, and a window ended with no expiry sent yet
    RV->>CLO: ISP renewal window expired, now
  end
```

Actions:

1. **The bridge service** takes *recharge paid* from the customer backend's message topic and sends Customer Recharge
   Validator a payment confirmation with the customer, amount, customer entitlement dates and payment reference.
2. **Customer Recharge Validator** checks the fields, asks Connection Lifecycle OS for the customer's connections, takes
   the newest, writes an expiry row and sends *recharge confirmed*.
3. **Customer Access Entitlement OS** applies it to the access record by state (the rows under Customer access in
   [02-lifecycles.md](../02-lifecycles.md#customer-access-record)).
4. **Customer Access Entitlement OS** sends *customer entitlement refreshed* to the Renewal Validator when the end
   moves on an enabled record.
5. **The Renewal Validator** re-sends *ISP renewal window approaching* if the window's warning already went out (so a
   proactive obligation can open now that the customer has days past the window), or sends *ISP renewal window
   expired* at once if the window ended unnoticed (the "blind window").

Business branches:

- **Recharge during a pending deactivation** → the rescue intent; Connection: PENDING_DEACTIVATION → ACTIVE or PAUSED,
  and Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED (netbox-recovery step 5). A rescue landing
  PAUSED opens ISP renewal work for the CSP.
- **Recharge on a paused connection** → access blocked by supply and a reactive supply obligation: the CSP must renew
  the ISP plan before the customer gets service.
- **Customer with a newer booked or ended connection** → the recharge goes to that one and is ignored.

## 3. Rules, timers and money

- **Which connection:** the newest the customer has, in any state.
- **What is checked:** fields present, start before end. No check of the amount, the payment reference against a
  payment system, or the caller.
- **Customer entitlement end:** taken from the message (plan start plus the full plan); Customer Access Entitlement OS
  overwrites, never stacks, and ignores an older end.
- **Deduplication:** by event id (new on every delivery) and by connection and payment reference (a repeat fails
  with a server error).
- **Live connection check:** for a blocked record, Customer Access Entitlement OS asks Connection Lifecycle OS whether
  the connection is ACTIVE or PAUSED.
- **Money:** none moves here.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Connection choice | the newest; Customer Recharge Validator code | Engineering | Which connection a recharge serves |
| Retry and dead-letter on the bridge | stream defaults, no dead-letter queue | Engineering | Whether a paid recharge can be lost |
| Re-send of window approaching on refresh | Renewal Validator code | Engineering | Proactive ISP renewal tasks for customers who recharge late |

## 5. Upstream, downstream and interfaces

- **Fed by:** steps 1 to 3.
- **Why it exists** (`inferred`): the CSP platform keeps its own customer entitlement to decide when supply work is
  owed and when a lapse can be undone.
- **Feeds:** [step 5](05-expiry-grace-period-lapse.md) (the expiry row), [step 6](06-isp-renewal-task.md) (window
  approaching again, reactive obligations), [step 8](08-isp-renewal-outcome.md) (the blind-window expiry);
  netbox-recovery (rescue).
- **Other workflows:** the inventory system reads *recharge paid*; the Unified Attention Framework (UAF) means to show
  "customer recharge confirmed" in the CSP's bell but never receives it.
- **Precedents:** none on the CSP platform reconciles with the customer backend; netbox-recovery has the same gap
  between its legacy record and custody.

## 6. Design hazards

- ISS-RECHARGE-04 · anyone with a gateway token can create a recharge confirmed for any customer · must not treat
  Customer access or a rescue as proof of payment.
- ISS-RECHARGE-13 · a recharge lands on the customer's newest connection whatever its state, so the live connection's
  access record can contradict the plan · must not key new recharge logic on "the customer's connection" without
  choosing the live one.
- ISS-RECHARGE-09 · the validator and Customer Access Entitlement OS accept any token · must not add routes that trust
  the named permission.

## 7. Unknowns

- How often recharges are dropped or land on the wrong connection (bridge and validator logs).
- Whether customer and account identifiers match between the customer backend and Connection Lifecycle OS for every
  customer (data).
- Whether anything acts on the access state to change service (network owners).
