# Netbox Recovery (NBREC) · Core

**Status:** DRAFT, not LOCKED · **As of:** 2026-10-01 · Read with `USING-WORKFLOW-CONTEXT.md`.

Facts come from code and config only. A label applies to a whole section unless a claim carries its own.

## 1. Purpose and outcomes

`implemented` for what the build does; "working" is `inferred`.

Netbox Recovery brings a Wiom-owned Netbox back from a home whose connection is ending, pays or charges the CSP, and returns the customer security deposit (customer SD) by UPI. Two unreconciled pickup systems run side by side: the CSP-platform chain (Connection Lifecycle OS → Asset Custody OS →
a TAS task) and a legacy pickup record that drives everything the customer sees.

**Working means:**
- **Customer:** asks once (or is lapsed), is visited or self-drops, and gets the customer SD back, less only shown charges. A customer who recharges or cancels keeps service and is not chased.
- **CSP:** gets one clear task for a Netbox really at that home, is paid for bringing it back, and is charged only for losses within its control.
- **Wiom:** the Netbox reaches Wiom stock or earns on a new connection; connection, custody, money and the
  customer record end in states that agree; nothing is paid twice or absorbed silently.

**Failure looks like:**
- A Netbox stays at a home or in a CSP's stock with nobody accountable, no clock biting.
- The customer never gets the deposit, or forfeits it by recharging, and nobody tells them.
- The CSP is charged for a Netbox they hold, for a customer's refusal or a Wiom-side delay, or paid for someone else's return.
- Records disagree: the task says recovered while custody says lost; the customer is "picked" with nothing
  back; the connection never closes.

## 2. Actors

`implemented` unless marked. Incentives are `inferred`.

| Actor | Goal | Incentives (gain / loss) | Sees / cannot see | Burden |
|---|---|---|---|---|
| **Customer** | End service; get the deposit back | Loses the pickup charge (unless self-drop), a late fee counted from order creation, or the whole refund by recharging after collection | Sees the legacy record's state. Cannot see whether a CSP task exists, when anyone will come, or why a refund failed | Gives a UPI ID up front; waits with no slot or date |
| **CSP (owner)** | Recover cheaply; protect the CSP Security Deposit | +recovery payout (₹50; prod UNKNOWN); −₹200 from the CSP Security Deposit on report-unable or 30-day loss; carry fee on recovered stock; each option moves ordering room (mechanic 4) | Sees the task, a reward line, a ₹200 warning, each payout as a wallet row naming only the Netbox. Cannot see why the pickup was raised, a rescue's cause, why a payout was ₹0, or manual review | Calls (own minutes when unmasked), travel, scan retries, photos; stores recovered Netboxes until a Wiom agent comes |
| **Admin** (Manager, Manager Plus) | Run the CSP's pickups | Same money, borne by the owner | Same task and push; a Manager gets the pickup but not its money pushes (ISS-NBREC-151) | Triage and delegation |
| **Technician** | Finish delegated work | Earns and bears nothing here (no money record names a member) | Only delegated pickups, never an amount. Not told when removed from one | Field work; a failed scan can show as success |
| **Wiom Ops team** | Clear photo reviews; correct custody | — | Wiom Hub pickup list, photo review, Asset Ledger, Blocked pickup. Cannot see deadlines or wait time, reassign, escalate, or cancel a recovery | Every photo completion needs a person; reconciliation by hand (`inferred`) |
| **Wiom CX user** | Close customer records | — | Only the legacy record, in Kapture. Resolving it as "Router Picked" releases the refund with no custody check | Customer chases |
| **Wiom Hub user with customer-module permissions** (team UNKNOWN) | Handle the customer refund | — | Return tab: amounts, UPI status, waiver. Cannot retry a payout or edit a UPI ID | One-at-a-time waivers |
| **External photo verifier** | Judge photos | — | Netbox id and two photos | Operator and production presence UNKNOWN |
| **"Wiom agent", warehouse, 3PL** | Take Netboxes back | — | Warehouse records only "returned by partner" or "by RA" | Who they are and who schedules visits is UNKNOWN |

## 3. Journey model

`implemented`.

```mermaid
flowchart LR
  S1["1 Start"] --> S2["2 Pickup task"]
  S2 --> S3["3 Field recovery"]
  S3 -- "photos" --> S4["4 Photo proof"]
  S4 -- "rejected, retry" --> S3
  S3 -- "scan, report unable" --> S6["6 CSP money"]
  S4 -- "Wiom Ops approve" --> S6
  S3 --> S8["8 After recovery"]
  S8 --> S6
  S5["5 Reversal"] -. "cancels task, restores Netbox" .-> S2
  S5 --> S6
  S1 -- "customer SD order" --> S7["7 Customer SD refund"]
  LEG["Legacy record closes as picked"] --> S7
```

