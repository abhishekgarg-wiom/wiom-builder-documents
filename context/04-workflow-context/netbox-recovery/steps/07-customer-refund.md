# Step 7 · Deposit refund

Workflow step 7 of 8 · Status: DRAFT · As of: 2026-10-07

## 1. Boundary

This workflow step pays the customer security deposit back to a UPI ID after the legacy pickup record closes with
resolution picked. The CSP's payout and charges move separately: see [step 6](06-csp-money.md).

- **Entry:** Customer security deposit order: CREATED. An app return request or a day-15 or day-25 lapse check
  opens it ([step 1](01-pickup-raised.md)). A pickup started by a CSP exit opens no order, so that customer has
  nothing to refund through.
- **Exits:** Customer security deposit order: SUCCESSFUL, FAILED, ROUTER_PICKED_BUT_NO_UPI or PROCESSING; or
  CLOSED by a recharge or a cancel ([step 5](05-pickup-called-off.md)).
- **What releases it:** in code, only Legacy pickup record: OPEN → CLOSED with resolution picked. Resolution
  retained releases nothing. No pickup task outcome and no custody state reaches the order.
- **Who owns the truth:** the customer profile service owns the order, its amounts and the UPI ID. The payments
  service owns the payout. The customer backend owns the customer's state and archival. The Polygon service's
  config owns the pickup charge and late-fee tiers. The legacy tickets service and Kapture own "picked".

## 2. Flow

Opening the order and waiting for the Netbox:

```mermaid
sequenceDiagram
  actor C as Customer
  participant APP as Customer app
  participant CPS as Customer profile service
  participant PAY as Payments service
  participant CB as Customer backend
  actor HU as Wiom Hub user
  Note over CPS,C: every customer message goes through the message orchestrator
  alt App return request
    C->>APP: Customer app: ask for a return
    APP->>PAY: check the UPI ID
    APP->>CPS: return request with UPI ID and choice
    CPS->>CB: raise the pickup (step 1)
    CPS->>CPS: Customer security deposit order: (new) → CREATED, deposit less pickup charge, late fee usually 0
  else Lapse at a day-15 or day-25 lapse check
    CB->>CPS: return request, no UPI ID, self-drop off
    CPS->>CPS: Customer security deposit order: (new) → CREATED, with the pickup charge
    CPS-->>C: message quoting the refund
  end
  CPS->>CB: schedule late-fee step-ups, counted from the day the order opened
  opt A step-up event fires, order still CREATED with no UPI ID
    CB->>CPS: raise the late fee
    CPS-->>C: message with the lower refund
  end
  opt A later request for the same open order
    APP->>CPS: Customer app: add or change the UPI ID, or switch self-drop
    CPS->>CPS: remove or add back the pickup charge, keep the late fee
  end
  opt Wiom Hub user acts on an open order
    HU->>CPS: Wiom Hub: waive the late fee
    HU->>CPS: Wiom Hub: send a UPI ID reminder
  end
```

Release and payout:

```mermaid
sequenceDiagram
  actor C as Customer
  participant APP as Customer app
  actor CX as Wiom CX team
  participant LEG as Legacy tickets service
  participant CB as Customer backend
  participant CPS as Customer profile service
  participant PAY as Payments service
  Note over LEG: a CSP or Technician collects, or the customer drops off (steps 2 to 4)
  alt Legacy task service reports the Netbox recovered (live state UNKNOWN)
    LEG->>LEG: Legacy pickup record: OPEN → CLOSED, resolution picked
  else Wiom CX team resolves the case in Kapture
    CX->>LEG: Kapture: resolve as picked, or as retained
  end
  LEG->>CB: pickup record closed, with its resolution
  alt Resolution retained
    Note over CB: nothing is released
  else Resolution picked
    CB->>CB: release side effects, see the Legacy pickup record row
    CB->>CPS: release the refund
    opt No UPI ID on the order
      CPS->>CPS: Customer security deposit order: CREATED → ROUTER_PICKED_BUT_NO_UPI
      CPS-->>C: message asking for a UPI ID
      C->>APP: Customer app: add or change the UPI ID
      APP->>CPS: UPI ID
    end
    CPS->>CPS: Customer security deposit order: CREATED → PROCESSING, or ROUTER_PICKED_BUT_NO_UPI → PROCESSING
    CPS->>PAY: one payout to the UPI ID, keyed on the order
    CPS-->>C: refund started message
    PAY->>CB: payout succeeded or failed
    CB->>CPS: payout result
    alt Paid
      CPS->>CPS: Customer security deposit order: PROCESSING → SUCCESSFUL
      CPS-->>C: refund paid message
    else Failed
      CPS->>CPS: Customer security deposit order: PROCESSING → FAILED
    end
  end
  opt The customer recharges at any point
    CB->>CPS: Customer security deposit order: CREATED → CLOSED (step 5)
  end
```

