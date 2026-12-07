# Step 7 · Deposit refund

Workflow step 7 of 8 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

This workflow step pays the customer security deposit back to a UPI ID once the customer backend releases it. The
CSP's payout and charges move separately: see [step 6](06-csp-money.md).

- **Entry:** Customer security deposit order: CREATED. An app return request, the day-15 lapse check or a day-25 lapse event
  opens it ([step 1](01-pickup-raised.md)). A pickup started by a CSP exit opens no order, so that customer has
  nothing to refund through.
- **Exits:** Customer security deposit order: SUCCESSFUL, FAILED, ROUTER_PICKED_BUT_NO_UPI or PROCESSING; or
  CLOSED by a recharge or a cancel ([step 5](05-pickup-called-off.md)).
- **What releases it:** the customer backend has two release doors in code, and both run the same release.
  - Legacy pickup record: OPEN → CLOSED with resolution picked, reported to the customer backend. Resolution retained
    releases nothing.
  - The customer backend's picked route. Its request is TAS's customer-addressed recovery event, field for field,
    and TAS emits that event on every move to Pickup task: COMPLETED (a scan, a Wiom Ops photo approval, a custody
    scan, a warehouse return). Whether the routing registry sends the event there is UNKNOWN: no subscription to the
    route is in the code read (ISS-NBREC-27 (Critical)).

  No custody state reaches the order except through the second door.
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
  else Lapse at the day-15 lapse check or a day-25 lapse event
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
  participant TAS as TAS
  Note over LEG: a CSP or Technician collects, or the customer drops off (steps 2 to 4)
  opt Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED (steps 3, 4, 8)
    TAS-->>CB: customer-addressed recovery event to the picked route, only if the registry routes it (UNKNOWN)
    Note over CB: customer id empty or unknown: failure body with a success status, no retry
    CB->>CB: the same release side effects; the legacy record stays OPEN
    CB->>CPS: release the refund (payout as below)
  end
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
    CPS->>PAY: one payout to the UPI ID, keyed on the order
    alt Request refused (above ₹500, ₹0 or less) or the payments service unreachable
      CPS->>CPS: writes FAILED, throws, and the whole release rolls back
      Note over CPS: the order stays CREATED or ROUTER_PICKED_BUT_NO_UPI, a new UPI ID is dropped, nobody is told
    else Request accepted
      CPS->>CPS: Customer security deposit order: CREATED → PROCESSING, or ROUTER_PICKED_BUT_NO_UPI → PROCESSING
      CPS-->>C: refund started message
      PAY->>CB: payout succeeded, or failed or reversed
      CB->>CPS: payout result
      alt Paid
        CPS->>CPS: Customer security deposit order: PROCESSING → SUCCESSFUL
        CPS-->>C: refund paid message
      else Failed or reversed, even after a success
        CPS->>CPS: Customer security deposit order: PROCESSING → FAILED (or SUCCESSFUL → FAILED)
      end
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
   resolution picked. Separately, **TAS** emits its customer-addressed recovery event when the pickup task
   completes; it reaches the customer backend's picked route only if the routing registry lists it (UNKNOWN).