Stages 6 and 7 are unlinked: the CSP can be charged while the customer is refunded, or paid while they aren't.

| Stage | What happens | Who acts | Truth owner | Triggers | Card |
|---|---|---|---|---|---|
| 1 Start | A return request, R15 lapse (~15 days after plan end) or CSP exit moves the connection to pending deactivation and a deployed, linked Netbox to awaiting recovery | Customer, customer backend, Exit OS | Connection Lifecycle OS; Asset Custody OS; customer profile service (order); legacy system (pickup record) | lapsed, exit cleanup | [stages/01-start.md](stages/01-start.md) |
| 2 Pickup task | TAS opens one pickup task for the holding CSP with a display deadline and a push; the CSP self-assigns or delegates | CSP, Admin | TAS | unassigned, self-assign | [stages/02-pickup-assignment.md](stages/02-pickup-assignment.md) |
| 3 Field recovery | Call, visit, scan the Netbox (task completes at once), fall back to photos, or report unable (immediate loss) | CSP, Admin, Technician | TAS; Asset Custody OS | can't reach customer, report unable | [stages/03-field-recovery.md](stages/03-field-recovery.md) |
| 4 Photo proof | Two photos go to an external verifier; only a Wiom Ops approval completes the task | CSP, verifier, Wiom Ops team | TAS | proof rejected, Ops approval | [stages/04-proof-verification.md](stages/04-proof-verification.md) |
| 5 Reversal | A recharge, cancel, Technician bind or supersede cancels the task and may restore the Netbox and reverse a charge | Customer, Technician | Connection Lifecycle OS; Asset Custody OS; CAEO | recharged, rescue | [stages/05-reversal.md](stages/05-reversal.md) |
| 6 CSP money | Recovery payout; flat ₹200 (Path B) or age-band loss price (Path A); collection and reversals | Systems; Wiom Ops team (mark lost, Blocked pickup) | Compensation OS (amounts); Payment Settlement OS (dues, money) | CSP payout, wrong charge | [stages/06-csp-money.md](stages/06-csp-money.md) |
| 7 Customer SD refund | Order built at the start; refund paid by UPI only when the legacy record closes as picked | Customer, Wiom CX user, Wiom Hub user | Customer profile service; legacy record | refund stuck, deposit | [stages/07-customer-refund.md](stages/07-customer-refund.md) |
| 8 After recovery | Recovered Netbox sits in CSP stock, is redeployed or returned via a Wiom agent; warehouse return closes custody and the connection; exit write-offs | CSP, Wiom agent, warehouse | Asset Custody OS; inventory system; Exit OS | warehouse return, won't close | [stages/08-after-recovery.md](stages/08-after-recovery.md) |

**States that matter across stages:**

| Record (owner) | States: plain name `identifier` |
|---|---|
| Connection (Connection Lifecycle OS) | active `ACTIVE` · paused `PAUSED` · pending deactivation `PENDING_DEACTIVATION` · deactivated `DEACTIVATED`. Every customer-side start stores reason customer request `USER_DEACTIVATION_REQUEST`. Never-installed connections also enter pending deactivation (booking cancel `USER_CANCELLATION`, install retry exhaustion `RETRY_EXHAUSTION`, exit fan-out): no Netbox, never a task, never finalised (ISS-NBREC-231) |
| Netbox custody (Asset Custody OS) | deployed `DEPLOYED` · awaiting recovery `CUSTOMER_RECOVERY_PENDING` · in CSP stock `IDLE` · awaiting hand-back `RETRIEVAL_PENDING` · lost `LOST` (non-recovery reason `NOT_RECOVERED_FROM_CUSTOMER`) · written off `WRITTEN_OFF` · returned `RETURNED` · damaged `DAMAGED` (terminal; only from awaiting hand-back, via a Wiom Ops classification nothing calls, ISS-NBREC-163). |
| Pickup task (TAS) | pending `PENDING_PICKUP` · under way `IN_PROGRESS` · under review `VERIFICATION_PENDING` · completed `COMPLETED` · cancelled `CANCELLED` (reason: rescue `RESCUED`, also used for supersede; report-unable `CSP_REPORTED_UNABLE`) · failed `FAILED`. Any other custody change, a loss for another reason included, leaves it open (ISS-NBREC-09, -10). Also stored: recovery method (e.g. `CSP_PICKUP`, `RETURNED_TO_WAREHOUSE`), failure reason |
| CSP due (Payment Settlement OS) | open `PENDING` · collected `SETTLED` · reversed `REVERSED` · never collectable `NOT_COLLECTABLE` · manual review `MANUAL_REVIEW_REQUIRED` |
| Customer SD order (customer profile service) | created `CREATED` · waiting for UPI `ROUTER_PICKED_BUT_NO_UPI` · processing `PROCESSING` · paid `SUCCESSFUL` · failed `FAILED` · closed `CLOSED` |
| Legacy pickup record (legacy system) | closed as picked `ROUTER_PICKED`: the only confirmed refund trigger, also written by bulk closes (ISS-NBREC-29, -215) · closed as customer retained `RECOVERED`: written by recharges, active-plan cancels, the task side, Kapture, a 50-day stale close and the admin bulk close; records no Netbox; the customer backend ignores it |