Actions:

1. **The customer** takes Customer app: ask for a return ([01-actions.md](../01-actions.md#customer)). On a lapse,
   **the customer backend** sends the request itself, with no UPI ID and self-drop off.
2. **The customer profile service** has the customer backend raise the pickup, makes Customer security deposit
   order: (new) → CREATED with its amounts, and asks the customer backend to schedule late-fee step-ups.
3. **A CSP or Technician** collects the Netbox, or the customer drops it off (steps 2 to 4).
4. **The legacy task service** or **the Wiom CX team** in Kapture makes Legacy pickup record: OPEN → CLOSED with
   resolution picked.
5. **The customer backend** runs the release and its account-wide effects (Legacy pickup record: OPEN → CLOSED in
   [02-lifecycles.md](../02-lifecycles.md#legacy-pickup-record)), ignoring any failure of the refund call.
6. **The customer profile service** makes Customer security deposit order: CREATED → PROCESSING, asks the payments
   service for one payout to the UPI ID and sends a refund-started message.
7. **The payments service** sends the result to the customer backend, which passes it on; **the customer profile
   service** makes Customer security deposit order: PROCESSING → SUCCESSFUL, with a message, or PROCESSING →
   FAILED, with none.

Business branches:

- **Self-drop chosen** → the order carries no pickup charge; a CSP pickup is still raised.
- **Lapse order** → no UPI ID; self-drop off; of all orders, the only ones whose late fee can step up.
- **No UPI ID at release** → Customer security deposit order: CREATED → ROUTER_PICKED_BUT_NO_UPI and a message
  asking for one; a UPI ID added in the app reruns action 6.
- **Wiom CX team closes in Kapture** → the same release as the legacy task side, with resolution picked or
  retained.
- **Resolution retained** → no release; nothing on this path closes the order.
- **Customer recharges or cancels** → the order goes CLOSED, unpaid ([step 5](05-pickup-called-off.md)).
- **Wiom Hub user waives** → late fee to ₹0, once per order, while CREATED or ROUTER_PICKED_BUT_NO_UPI.
- **Payout fails** → FAILED; it ends there.
- **Close with resolution picked on an account with another live connection** → the release marks the whole account
  removed and archives it, and finds no open order if a plan on the other connection already closed it
  ([step 5](05-pickup-called-off.md)).

## 3. Rules, timers and money

- **Amount:** refund = deposit − late fee − pickup charge; self-drop removes the pickup charge. The payout sends
  the amount stored on the order, so the pickup charge follows the customer's choice, not who returned the
  Netbox. Nothing charges the customer beyond the deposit, and no clock forfeits it.
- **Deductions need a config:** the customer profile service reads the pickup charge and tiers only when the
  customer backend gives a deposit config identifier with a deposit above ₹0.
- **Late fee:** tiers count days since the order opened. It starts at ₹0 unless a tier starts at day 0. A step-up
  applies only while the order is CREATED, has no UPI ID and has no waiver. App orders carry a UPI ID, so only
  lapse orders step up. Each step-up reprices from the customer's config at that moment.
- **Self-drop switch:** on a later request for an open order, switching self-drop removes or adds back the pickup
  charge and leaves the late fee as it was. A lapse re-raise sends self-drop off, and so do three customer app
  UPI ID entries ([01-actions.md](../01-actions.md#customer)); each re-adds the pickup charge and overwrites the UPI ID,
  untold. The order's self-drop flag is therefore not the customer's choice.
- **Payout:** above ₹0 and at most ₹500 (code constant), sent in one piece. The payments service keys the payout
  on the order: a repeat for the same order pays nothing and replays the stored status; a new order is a new key.
  Its per-customer duplicate checks are removed in code.
- **Release:** only a close with resolution picked that the legacy tickets service reports to the customer backend releases
  the refund. A close-all message for a connection (sender UNKNOWN) writes resolution picked without that report,
  so it releases nothing.
- **Result:** failure sends nothing and nothing retries.
- **Closing:** the close, the late result that overwrites it and the lost "already refunded" check sit on the
  Customer security deposit order rows in [02-lifecycles.md](../02-lifecycles.md#customer-security-deposit-order).
  The money effect: an order already PROCESSING still pays; a CREATED, ROUTER_PICKED_BUT_NO_UPI or FAILED order
  loses the refund; a closed SUCCESSFUL order lets a later return request open a new order with a new payout key.
- **No retry by re-release:** a second release of the same order replays the stored payout and pays nothing; a
  retry needs a new order key.
- **After release:** the customer backend archives the customer 30 minutes later (code default; prod UNKNOWN).
- **Caller checks:** neither the customer profile service nor the customer backend checks who calls. Wiom Hub's
  waiver and UPI ID reminder go straight to the customer profile service; only the screen checks permission, and
  the order records the waiver's reason, not who waived. The customer profile service checks a UPI ID's format
  only; the customer app checks it with the payments service before sending.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Pickup charge, late-fee tiers | Polygon service config by location; prod UNKNOWN | Polygon service config route (caller UNKNOWN); an edit makes a new config, and an open order keeps its stored config identifier | What is deducted |
| Late-fee basis and freeze | Days since the order opened; frozen by a UPI ID, a waiver or leaving CREATED (code) | Code release | Which customers can lose money to delay |
| Payout cap | ₹500, code constant | Code release | Larger refunds refused |
| Per-customer payout checks | Removed in code | Code release | Whether a second order pays again |
| Release trigger | Legacy close with resolution picked, reported to the customer backend (code) | Code release | Whether a CSP-platform recovery refunds |
| Closing on recharge | Any plan activation closes the open order (code) | Code release | Whether recharge forfeits an owed refund, and whether a paid order stays guarded |
| Detached-Netbox rule | Lookup error = attached; no result = detached (code) | Code release | When the app says the refund is complete |
| Archival delay | 30 min (code default; prod UNKNOWN) | Config | When archival runs |
| Late-fee waiver | Once per order, while CREATED or ROUTER_PICKED_BUT_NO_UPI | Wiom Hub user | Late fee to ₹0 |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 1 opens the order. The legacy pickup record's close releases it. Step 5 closes it on a
  recharge or cancel.
- **Why it exists:** to return the deposit held against the Netbox, less charges.
- **Depends on it:** the customer's app status and chat view, refund messages, and Wiom Hub's Net Box return
  requests tab.
- **No link to the CSP side:** nothing ties this step to [step 6](06-csp-money.md), so a CSP can be charged
  while the customer is refunded, or paid while the customer gets nothing (`inferred`). TAS emits a
  customer-addressed recovery event when a pickup task completes; in repo config only Asset Custody OS
  subscribes. The customer backend's picked route, which would release the refund, has no readable caller.
  A warehouse return ([step 8](08-after-recovery.md)) does not reach the order either.
- **Interfaces:** in from address-to-install (the deposit refunded); in from recharge-to-isp-renewal (lapse
  orders; every plan closes the order); shared with the customer chat bot (no
  slug) for return and UPI ID entries; shared with the legacy record and Kapture (no slug) for "picked".
- **Precedents:**
  - **CSP wallet withdrawal** retries a failed payout once on another rail (code default on), then reverses the
    debit with a reason; the refund does neither.
  - **The customer profile service's by-customer route** already returns deposit, late fee, pickup charge and
    refund; the app reads only status and the UPI ID flag from it.
  - **Asset Custody OS's recovery-confirmed event** names the connection, not the customer.
- **Messages:** the customer profile service and the customer backend tell the customer through the message
  orchestrator's workflows, so a new customer message is a change there too.

## 6. Design hazards

- ISS-NBREC-69 · A customer can be refunded twice through a second order · must not rely on the payments service
  to stop a second payout; check the customer's earlier payouts first.
- ISS-NBREC-72 · One chat entry sets self-drop from customer status and zeroes the pickup charge · must not derive
  self-drop from status or read the order's flag as the customer's choice.
- ISS-NBREC-30 · a lapse re-raise turns self-drop off ([step 1](01-pickup-raised.md)) · must not let it overwrite
  the customer's choice.
- ISS-NBREC-143 · No deposit config identifier means no deductions at all · must not assume every order has a
  deduction config.
- ISS-NBREC-252 · Step-up events are stored under a truncated account identifier and likely never land · must not
  price on stepped-up fees until prod logs show them processed.
- ISS-NBREC-250 · Neither refund service checks the caller, so any caller can redirect a refund, raise or cancel
  any customer's pickup, or waive a fee unrecorded · must not trust a request's account or UPI ID, or add refund,
  UPI ID, return or close actions without a customer-bound caller check.
- ISS-NBREC-257 · release side effects act on the whole customer account, not the returned Netbox's connection ·
  must not run account-wide removal or archival on a single Netbox's close.

## 7. Unknowns

- Does anything call the customer backend's picked route? Routing subscriptions and prod logs settle it.
- Who sends the legacy task-side "recovered" message and the close-all message, and how often does the Wiom CX team
  close with resolution picked in Kapture? Legacy tickets service and Kapture data settle it.
- Live deposit, pickup charge and tiers; how many refunds fall at ₹0 or below, or above ₹500? Polygon service
  config and order data settle it.
- Do step-up events land in prod? Customer backend logs settle it.
- Can an archived customer still add a UPI ID to an order in ROUTER_PICKED_BUT_NO_UPI? Prod behaviour settles it.
- Does the customer gateway bind the caller to the account? Network policy settles it.
- How many orders sit in PROCESSING, FAILED or ROUTER_PICKED_BUT_NO_UPI? Order data settles it.
