# Stage 7 · Customer security deposit refund

DRAFT · read with `USING-WORKFLOW-CONTEXT.md` and `00-core.md`.

## 1. What this stage is

The customer security deposit (customer SD) returns by UPI once the Netbox is back, separate from CSP money ([06](06-csp-money.md)). `implemented`

- **Starts** when the customer SD order is created, by the customer's return request in the app or the automatic lapse path (R15; R25 only from old queued events).
- **Order states:** `CREATED` (entry); `ROUTER_PICKED_BUT_NO_UPI` ("waiting for UPI": Netbox picked, no UPI ID); `PROCESSING` (payout requested); `SUCCESSFUL` (paid); `FAILED`; `CLOSED`.
- **Exit:** paid, failed, closed (cancel, recharge, or other close), waiting for UPI, or stranded: no order row, a ₹0 or negative amount, or stuck in processing.

## 2. Normal path

`implemented`

1. The customer picks **self-drop** or **home pickup**, enters a UPI ID; the app verifies it before saving.
2. The customer profile service raises the pickup first ([01](01-start.md)), then builds the order: deposit − late fee − pickup charge (no pickup charge on self-drop). Pickup charge and late-fee tiers come from the polygon config named on the order.
3. Late-fee step-ups are scheduled per tier.
4. The message orchestrator sends the pickup-requested, self-drop and slab-change messages.
5. **"Netbox picked" arrives.** Only the legacy pickup record closing as picked confirms it: the legacy task side reports the Netbox recovered, or a Wiom CX user resolves the Kapture copy as "Router Picked". The customer backend then frees the Netbox, revokes the mandate, marks the customer REMOVED, removes the plan link, schedules archival (30 min), and calls the refund step best-effort, swallowing its failure. A separate NBREC completion route runs the same steps but never closes the legacy record, and has no known caller (§5, ISS-NBREC-27).
6. **Refund step** (message texts UNKNOWN). No UPI ID: waiting for UPI; a "Netbox picked, no UPI ID" message fires. UPI ID present: processing, one UPI payout requested through Razorpay; a "payout accepted" message fires.
7. **The payout result comes back.** Paid fires a "payout succeeded" message. Failed sends nothing.
8. A UPI ID added later to a waiting-for-UPI order runs step 6 again.

## 3. Experience

### Customer

- **Promised.** The method screen says "refund as soon as the Netbox is returned"; the self-drop card says "Full security refund". In fact it needs a legacy close, a stored UPI ID, and an amount between ₹0 and ₹500 — and a recharge can forfeit it. `implemented`
- **Amounts shown** `implemented`: the late fee never (ISS-NBREC-85); an invented late charge on the pickup summary (ISS-NBREC-86); day-16/19 lapse messages quote a fee on a different day basis (ISS-NBREC-70).
- **Self-drop** `implemented`: the "Wiom Care Center" is not modelled; the stored address is the CSP's and a CSP pickup is still raised (ISS-NBREC-80). The lapse path or add-UPI deeplink can flip the choice (ISS-NBREC-30, ISS-NBREC-72).
- **What the app shows:** a customer status built from the order and the legacy Netbox lookup, never from NBREC. `implemented` unless marked.
  - **Waiting for UPI:** shown as an open return. Lapse (R15) orders are created with no UPI ID, so every lapse collection lands here unless the customer added one first. The chat header reads "Net inactive" with a **"Recharge"** button; only a message deeplink opens "add UPI", and only while a pickup is outstanding. The refund service accepts a UPI ID on a waiting order whatever the customer's archival state, but archival 30 minutes after "picked" deletes the login-to-account mapping, so reaching it may be impossible (ISS-NBREC-228, open question 5). Tapping "Recharge" closes the order and forfeits the refund (ISS-NBREC-26; `inferred`).
  - **Processing:** "Refund in process", including on orders stuck there for good (ISS-NBREC-25).
  - **Failed:** the chat header falls through to **"Live"**. No Manage row applies; the backend refuses a new UPI ID, leaving the customer no action and no notice (ISS-NBREC-66).
  - **Detached Netbox with no order or a closed order:** "Service suspended", with recharge blocked in the app even when nothing was paid (ISS-NBREC-88).
- **Cannot see:** the CSP pickup, payout reference, paid date or failure reason.

### Wiom Hub user with customer-module permissions (Net Box Return Requests tab)