## 4. Driving mechanics

`implemented` for each behaviour; the intent label and its code signal follow.

1. **One start, four records, no reconciliation.** Legacy record, customer SD order, connection and custody record are written separately; the customer sees the legacy record, the CSP sees custody and TAS (partial bridges, ISS-NBREC-75). `intent unknown`: nothing reconciles them and no comment says why. *One fact, one owner* (Customer OS Principles) bites here.
   [Stage 1](stages/01-start.md)
2. **Narrow task eligibility.** A task needs exactly one active or paused connection and a linked, deployed Netbox. Two no-task populations: post-install starts dropped at custody (Netbox still at the home; ISS-NBREC-08), and never-installed connections, where no pickup is correct but the CSP's closing list promises one (ISS-NBREC-231, intent unknown).
   `deliberate` for several connections (a dedicated error); `accidental` for the non-deployed case (the log names a nonexistent reconciliation queue). [Stage 1](stages/01-start.md)
3. **Everything customer-side is a "customer request", and stays reversible.** R15 included, so every
   customer-side start passes the rescue gate, no time limit; exit starts never do. `accidental` for
   system starts stored as customer requests (a comment assumes system-raised pickups; none are raised); `deliberate` for no time limit (the expiry guard is commented out with a reason). [Stage 1](stages/01-start.md), [Stage 5](stages/05-reversal.md)
4. **Clocks that may not tick.** The 30-day loss sweep, urgent and overdue badges and the photo timeout need a scheduler prod config switches off in TAS and Asset Custody OS (prod yml, ISS-NBREC-01). Badge and photo timers are one-shot, made at task creation or photo submit, so enabling them reaches no open pickup (ISS-NBREC-207). `deliberate` rollout hold (prod config comment: enable once the dispatcher target and role exist). **What each CSP option costs** (`implemented`): silence costs no money unless the sweep runs, but keeps one ordering slot used (counted in Netbox Risk Exposure, subtracted from the deposit-backed ordering ceiling); report-unable records a ₹200 due and frees the slot; recovering keeps the slot used, adds a free-stock unit that can trigger the hoarding block, and restarts carry fee (ISS-NBREC-187, ISS-NBREC-55). Near its ordering limit, recovering is a CSP's worst option (`inferred`). [Stage 2](stages/02-pickup-assignment.md),
   [Stage 6](stages/06-csp-money.md)
5. **The deadline is a display.** The 7-day deadline (prod UNKNOWN) changes badges and hides the
   reward line; nothing escalates or moves a pickup to another CSP, even on exit. `deliberate` for
   display-only (a comment calls the window "informational"); `accidental` for the dead exit cancel (wired, never triggered). [Stage 2](stages/02-pickup-assignment.md)
6. **Completion rests on the caller's word.** Recovery confirmation is accepted from any active state, proof optional; stored scan proof is a blank image; TAS completes before custody validates; the CSP id comes from the request; permission checks do nothing. `intent unknown`:
   comments conflict on whether the id comes from the token, and none explains optional proof.
   [Stage 3](stages/03-field-recovery.md)