5. **The customer backend**, on either door, runs the release and its account-wide effects (Legacy pickup record:
   OPEN → CLOSED in [02-lifecycles.md](../02-lifecycles.md#legacy-pickup-record)), ignoring any failure of the
   refund call.
6. **The customer profile service** writes PROCESSING and asks the payments service for one payout to the UPI ID.
   If the payments service accepts, Customer security deposit order: CREATED → PROCESSING holds and a
   refund-started message goes out. If the payments service refuses it or the call fails, the customer profile
   service writes FAILED, throws, and the whole release rolls back.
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
- **Picked route called (if routed)** → the same release, with no legacy record read or closed, so a later recharge
  still closes that record as retained. An empty or unknown customer id, or a customer with no NAS ID, ends in a
  failure answered with a success status, so TAS never retries and nothing tells anyone (ISS-NBREC-267 (High)).
- **Both doors fire for one return** → the second release finds the order PROCESSING or later; the payments
  service replays the stored payout and pays nothing (ISS-NBREC-25 (High)), and the removal and archival run
  again.
- **Resolution retained** → no release; nothing on this path closes the order.
- **Customer recharges or cancels** → the order goes CLOSED, unpaid ([step 5](05-pickup-called-off.md)).
- **Wiom Hub user waives** → late fee to ₹0, once per order, while CREATED or ROUTER_PICKED_BUT_NO_UPI.
- **Payout request refused or failed** → the release rolls back: the order stays CREATED, or
  ROUTER_PICKED_BUT_NO_UPI with a UPI ID just added dropped, and nothing records the failure. Every refund above
  ₹500 or of ₹0 or less takes this path, as does a payments service outage (ISS-NBREC-23 (High), ISS-NBREC-24 (High)).
  The customer backend ignores the error, so the account is still removed and archived.
- **Payout result failed or reversed** → FAILED; it ends there. A failure result can also turn a SUCCESSFUL order
  FAILED (ISS-NBREC-65 (High)).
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
- **Release:** two doors release the refund: a close with resolution picked that the legacy tickets service
  reports to the customer backend, and a call to the customer backend's picked route. A close-all message for a
  connection (sender UNKNOWN) writes resolution picked without that report, so it releases nothing.
- **Picked route:** it takes the customer id and the Netbox from the call alone. TAS fills the customer id from the
  pickup task's last connection, best-effort: empty when Connection Lifecycle OS's lookup fails. The route acts on
  the customer's whole account and current NAS ID, not the returned Netbox's connection. It checks no caller, no
  proof and no custody state, so if routed it would act on any TAS completion, before Asset Custody OS accepts or
  refuses the recovery (ISS-NBREC-38 (High)).
- **Result:** a failed result sends nothing and nothing retries. FAILED comes only from a payout result; a refused
  or failed request leaves no FAILED order to find, so a retry or alert keyed on FAILED misses those refunds.
- **Closing:** the close, the late result that overwrites it and the lost "already refunded" check sit on the
  Customer security deposit order rows in [02-lifecycles.md](../02-lifecycles.md#customer-security-deposit-order).
  The money effect: an order already PROCESSING still pays; a CREATED, ROUTER_PICKED_BUT_NO_UPI or FAILED order
  loses the refund; a closed SUCCESSFUL order lets a later return request open a new order with a new payout key.
- **No retry by re-release:** a second release of the same order replays the stored payout and pays nothing; a
  retry needs a new order key.
- **After release:** the customer backend archives the customer 30 minutes later (code default).
- **Caller checks:** neither the customer profile service nor the customer backend checks who calls. Wiom Hub's
  waiver and UPI ID reminder go straight to the customer profile service; only the screen checks permission, and
  the order records the waiver's reason, not who waived. The customer profile service checks a UPI ID's format
  only; the customer app checks it with the payments service before sending.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Pickup charge, late-fee tiers | Polygon service config by location | Polygon service config route (caller UNKNOWN); an edit makes a new config, and an open order keeps its stored config identifier | What is deducted |
| Late-fee basis and freeze | Days since the order opened; frozen by a UPI ID, a waiver or leaving CREATED (code) | Code release | Which customers can lose money to delay |
| Payout cap | ₹500, code constant | Code release | Larger refunds refused |
| Per-customer payout checks | Removed in code | Code release | Whether a second order pays again |
| Release trigger | Legacy close with resolution picked, reported to the customer backend; or the picked route (code) | Code release | Which closes release a refund |
| Routing of TAS's customer-addressed recovery event | The routing registry's list of routes for the event (registry data; no subscription to the picked route in code) | Whoever writes registry subscriptions (UNKNOWN) | Whether a CSP-platform recovery refunds, removes and archives the customer |
| Closing on recharge | Any plan activation closes the open order (code) | Code release | Whether recharge forfeits an owed refund, and whether a paid order stays guarded |
| Detached-Netbox rule | Lookup error = attached; no result = detached (code) | Code release | When the app says the refund is complete |
| Archival delay | 30 min (code default) | Config | When archival runs |
| Late-fee waiver | Once per order, while CREATED or ROUTER_PICKED_BUT_NO_UPI | Wiom Hub user | Late fee to ₹0 |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 1 opens the order. The legacy pickup record's close as picked releases it, and so does a
  picked-route call. Step 5 closes it on a recharge or cancel.
- **Why it exists:** to return the deposit held against the Netbox, less charges.
- **Depends on it:** the customer's app status and chat view, refund messages, and Wiom Hub's Net Box return
  requests tab.
- **Link to the CSP side:** one link exists in code, and its wiring is UNKNOWN. TAS emits its customer-addressed
  recovery event on every pickup task completion, including a warehouse return ([step 8](08-after-recovery.md)).
  The customer backend's picked route takes exactly that payload. Asset Custody OS subscribes from its own config;
  whether the routing registry also lists the picked route is registry data. Without that route, nothing ties this
  step to [step 6](06-csp-money.md); with it, only the completion ties them, not the money. Either way a CSP can
  be charged while the customer is refunded, or paid while the customer gets nothing (`inferred`). Paths that
  emit nothing still release nothing: an accepted self-drop until its warehouse return, report unable, a timed
  loss.
- **Interfaces:** in from address-to-install (the deposit refunded); in from recharge-to-isp-renewal (lapse
  orders; every plan closes the order); shared with the customer chat bot (no
  slug) for return and UPI ID entries; shared with the legacy record and Kapture (no slug) for "picked".
- **Precedents:**
  - **CSP wallet withdrawal** retries a failed payout once on another rail (code default on), then reverses the
    debit with a reason; the refund does neither.
  - **The customer profile service's by-customer route** already returns deposit, late fee, pickup charge and
    refund; the app reads only status and the UPI ID flag from it.
  - **TAS's customer-addressed recovery event and the picked route** are an existing sender and receiver for a
    CSP-platform release trigger. A design that wants one should settle their routing and harden that door,
    not add a second trigger beside it. Asset Custody OS's own recovery-confirmed event names the connection, not
    the customer.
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
  price on stepped-up fees until logs show them processed.
- ISS-NBREC-250 · Neither refund service checks the caller, so any caller can redirect a refund, raise or cancel
  any customer's pickup, or waive a fee unrecorded · must not trust a request's account or UPI ID, or add refund,
  UPI ID, return or close actions without a customer-bound caller check.
- ISS-NBREC-257 · release side effects act on the whole customer account, not the returned Netbox's connection ·
  must not run account-wide removal or archival on a single Netbox's close.
- ISS-NBREC-27 · the picked route releases the refund and removes the account on TAS's completion event, which
  rests on the caller's word, a blank proof and no custody check · must not add a customer-side trigger beside
  it, or route the event to it, without a customer-bound caller check, a check that custody accepted the recovery,
  and effects scoped to one connection.

## 7. Unknowns

- Does the routing registry send TAS's customer-addressed recovery event to the customer backend's picked route?
  No subscription to it is in the code read; the registry's list of routes for the event settles it.
- Who sends the legacy task-side "recovered" message and the close-all message, and how often does the Wiom CX team
  close with resolution picked in Kapture? Legacy tickets service and Kapture data settle it.
- How many refunds fall at ₹0 or below, or above ₹500? Order data settles it.
- Do step-up events land? The caller that fires stored events is outside the code read; customer backend logs
  settle it.
- Can an archived customer still add a UPI ID to an order in ROUTER_PICKED_BUT_NO_UPI? A test of the archived
  account against both refund services settles it.
- How many orders sit in PROCESSING, FAILED or ROUTER_PICKED_BUT_NO_UPI, and how many still read CREATED after
  their legacy record closed with resolution picked (the rolled-back releases)? Order data settles it.