Which team holds these permissions is UNKNOWN. `implemented`
- **Shows:** deposit, pickup charge, late fee (waivable), total refund, UPI-added status (reminder option), refund status, and, for the latest legacy record, "CSP collected Net-box" and its date, fetched from the legacy task side (how it is set: UNKNOWN).
- Waiting for UPI reads **"Not started"**, like created, although the Netbox is back and money is owed.
- A closed latest order replaces the tab with "Net-box recovery (Status closed — Customer has already recharged)", whatever closed it (cancel, recharge after pickup, forfeit); the legacy block disappears too.
- **The waiver.** The Hub dialog requires a typed reason; the backend does not — it stores whatever arrives and checks no caller identity. Sends no customer message; records the reason but not who waived. The whole refund block, waiver included, is hidden when the total is ≤ 0 (ISS-NBREC-170).
- **Cannot:** retry a payout, edit a UPI ID, close the order or raise a pickup from this tab (ISS-NBREC-95). The reminder cooldown is browser-only (ISS-NBREC-137).

### Wiom CX user (Kapture)

Resolving the record as "Router Picked" triggers the refund, REMOVED and archival, with no check a Netbox came back and no record of which agent did it (ISS-NBREC-229). "Customer Recovered" (customer retained) does nothing for the refund, and a record reading recovered never means the Netbox came back: recharges, active-plan cancels, the task side, the 50-day stale close (ISS-NBREC-214) and the admin bulk close write it too. Kapture's router-pickup resolutions are only Ticket Unresolved, Customer Recovered and Router Picked; any other value only reopens the Kapture ticket with a system comment. No "refused" resolution exists in readable code; subtypes are Kapture-configured text (UNKNOWN). Legacy ticket comments show in Kapture, but no Wiom-internal screen shows TAS's report-unable reason or note, so a CX user reads a refusal only from a Kapture subtype or comment. Kapture's prod status: UNKNOWN. `implemented`

### CSP

The CSP sees nothing of the refund. Its address and mobile serve as the self-drop point, and can be dropped on the lapse path (ISS-NBREC-148); no known CSP action starts the refund. `implemented`

## 4. Mechanics and parameters

`implemented`

- **Amount.** Refund = deposit − late fee − (pickup charge unless self-drop).
  - No floor, and no damage or partial-return deduction (ISS-NBREC-141).
  - The pickup charge ignores how the Netbox came back (ISS-NBREC-142).
  - Deductions need a config id on the order; without one, the refund is the full deposit, or ₹0 (ISS-NBREC-143).
  - "Migrated" customers' deposits can silently read as 0 (ISS-NBREC-71).
- **Late fee.**
  - Tiers count **days since order creation**; fee is 0 at creation.
  - Step-ups read the customer's current config, not the order's (ISS-NBREC-140).
  - The fee freezes once a UPI ID exists, once waived, or once it leaves created.
  - Waivable once, while created or waiting for UPI.
- **Payout.**
  - One UPI payout per order, keyed on the order id, more than ₹0 and at most ₹500, no split (ISS-NBREC-23).
  - A repeat request replays the stored result (ISS-NBREC-25).
  - Per-customer duplicate checks are off (ISS-NBREC-69).
  - Results overwrite the order whatever its status (ISS-NBREC-64, ISS-NBREC-65).
- **Closing.** Every successful plan activation closes any open order (ISS-NBREC-26). So does an active-plan cancel ([05](05-reversal.md)).
- **Who a legacy close names** (ISS-NBREC-229): never the CX agent; Kapture closes store one system id and the subtype; the task side the CSP's id; the admin bulk close the admin user.

| Parameter | Default | Who can change it | Effect |
|---|---|---|---|
| Deposit | customer record; polygon config for "migrated" customers; live UNKNOWN | data | Base of the refund |
| Pickup charge | polygon config, UNKNOWN | polygon config API; no Hub screen; API user UNKNOWN | Deducted unless self-drop |
| Late-fee tiers (start/end day of each tier) | polygon config, UNKNOWN | same | Deducted while created with no UPI ID |
| Payout cap | ₹500, code constant | code change | Amounts above it, or ≤ ₹0, never pay |
| Archival after "picked" | 30 min, code default | config | When the customer is archived |

## 5. Deliberate or accidental