7. **Photo approval is advisory; Wiom Ops approval completes.** An automated approval leaves the task waiting
   and refuses the Wiom Ops override; a final rejection leads nowhere. `deliberate` for advisory approval and
   Wiom Ops completion (comments say so); `accidental` for the final-rejection dead end (code logs a "Wiom
   follow-up" that nothing receives). [Stage 4](stages/04-proof-verification.md)
8. **"Send back to Wiom" is an immediate loss.** Report-unable moves the Netbox straight to lost and creates a flat ₹200 due (collected after the cool-off, on the next cadence date, if the deposit covers it), whatever the reason, which only app analytics keeps. `deliberate` for the transition (code names it a CSP escalation); `intent unknown` for the "Wiom will handle it" copy (no follow-up exists).
   *Risk follows control* (CSP OS Principles) bites here. [Stage 3](stages/03-field-recovery.md)
9. **Two loss prices, two reversal routes.** Non-recovery is a flat ₹200 (code default) from the CSP Security
   Deposit, all or nothing, no wallet fallback, never collected before the CSP's go-live date (Path B); every
   other loss is age-band priced, wallet first (Path A). A found Netbox reverses by a scan or a reversal-request route, which differ; a warehouse return reverses nothing. `deliberate` for Path B's shape (comments: friction,
   not replacement economics); `accidental` for the divergent reversals.
   [Stage 6](stages/06-csp-money.md)
10. **The payout gates are thin.** Paid per event on leaving awaiting recovery by pickup or warehouse return; the 30-day payout window applies on the custody-scan and warehouse routes and is skipped on the main (TAS confirm) route. No posture, fraud-hold or exit check. `accidental` for the skipped
    window (code contradicts its own rule); `intent unknown` for the missing gates.
    [Stage 6](stages/06-csp-money.md)
11. **The refund follows the legacy record, not the recovery.** The refund pays only when the legacy record
    closes as picked (legacy task side, or a Wiom CX user in Kapture); the route from a CSP-platform recovery
    has no known caller. Refund = deposit − late fee − pickup charge (none on self-drop), one UPI payout capped
    at ₹500 (a code constant: cap `deliberate`, value `intent unknown`); any recharge closes the
    order whatever its status. `intent unknown` for the uncalled route and closing past pickup. *Value is never silently absorbed* (Customer OS Principles) bites here.
    [Stage 7](stages/07-customer-refund.md)
12. **Only a warehouse return ends the connection.** A recovered connection stays pending deactivation, and
    rescuable, until a warehouse return of the same Netbox. `accidental` (the removed timer's named replacement
    signal has no producer). [Stage 8](stages/08-after-recovery.md)
13. **The warehouse accepts everything.** Any state is accepted; returner type, not anomaly, decides disposition; a return from awaiting recovery pays the CSP whoever returned it. `deliberate` for
    accept-all and flag-not-reject (comments); `accidental` for paying on a 3PL return (the handler ignores the returner it flagged). [Stage 8](stages/08-after-recovery.md)
14. **Exit raises pickups for the leaving CSP, then races itself.** Exit deactivation sends pickups to the
    exiting CSP; at offboarding every held Netbox, deployed ones included, goes to hand-back and can be written off at once; the gate meant to wait for Netboxes never passes. `deliberate`
    for retrieval only at offboarding (a comment); `accidental` for the race and the dead gate.
    [Stage 1](stages/01-start.md), [Stage 8](stages/08-after-recovery.md)

## 5. Coupling

`implemented` unless marked.

| Shared record or workflow | What it shares | What moves if NBREC changes |
|---|---|---|
| Connection (Connection Lifecycle OS) | Pending deactivation, stored reason, rescue eligibility | CAEO rescue intent, shifting and service-request closure, counts waiting on deactivated |
| Netbox custody and Netbox Risk Exposure | Holder, state, recovery start, loss. Exposed: `CUSTODIED`, deployed, in CSP stock, awaiting recovery, awaiting hand-back, `RECOVERY_HOLD`; free stock: in CSP stock and `CUSTODIED` | Netbox ordering room and the free-stock (hoarding) check, carry fee, exit settlement, swaps |
| Partner location (CSP app) | Two `deliberate` rules: photo proof sends no phone location, pending a product and consent decision ([Stage 4](stages/04-proof-verification.md) §5); CleverTap events carry member location, kept out of every Wiom backend ([Stage 3](stages/03-field-recovery.md) §5) | Storing location on a server changes both rules: a policy change, not only a build |
| CSP Security Deposit and wallet (Payment Settlement OS) | ₹200 dues, payouts, reversals, top-up requests | Deposit gate for Netbox ordering, the deposit card, exit tranches, TDS registers |
| Recharge chain (customer backend → CRV → CAEO) | Rescue trigger; order close | Customer SD order, connection state |
| R-timeline (customer backend) | R15 lapse start; customer status, grace display | Customer app status, chat banners, recharge offers, and post-expiry messages scheduled apart from R15, which an R15 change leaves firing ([Stage 1](stages/01-start.md)) |
| Legacy pickup record, Kapture | Customer view, cancel eligibility, refund trigger, customer removal and archival | Customer app, Wiom Hub return tab, Wiom CX user flow |
| Inventory system | A second Netbox ledger, partner limits | Warehouse stock, eligible limits; never synced with custody (ISS-NBREC-78) |
| Netbox swap (custody saga, Hub swap) | Which Netbox the task names | Only the custody saga updates custody (ISS-NBREC-195, ISS-NBREC-196) |
| Shifting and service requests | The same connection | Neither closes on recovery (ISS-NBREC-182); neither links to a pickup |
| Masked calling | Customer contact | Real numbers leak when the bridge is off (ISS-NBREC-175) |
| CSP exit (Exit OS) | Exit deactivation, offboarding retrieval, write-off | Wallet swept at S4 and closed at S5; abort only before S4, never for integrity exits ([Stage 1](stages/01-start.md) §2); pickups stay with the exiting CSP (ISS-NBREC-36) |
| CSP notifications (CleverTap) | Pushes for pickup, payout, deduction | Pages set in code; copy and campaign overrides live in CleverTap (UNKNOWN) |
| CSP money corrections (Compensation OS adjustment batch; Enforcement OS FPV) | Manual, governed credits, debits and holds on any CSP's wallet or deposit | Neither is wired to NBREC; a payout correction could use either ([Stage 6](stages/06-csp-money.md)) |
| Precedents in other workflows | Install's server-checked happy code; Support Resolution OS's platform takeover ([Stage 3](stages/03-field-recovery.md)); reminders: TAS's daily install reminder, the notification service's restore SLA warning ([Stage 2](stages/02-pickup-assignment.md)); Hub mark-lost's record of a named Hub user and remark (unverified, ISS-NBREC-59) | Reusable; NBREC uses none. The legacy pickup record stores a server-made 4-digit code; whether anything checks it is UNKNOWN |

## 6. Problem map

`implemented` unless the issue is NEEDS-PROD-DATA. **LANDMINE** = a solution must not rely on it or widen its exposure. Full entries in `issues.md`.

**Stage 1 · Start**
- Starts that produce no task or no refund: ISS-NBREC-08, ISS-NBREC-67, ISS-NBREC-84; R15 errors counted as
  non-payment and holds ignored, ISS-NBREC-83 **LANDMINE**.
- Every start stored as a customer request, ISS-NBREC-81 **LANDMINE**; the customer-keyed deactivation skips its
  source check, ISS-NBREC-62 **LANDMINE**.
- Swaps: Hub swaps never reach custody, ISS-NBREC-195 **LANDMINE**; deactivation mid-swap breaks it,
  ISS-NBREC-196 **LANDMINE**.
- Exit retrievals stamp no reason, ISS-NBREC-40 **LANDMINE**. Self-drop never reaches the CSP, ISS-NBREC-80; a stale record reads as a retained customer, ISS-NBREC-214; never-installed connections shown as awaiting pickup, ISS-NBREC-231.
- Minor (S3): ISS-NBREC-111, ISS-NBREC-149.

**Stage 2 · Pickup task**
- Permission checks do nothing, ISS-NBREC-19 **LANDMINE**; any member acts on any pickup, ISS-NBREC-63
  **LANDMINE**.
- Timers off, ISS-NBREC-01 (a rollout gate); enabling them badges no open pickup, ISS-NBREC-207. Badges only, ISS-NBREC-35; no move between CSPs, ISS-NBREC-36; misleading card lines, ISS-NBREC-90, -91, -217. Silence holds an ordering slot; recovering adds free stock, ISS-NBREC-187 (S3).
- Minor (S3): ISS-NBREC-202, -210, -220; an Admin delegate gets no start button, ISS-NBREC-233; a failed assign still names the teammate, ISS-NBREC-235.

**Stage 3 · Field recovery**
- Cross-CSP actions and proof-free completion, ISS-NBREC-18 **LANDMINE**; walk-in return seizes another CSP's
  Netbox, ISS-NBREC-21 **LANDMINE**; custody confirm ignores the holder, ISS-NBREC-60 **LANDMINE**.