| Behaviour | Label | Code signal |
|---|---|---|
| A payout cap exists | deliberate | A comment calls it "a decision this business made", even if the payment provider changed. |
| The ₹500 value, and the hard-coded constant | intent unknown | The same comment calls the hard-coding "worth knowing" but out of scope. |
| Per-customer "no second payout" checks off | intent unknown | Commented out with no reason; the class header still lists them as critical guardrails. |
| Late fee counted from order creation | deliberate (charge side) | A comment says the tier fields "mean days from order created"; the mismatch with quoting messages is not shown as chosen (ISS-NBREC-70). |
| Late fee frozen once a UPI ID exists | deliberate | Repeated comments: after UPI submission the "late fee is never updated". |
| Recharge closes the order | deliberate; intent unknown past pickup | A comment: close "after plan is created successfully"; no status check; a failed close is swallowed, error log commented out. |
| Cancel closes the order with no refund | deliberate | A comment: no refund, since the Netbox was never collected. |
| A legacy Netbox lookup that errors counts as "attached" | deliberate | A comment: the alternative would push customers into refund on network blips. |
| A legacy Netbox lookup that returns nothing counts as "detached" | intent unknown | Only the error path is explained in a comment. |
| FAILED written, then rolled back | accidental | The code writes FAILED, then throws in the same transaction (ISS-NBREC-24). |
| Refund step re-runs on paid orders | accidental | Neighbouring paths refuse a paid or in-flight order; this one sets one back to processing, unguarded (ISS-NBREC-25). |
| Lapse path rewrites self-drop | accidental | A call meant to ensure an order exists has no "unchanged" value (ISS-NBREC-30). |
| Step-up uses the current config | accidental | Every other recompute uses the order's stored config (ISS-NBREC-140). |
| Failed shown as "Live" | accidental | Declared and unit-tested, but the chat header has no branch and falls to the active default. |
| Pickup charge follows the choice, not the method | intent unknown | The completion route receives the method and drops it, uncommented (ISS-NBREC-142). |
| Kapture "Router Picked" refunds with no custody check | intent unknown | Maps straight to the picked close; no check exists. |
| NBREC completion route | producer side deliberate; subscriber never wired; consumer intent unknown | Mirrors TAS's customer-addressed recovery event, which carries the customer id on three paths: in-task scan (emitted before custody, ISS-NBREC-38), custody scan and warehouse return (after custody; a TAS comment says this gives a refund system an addressee). QA routing sends it only to Asset Custody, which rejects it (ISS-NBREC-45; prod routing UNKNOWN); nothing calls the route (ISS-NBREC-27). |
| UPI ID verified only in the app | intent unknown | The backend checks format only (ISS-NBREC-146). |

## 6. Exceptions and failure

`implemented` unless marked.

- **No order, or an order that cannot pay.**
  - The pickup is sent before the order is built, so a failed build leaves it refund-less (ISS-NBREC-32).
  - A customer with no name gets a pickup and no order (ISS-NBREC-31).
  - Orders of ₹0, below ₹0 or above ₹500 are refused at payout (ISS-NBREC-71, ISS-NBREC-143, ISS-NBREC-141, ISS-NBREC-23).
  - Concurrent creates can leave two open orders, after which every call for that customer fails, including close (ISS-NBREC-68).
- **"Picked" never arrives, or arrives wrongly.**
  - An NBREC-only recovery refunds nobody and leaves the customer not REMOVED (ISS-NBREC-27).
  - A failed legacy Netbox lookup skips the picked handling, no retry (ISS-NBREC-28).
  - Two bulk closes write "picked" with no refund (ISS-NBREC-29, ISS-NBREC-215).
  - The refund call after "picked" is best-effort and its failure is swallowed.
  - An order left in created has no payout path: adding a UPI ID there only stores it.
- **Payout failure and re-runs.**
  - A synchronous failure leaves no failed record; the add-UPI path also loses the new UPI ID after messaging the customer (ISS-NBREC-24).
  - Asynchronous failures are silent and never retried (ISS-NBREC-66).
  - Re-runs replay: paid orders return to processing; a Razorpay refusal is never re-sent (ISS-NBREC-25).
  - A lost result strands the order in processing; a reversal silently turns paid into failed (ISS-NBREC-65, ISS-NBREC-144).
- **Conflicting updates:** a recharge closing a picked order, a late result reopening a closed one, lapse repricing self-drop (§4; ISS-NBREC-26, ISS-NBREC-64, ISS-NBREC-30); slab messages with wrong dates/timing (ISS-NBREC-139, ISS-NBREC-145).
- **Abuse currently possible.**
  - A Kapture close pays a refund with no Netbox back.
  - A refunded customer who recharges and returns again can get a fresh full-deposit order, paid again (ISS-NBREC-69; `inferred`).
  - Checks no caller identity on create, UPI update, waive or close; protection rests on the customer gateway (UNKNOWN).
  - Pays to whatever UPI ID is stored (ISS-NBREC-146).
- **Who handles what the system cannot resolve.**
  - **Nobody**: failed or stuck payouts, refunds forfeited by recharge, waiting orders of archived customers (ISS-NBREC-228), pickups with no order, ₹0 and over-cap orders. No payout reconciliation or alert exists.
  - **The Wiom Hub user** can only waive the late fee and send a reminder.
  - **A Wiom CX user** can reopen a closed legacy record in Kapture; it reopens only the legacy record and task and reverses no customer-side step ([05](05-reversal.md)).
  - Only **Engineering** can close, correct a UPI ID, re-drive a payout under a new key, or repair duplicates (`inferred`).

## 7. Work and cost today