- Real customer numbers exposed, ISS-NBREC-22 **LANDMINE**, ISS-NBREC-175 **LANDMINE**.
- Blank scan proof, ISS-NBREC-41 **LANDMINE**; failed scans shown as success, ISS-NBREC-181 **LANDMINE**, ISS-NBREC-186 **LANDMINE**.
- The label-text check rejects genuine Netboxes, ISS-NBREC-204; a confirmed recovery names no member, ISS-NBREC-218; report-unable reason on no server record, ISS-NBREC-39 (S3).
- Minor (S3): ISS-NBREC-201, -208, -209, -211, -212, -213, -216, -230.

**Stage 4 · Photo proof**
- Automated approval deadlocks the task, ISS-NBREC-02 **LANDMINE**; final rejection leaves no way to prove
  possession, ISS-NBREC-03 **LANDMINE**; TAS completes before custody agrees, ISS-NBREC-38 **LANDMINE**.
- Timeout recorded as human rejection, ISS-NBREC-04; verifier untrustworthy, ISS-NBREC-43; two Hub screens on different records, ISS-NBREC-77; after a rejection the main doors offer only photos, ISS-NBREC-203; "completed" fires only on custody-driven closures, ISS-NBREC-221.
- Minor (S3): ISS-NBREC-136 (trust-adjacent), ISS-NBREC-205; Wiom Hub shows an approved-but-stuck task as done with no action, ISS-NBREC-234.

**Stage 5 · Reversal**
- A Technician bind cancels the pickup but leaves the loss clock running, ISS-NBREC-06 **LANDMINE**; a paid
  recharge can fail to rescue, ISS-NBREC-180 **LANDMINE**.
- Recovered connection revived by recharge, ISS-NBREC-07; cancels that say cancelled and do nothing,
  ISS-NBREC-73, ISS-NBREC-74; rescue lands paused, ISS-NBREC-108.

**Stage 6 · CSP money**
- "Wiom will handle it" is an immediate loss and ₹200 due, ISS-NBREC-05 **LANDMINE**; a self-drop accept pays nothing and
  leaves the task open, ISS-NBREC-09 **LANDMINE**; loss declaration priced as Path A, ISS-NBREC-10 **LANDMINE**;
  Blocked pickup can charge twice, ISS-NBREC-11 **LANDMINE**.
- Pricing gaps: unrecorded type is free, missing install date priced wrong, ISS-NBREC-14 **LANDMINE**.
- Reversals: same charge refunds differently by route, ISS-NBREC-15 **LANDMINE**; scan refund picks the wrong
  due and can pay twice, ISS-NBREC-16 **LANDMINE**; damage dues refund to the wrong pocket, ISS-NBREC-17
  **LANDMINE**; a CSP mismatch keeps the charge, ISS-NBREC-54 **LANDMINE**; a past holder's self-revert misses
  the real charge, ISS-NBREC-61 **LANDMINE**.
- Trust: confirmation credits whichever CSP and method the caller names, ISS-NBREC-20 **LANDMINE**; internal
  mark-lost and Blocked-pickup endpoints authenticate nobody, ISS-NBREC-59 **LANDMINE**.
- Payout gates: window skipped on the main route, ISS-NBREC-47 **LANDMINE**; re-entry earns again, ISS-NBREC-115, and no posture, fraud-hold or exit check, ISS-NBREC-125 (both S3).
- Exit: full deposit released with dues open, ISS-NBREC-52 **LANDMINE**; an exited CSP's Netbox debt never blocks re-entry, ISS-NBREC-189 **LANDMINE**; payouts credited after S4 are stranded, ISS-NBREC-232 **LANDMINE**.
- Path A charged for a Wiom-side collection delay, ISS-NBREC-183 **LANDMINE**.
- Also: all-or-nothing ₹200, ISS-NBREC-50; no go-live date, never charged, ISS-NBREC-51; reward vanishes while
  payable, ISS-NBREC-89; the post-scan "added" sheet always shows ₹50, ISS-NBREC-118 (S3); unverified CSP payout UPI ID, ISS-NBREC-146 (S3).

**Stage 7 · Customer SD refund**
- Pickup but no order, ISS-NBREC-31 **LANDMINE**; pickup sent before the order, ISS-NBREC-32
  **LANDMINE**; two open orders, ISS-NBREC-68 **LANDMINE**; duplicate-payout guards off, ISS-NBREC-69
  **LANDMINE**.
- Pricing: R15 undoes self-drop, ISS-NBREC-30 **LANDMINE**; a deeplink waives the pickup charge, ISS-NBREC-72
  **LANDMINE**; step-up reads the current config, ISS-NBREC-140 **LANDMINE**; pickup charge follows the choice
  not the method, ISS-NBREC-142 **LANDMINE**; missing config leaves the refund wrong, ISS-NBREC-143 **LANDMINE**.
- ₹500 cap, ISS-NBREC-23; failed payouts unrecorded or replayed, ISS-NBREC-24, ISS-NBREC-25, ISS-NBREC-66;
  recharge forfeits an owed refund, ISS-NBREC-26; recovery route has no caller, ISS-NBREC-27; failed lookup
  skips the refund, ISS-NBREC-28; a lapse-collected customer archived out of reach of the refund, ISS-NBREC-228; payout event amount wrong by 100×, ISS-NBREC-144 (S3, integrity-adjacent); no refund-releasing close names a CX agent, ISS-NBREC-229 (S3).

**Stage 8 · After recovery**
- Warehouse return never reverses a loss charge, ISS-NBREC-12 **LANDMINE**; a 3PL return still pays the CSP,
  ISS-NBREC-13 **LANDMINE**; a dropped internal signal lets a returned Netbox go lost, ISS-NBREC-79 **LANDMINE**;
  a "cleared" write-off figure no ledger held, ISS-NBREC-123 (S3, integrity-adjacent).
- Bulk close marks "picked" with no refund, ISS-NBREC-29 **LANDMINE** (admin bulk close too, ISS-NBREC-215, S3); Hub customer exit archives a holder,
  ISS-NBREC-33 **LANDMINE**.
- Carry fee restarts on recovery, internal recoveries included, ISS-NBREC-55 **LANDMINE**, ISS-NBREC-128
  **LANDMINE**.
- Exit: in-use Netboxes written off, ISS-NBREC-188 **LANDMINE**; the
  Netbox gate never passes, ISS-NBREC-190 **LANDMINE**; the order block never fires, ISS-NBREC-194 **LANDMINE**;
  a past holder moves another CSP's Netbox, ISS-NBREC-191 **LANDMINE**.
- Two Netbox ledgers diverge, ISS-NBREC-78; recovering Netboxes skipped at exit, ISS-NBREC-37; custody's connection flag misreports, ISS-NBREC-206.

## 7. Where reality may diverge from the build