- **Customer:** gives a UPI ID up front, then is chased by messages; can lose pickup charge, late fee, or the whole refund unexplained.
- **Wiom Hub user:** waives fees one at a time. **Wiom CX user:** Kapture close releases the refund.
- **Wiom money:** at most ₹500 per order. Over-refunds from no-config orders, flipped self-drops and double refunds; under-refunds from wrong tiers and pickup charges for never-happened pickups.
- **Audit trail:** the order keeps no status history and no record of who waived; its completion time survives a later flip to failed. `implemented`

| Truth | Owner |
|---|---|
| Order, amounts, status, UPI ID | customer profile service |
| Payout transaction | payout service and Razorpay; the order may disagree |
| Deposit amount, customer state, "detached", archival | customer backend (legacy Netbox lookup) |
| Pickup charge, tiers | polygon config |
| "Netbox picked" | legacy pickup record and Kapture, not NBREC |
| Message text; delivery | orchestrator templates (UNKNOWN); in-app chat history plus CleverTap, fan-out UNKNOWN |

## 8. Upstream and downstream

- **[01](01-start.md)** creates the order; each creation also sends the pickup and deactivation, so retries duplicate them.
- **[03](03-field-recovery.md)/[04](04-proof-verification.md)** complete NBREC, not known to reach this stage; only the legacy close does. This is where *Value is never silently absorbed* bites.
- **[05](05-reversal.md):** recharge or active-plan cancel closes the order; a plan-inactive cancel leaves it open.
- **[06](06-csp-money.md):** no link; the CSP can be charged while the customer is refunded, or paid while the customer is not.
- **[08](08-after-recovery.md):** "picked" also marks the customer REMOVED and archives them; legacy and NBREC records never reconcile.
- **An NBREC-driven refund** would still need a routing subscription (its own event type or a filtered one), one post-custody emission on the in-task path, dedupe, and closing the legacy record.
- **Why it exists:** return the deposit held against the Netbox, less collection and lateness charges. **Depends on it:** the app's customer status, the Hub tab, refund messages.

## 9. Issues here

**[L]** = LANDMINE. ISS-NBREC-23 ₹500 cap · ISS-NBREC-24 failed payout unrecorded, UPI ID lost · ISS-NBREC-25 re-run replays paid orders · ISS-NBREC-26 recharge forfeits an owed refund · ISS-NBREC-27 completion route uncalled · ISS-NBREC-28 failed lookup skips "picked" handling · ISS-NBREC-29 **[L]** bulk close, no refund · ISS-NBREC-30 **[L]** lapse undoes self-drop · ISS-NBREC-31 **[L]** no name, no order · ISS-NBREC-32 **[L]** pickup before order · ISS-NBREC-64 late result reopens an order · ISS-NBREC-65 failed events from unchanged rows · ISS-NBREC-66 failed refund silent · ISS-NBREC-68 **[L]** two open orders · ISS-NBREC-69 **[L]** payout guards off · ISS-NBREC-70 two day counts · ISS-NBREC-71 ₹0 "migrated" orders · ISS-NBREC-72 **[L]** deeplink flips to self-drop · ISS-NBREC-80 self-drop never reaches the CSP · ISS-NBREC-85 "Full" refund still deducts · ISS-NBREC-86 invented late charge · ISS-NBREC-88 unpaid shown finished · ISS-NBREC-95 Hub tab has no actions · ISS-NBREC-137 browser-only cooldown · ISS-NBREC-139 day-0 messages · ISS-NBREC-140 **[L]** step-up reads current config · ISS-NBREC-141 no floor or ceiling · ISS-NBREC-142 **[L]** charge follows the choice · ISS-NBREC-143 **[L]** no config id · ISS-NBREC-144 event amount 100× small · ISS-NBREC-145 wrong "next slab" date · ISS-NBREC-146 UPI ID unverified · ISS-NBREC-148 lapse drops the CSP mobile · ISS-NBREC-164 unread polygon fields · ISS-NBREC-165 dormant queues · ISS-NBREC-170 waiver hidden · ISS-NBREC-214 stale record closed as recharged and recovered · ISS-NBREC-215 admin bulk close · ISS-NBREC-228 lapse customer archived out of reach of the refund · ISS-NBREC-229 no CX agent on refund-releasing closes.

## 10. Known vs assumed

- **Implemented:** §2–§6 unless marked. **Inferred:** the "Recharge" forfeit path; double refunds; engineering as sole repair route.
- **Open questions:** (1) Does anything call the NBREC completion route in prod? (2) Is Kapture on, and how often is "Router Picked" used? (3) Live deposit, pickup charge and tiers; do refunds fall outside ₹0–₹500? (4) How many orders sit processing, failed, waiting for UPI, or closed after pickup? (5) After archival ([08](08-after-recovery.md)), can the same login still reach the old waiting order? UNKNOWN (ISS-NBREC-228). (6) Does the customer gateway bind the account to the caller? (7) What do refund templates say? (8) Were tiers meant as days since creation?