**Production config that may switch behaviour off** (`implemented` as config; live values UNKNOWN):
- Scheduler flag `AWS_SCHEDULER_ENABLED` false (prod yml) in TAS and Asset Custody OS: no badges, photo
  timeout or 30-day loss unless an outside caller runs the sweeps (mechanic 4). It gates one-shot per-task timers only; a cron-driven daily scan (TAS's install reminder) sits outside it ([Stage 2](stages/02-pickup-assignment.md) §4). Asset Custody comments record an outside caller running carry-fee accrual in prod (`reported (code comment)`). The 30-day sweep's caller is UNKNOWN.
- Many timers and amounts have no code fallback; prod values are UNKNOWN: recovery window `recovery-max-window-seconds`, payout `recovery-payout-amount-paise`, attempt cap, cool-offs, cadence, band rates.
- Masked calling `IVR_USER_CONNECTION_ENABLED` false (prod yml): most "masked" calls may return the real number.
- Kapture's refund hook, the photo verifier's address and each CSP's go-live date (a direct database update) decide whether refunds, automated verdicts and ₹200 collection happen.

**Parallel and legacy systems.** The legacy pickup record lives in the legacy ticket service, which is readable; the legacy task side, Kapture's configuration and its agent data are not. The legacy pickup chain (own task and photo review) may not still run end to end (ISS-NBREC-76). Kapture has no "refused" resolution; what a CX user can read: [Stage 7](stages/07-customer-refund.md) §3. The CSP app's older pickup flow is a live door onto the same TAS task (ISS-NBREC-212).

**Cases nobody handles today** (`implemented`): starts with no task; final photo rejections; approved-but-stuck tasks; customer-caused report-unable; rescues after collection; forfeited refunds; failed payouts; manual-review dues; flagged warehouse returns; exits stuck at offboarding.

**Workarounds the build leaves open** (`inferred`, not observed): the Netbox-tab custody scan to escape a stuck or rejected photo task; a delegated Technician scanning after a final rejection; a walk-in return or loss declaration on a recovering Netbox; raising a return to clear the free-stock threshold, ordering, then cancelling.

## 8. Unknowns that change decisions

| Unknown | What it would change | Who or what settles it |
|---|---|---|
| Does anything run the 30-day sweep? Is the timer flag off in prod? | Whether silence ever costs the CSP money; whether any loss, badge or photo timeout fires | Prod environment; sweep logs; overdue tasks never lost |
| Live recovery payout, recovery window, attempt cap, cool-offs, cadence | Every incentive and timing argument | Parameter Store; Engineering |
| Does anything call the CSP-platform route to the customer refund? | Whether a scan-only recovery ever refunds or removes the customer | Routing subscriptions; refunds after task completion |
| Is the legacy chain live, and is Kapture's refund hook on? | Which record triggers refunds; how many pay with no Netbox back | Prod flags; Wiom CX team |
| Is a photo verifier live? | Whether every photo completion is a Wiom Ops approval | Prod config; verdict records |
| Who are the Wiom agents, who schedules visits, which return type do they record? | Whether CSPs are charged for Wiom-side delay; whether normal returns read as 3PL anomalies | Wiom Ops team; warehouse data |
| How many CSPs lack a go-live date? | Whether ₹200 is collected at all | Payment Settlement data |
| Are internal endpoints reachable around the CSP gateway; does the Hub proxy check Hub login? | Severity of every trust landmine | Engineering (network policy) |
| Does pending deactivation cut access on an active plan? | What an active-plan return or a dropped recharge costs the customer | Engineering; session data |
| How often are starts dropped, recharges dropped, or swaps done outside custody? | Size of the no-task and wrong-Netbox problems | Data, no-task split by previous state (ISS-NBREC-231) |
| Which exit timer fires first, and do exits reach the final stage? | Whether exits raise pickups and write off Netboxes | Exit config; exit data |
| How do exit tranches reach the CSP's bank? (No bank-payout call outside withdrawals) | Whether an exiting CSP is paid at all, and where post-S4 payouts can go | Payment Settlement OS team; Finance |
| How often does the label-text check reject a matching barcode (ISS-NBREC-204)? | Whether disputed recoveries start at the scan or at photo review | TAS scan-attempt log lines and their 7-day frames ([Stage 3](stages/03-field-recovery.md)) |
| How often do CSP members' CleverTap events carry a location fix; is call-history sync on? | Whether report-unables can be tested against real visits and calls | CleverTap location status; remote config, call records |

## 9. Observables

Business names for the data MCP; identifiers in section 3.

- **Starts:** return request (self-drop or home pickup), R15 lapse, CSP exit deactivation, legacy pickup record
  created, pending deactivation (with previous state and deactivation reason), Netbox entered recovery, pickup task created.
- **Task:** acknowledged (no actor), photo attempts (times, status, rejection source), assigned (self or delegated), urgent, overdue, verdict (approved, rejected retry or final; only an automated one writes a processed-callback row), verification timeout, completed (by scan, Wiom Ops approval or warehouse return; no actor), cancelled (rescued or superseded, reported unable), failed on loss; recovery method, cancel and failure reason.
- **Custody:** recovery confirmed (method), lost with the non-recovery reason (report-unable or 30-day sweep, told apart by audit trigger), lost for another reason, retrieval timeout, written off, returned (by partner or by RA),
  return anomaly flag, cross-CSP scan flag, Blocked pickup correction.
- **CSP money:** recovery payout credited or ₹0, non-recovery due created, collected, rolled over, never
  collectable, reversed, manual review; custody-loss due; carry fee; top-up.
- **Reversal:** recharge confirmed, rescue intent, connection rescued (active or paused), cancel accepted or refused.
- **Customer refund:** order created, late-fee step-up, waiver, legacy record closed as picked or as customer
  retained, legacy close source (updater; never a CX agent, ISS-NBREC-229), Hub CSP-collected flag and date (legacy task side), waiting for
  UPI, payout requested, paid, failed, order closed (by recharge or cancel), customer removed and archived.
- **Contact and scan:** in CleverTap, member location on every CSP-app event; call taps, start sheet, "Yes, I have it", report-unable reason per task, scan attempt (double-counted, ISS-NBREC-230). TAS log lines per scan attempt: device, app version, raw read, result, 7-day frame link ([Stage 3](stages/03-field-recovery.md) §4); retention UNKNOWN.
- **Client command failures:** Crashlytics non-fatals for failed acknowledge and assign, per account, device model, OS and app version ([Stage 2](stages/02-pickup-assignment.md) §7).
- **Links:** each link activation with outcome and target; a pickup-task link logs "in app" though it lands on Home (ISS-NBREC-222).
- **Device health (outside NBREC):** per-device ping windows from router outage detection: independent evidence a Netbox was online before a visit; retention UNKNOWN.
- **End state:** connection deactivated by warehouse return, or still pending deactivation.
