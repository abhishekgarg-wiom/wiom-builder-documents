# Stage 5 · Reversal: recharge, cancel, rescue and supersede

**Status:** DRAFT, not LOCKED · **As of:** 2026-10-01 · Netbox Recovery (NBREC) workflow context. Read with
`USING-WORKFLOW-CONTEXT.md` and `00-core.md`.

## 1. What this stage is

A reversal can land at any point while a recovery is open, via a customer recharge, a customer cancel, a
Technician bind during install, or a supersede by a new recovery of the same Netbox on a different connection.

- **Entry:** connection `PENDING_DEACTIVATION`; Netbox `CUSTOMER_RECOVERY_PENDING` (awaiting recovery), `LOST`
  or `WRITTEN_OFF`; pickup task open, or already closed by stages 3–4.
- **Exit, reversed (recharge or cancel):** connection `ACTIVE` or `PAUSED`. The Netbox is `DEPLOYED` again,
  bound to its last connection. The pickup task is `CANCELLED` with cancellation reason `RESCUED` (reason code
  `DEVICE_RESCUED`). A lost or written-off Netbox gets a liability reversal request. The customer SD order is
  `CLOSED` and the legacy pickup record is closed. A Technician bind or a supersede exit more narrowly (§2C–D).
- **Exit, not reversed:** the reversal fails silently somewhere along the chain, and the recovery carries on
  through stages 2–8 unnoticed.

## 2. Normal path

**A. Customer recharge** (`implemented`)
1. The customer pays. The customer backend activates the plan, closes the customer SD order whatever its
   status, cancels and reschedules the R-timeline, and queues a close of the legacy pickup record.
2. A recharge message reaches the platform bridge, which calls CRV (Customer Recharge Validator) synchronously.
3. CRV takes the customer's **newest** connection, whatever its state, and confirms the recharge.
4. CAEO raises a rescue intent only when it has a record for that connection that is not stale or closed and
   shows the connection as pending deactivation.
5. Connection Lifecycle OS checks three things: pending deactivation, a rescue-eligible stored reason
   (`USER_DEACTIVATION_REQUEST` or `PAUSE_DURATION_EXCEEDED`), and a prior CAEO state (carried with the intent)
   that is not closed. It then reads the recharge window (§4). A future window end goes `ACTIVE`; otherwise
   `PAUSED` with pause reason `RESCUE`, and the pause count goes up by one.
6. Asset Custody OS finds the Netbox (by last connection) if awaiting recovery, lost or written off; moves it
   to deployed, re-binds the connection, clears the recovery start, and resets the idle and carry-fee
   counters. A lost or written-off Netbox also gets a liability reversal and returns to Netbox Risk Exposure.
7. TAS cancels the active pickup task.
8. Payment Settlement OS reverses the ₹200 (or Path A) due (stage 6).

**B. Customer cancel** (`implemented`)
1. The customer taps "नेट-बॉक्स वापसी कैंसिल करें" (cancel Netbox return) in Manage, which is shown while the
   order is `CREATED`, or uses the chat cancel CTA (app version gate). Then they confirm.
2. The customer backend accepts it only with an open legacy pickup record, then checks whether the plan is
   active (plan end in the future).
3. **Plan active:** Connection Lifecycle needs exactly one pending-deactivation connection for the customer
   with reason `USER_DEACTIVATION_REQUEST`, and supplies a placeholder prior CAEO state so A5's third gate
   always passes — this route never consults CAEO. It then runs the rest of A5 (window check, A6–A8); the
   order is closed (best-effort, no refund), the legacy record is closed, and a message workflow is sent.
4. **Plan inactive:** only the message workflow is sent.

**C. Technician bind.** A Technician binds this Netbox during an install; custody first checks the binding CSP
is the Netbox's current custodian — a mismatch rejects the bind outright (no connection recorded, nothing
cancelled, so a cross-CSP reinstall of a recovering Netbox reverses nothing). Otherwise custody records the
connection, cancels the pickup via a rescue signal if one was awaiting recovery, and itself stays awaiting
recovery until the install completes and moves to deployed (`implemented`).

**D. Supersede.** A new recovery for the same Netbox on a different connection arrives while an older task is
still active; the old task is cancelled with the same `RESCUED` reason, and a new one opens (`implemented`).

## 3. Experience

### Customer
- **Cancel.** The dialog asks only whether to cancel the Netbox return, saying nothing about the plan being active. On any HTTP success the app
  hides the row and returns to chat, even when the body says it failed. A customer with an expired plan is
  told it is cancelled while the pickup, the order and the CSP's visit all continue (`implemented`,
  ISS-NBREC-73, ISS-NBREC-74). What the cancel messages say is `UNKNOWN` (unreadable workflow rows).
- **The recharge offer depends on plan and Netbox state.** Deeplinks allow recharge throughout a raised
  return, but the chat banner only turns to "नेट रुका हुआ है" (net inactive) with "रिचार्ज करें" (recharge) once
  the plan has expired or the Netbox is detached; while attached with an unexpired plan, a raised return shows
  the live "चालू है" banner instead, with no recharge button and no warning. A detached Netbox awaiting a UPI
  ID counts as detached too, so recharge is offered there the same way (`implemented`). Nothing tells the
  customer that a recharge at that point closes the order and forfeits a refund already owed; no message is
  sent when the order closes (`implemented`, ISS-NBREC-26).
- **What they believe vs the system.** A customer who paid may still get a CSP visit if the recharge never
  reached the CSP platform (ISS-NBREC-180); one whose Netbox stays attached sees the renewable grace status
  indefinitely (ISS-NBREC-147); a detached Netbox with no order, or a closed one, can show as finished and
  block recharge (ISS-NBREC-88).

### CSP (and Admins)
- No push is sent when a pickup is cancelled by a rescue, bind or supersede; the cancel marks the task seen
  and not actionable, so no "new" marker appears (`implemented`).
- The detail screen shows "pickup cancelled" for every
  cancelled task, so the CSP cannot tell a rescue from a report-unable. The data exists; the display layers
  merge it: TAS already sends a distinct display template for each (`implemented`), the gateway renders only
  the report-unable and completed ones, passing others through unchanged, and the app shows one banner for
  every cancelled state.
- A reversed ₹200 is silent: the liability-reversal route has no push; only a CSP custody scan of a lost
  Netbox pushes (stage 6).
- **Mid-visit rescue.** If the CSP scans after a rescue has landed, the app returns Home silently, leaving the
  CSP holding a Netbox custody records as deployed at the customer, with no in-app action to record it.

### Technician
- A cancelled pickup opens with no button and no banner; a Technician binding a Netbox awaiting recovery is
  the cause and sees nothing about it.

### Wiom Ops and Wiom CX teams
- In readable code no Wiom Hub action can cancel or rescue a CSP-side recovery: only the customer app reaches
  the cancel (`implemented`). Connection Lifecycle's cancel action is labelled staff-facing ("admin"), so a
  staff-cancel entry point exists, unused (`implemented`). The Wiom CX team sees only the legacy record, which
  it can reopen in Kapture; that reverses no customer-side step, custody or TAS, and NBREC has no reopen
  (`implemented`; legacy task side's response UNKNOWN, ISS-NBREC-76). A reversal ending in manual review moves
  no money until someone acts, and that role is `UNKNOWN`.

## 4. Mechanics and parameters

- **Rescue eligibility** is held by Connection Lifecycle: pending deactivation, stored reason in the eligible
  set, and (recharge route only) a prior CAEO state that is not closed; the cancel route fakes that gate
  (§2B3). Every customer-side start stores `USER_DEACTIVATION_REQUEST`, R15 included, so every one passes this
  gate — clearing it does not reverse it. The customer cancel, the only entry point, only reaches Connection
  Lifecycle with the plan active and an open legacy pickup record; R15 fires well after plan end, so it takes
  the plan-inactive branch and cancels nothing. Exit-originated recoveries never pass the reason gate
  (ISS-NBREC-81). **There is no time limit.**
- **Target state:** `ACTIVE` only with an open recharge window, otherwise `PAUSED` (ISS-NBREC-108). The window
  comes from the Renewal Validator, falling back to a local copy whenever the Validator reports none open, not
  only when the call fails — so a stale local window can still win. A cancel uses the same rule and can also
  land paused.
- **Restore (custody)** is one shared step for the rescue and recharge routes: accepts awaiting recovery, lost
  or written off; an `IDLE` (already recovered) Netbox is not restorable (ISS-NBREC-07).
- **CSP match.** Errors on the rescue route; skipped silently on the recharge route — either way the Netbox
  stays lost and the charge stays in place (ISS-NBREC-54).
- **Money.** No ₹50 is paid on a rescue: a pending due is cancelled, a collected Path B due goes to the CSP
  Security Deposit, an unknown source to manual review. A written-off reversal moves no money (ISS-NBREC-123);
  a reinstall from lost requests a reversal, one from written off does not.
- **Customer SD order:** closed on any recharge, whatever its status, and on an active-plan cancel.

| Parameter | Default | Who can change it | Effect |
|---|---|---|---|
| Rescue-eligible reasons | `USER_DEACTIVATION_REQUEST`, `PAUSE_DURATION_EXCEEDED` (hard-coded) | Engineering | Which pending deactivations a recharge or cancel can reverse |
| Chat cancel app gate `version-gates.cancel-netbox-pickup-flow` | 3094 (code default); prod `UNKNOWN` | Config | Older apps get a fallback chat intent instead of the cancel |
| Recovery window `recovery-max-window-seconds` | No fallback; local 30 days; prod `UNKNOWN` | Parameter Store | How long after the Netbox enters recovery the loss sweep can still mark it lost — unaffected by a later Technician bind (ISS-NBREC-06) |
| Retry on a CRV outage | Message-binder defaults, `UNKNOWN` | Config | Only an outage retries; rejections are dropped |

## 5. Deliberate or accidental

| Behaviour | Intent | Code signal |
|---|---|---|
| Recharge route ignores a CSP mismatch | deliberate | Comment: fires platform-wide on every recharge, must never throw |
| Rescue route errors on a CSP mismatch | deliberate | Explicit guard |
| `ACTIVE` vs `PAUSED` by recharge window | deliberate | Comment: a future window goes active to avoid a "paused with a live window" deadlock; paused keeps earlier behaviour |
| No time limit on rescue | deliberate | Expiry guard commented out, noting an eligible connection stays rescuable regardless of time |
| Restore reverses loss liability, written-off included | deliberate | Comment records an owner ruling |
| Written-off reversal moves nothing downstream | accidental | Same comment records it as a known gap |
| Reinstall from written off requests no reversal | deliberate | Comment calls it a separate, unimplemented change |
| Technician bind cancels the pickup, money untouched | deliberate | Comment: stops the pickup chasing a Netbox a Technician already holds |
| Bind leaves the loss clock running | intent unknown | Bind's comment: custody stays untouched until install completion finalises it; nothing calls the clock a gap |
| Supersede reuses the rescue reason | deliberate | Comment: reuses the rescue terminal path; the task looks like a rescue, only the cancellation event's causation differs |
| Active-plan cancel closes the order, no refund | deliberate | Comment: the Netbox was never collected |
| Plan-inactive cancel unwinds nothing | accidental | Comment assumes nothing is open, but the endpoint's precondition is an open legacy record |
| Plan check treats a lookup error as "inactive" | deliberate | Documented in a comment; feeds ISS-NBREC-73 |
| Cancel failure is shown as success | accidental | Server reports failure in the body; app reads only the HTTP status |
| Recharge closes the order in any status | intent unknown | The comment describes an unconditional close; the missing status filter is unflagged |
| Bridge drops CRV rejections | deliberate (drop); intent unknown (no dead-letter) | Explicit catch logs "skipping retry" |
| CRV picks the newest connection in any state | intent unknown | No comment |
| Customer status treats a Netbox-lookup error as attached | deliberate | Comment: flipping to detached on network blips would push customers into the refund flow |

## 6. Exceptions and failure

**Silent non-reversals** (`implemented`). In each case the customer believes the return is off, or back on:
- CRV rejects the recharge (no connection, missing fields) and the bridge drops it with only a warning log; or
  the customer has a newer connection, so the recharge lands there instead.
- The rescue intent is never raised: CAEO has no record for the connection, the record is stale or closed, or
  it was never marked pending deactivation; or the stored reason is not eligible (exit-originated).
- CSP mismatch (ISS-NBREC-54); a plan-inactive cancel or a plan lookup error (ISS-NBREC-73); or a cancel for a
  customer with no pending-deactivation connection, or more than one, refused while the app still shows
  success (ISS-NBREC-74).

**Conflicting updates between records**
- **Rescue vs scan.** The task is cancelled and custody says deployed, but the Netbox is in the CSP's hands;
  nothing reconciles them (`implemented`).
- **Rescue after recovery (Netbox idle).** Custody does not move; the connection revives with no Netbox
  bound, and a later warehouse return of it force-deactivates the live connection (ISS-NBREC-07).
- **Recharge after collection, before UPI.** The order is closed, the refund is forfeited, and the UPI ID can
  no longer be submitted (ISS-NBREC-26).
- **Technician bind.** The pickup is cancelled, but custody stays awaiting recovery, so a loss sweep before
  install completion still marks the Netbox lost and charges the CSP ₹200 while its Technician holds it
  (ISS-NBREC-06; ISS-NBREC-01 for whether the sweep runs). The customer's old connection, order and legacy
  record stay open (`inferred`).
- **Photo verification in flight.** Closed tasks accept no transition (the task's state machine gives
  closed states no triggers, and writes to them are refused), so a later verdict or Wiom Hub approval on a
  rescued task is refused, and a completed task never becomes cancelled (`implemented`).

**Abuse openings**
- A recharge or cancel restores a lost Netbox and reverses the CSP's ₹200 from the connection record alone;
  nothing checks the Netbox is physically at the home (`inferred`).
- No cap on raise-then-cancel cycles was found; each one creates and cancels a CSP pickup (`inferred`).

**Who handles what the system cannot resolve today**
- **Dropped recharges:** nobody; the only trace is a warning log.
- **A rescued Netbox held by the CSP:** nobody; there is no in-app path.
- **Forfeited refunds:** nobody is told.
- **Manual-review reversals:** role `UNKNOWN`.
- **A failed cancel:** the customer, once noticed.

## 7. Work and cost today

- **Customer:** may lose a refund owed by recharging; may repeat a cancel that only looked successful.
- **CSP:** visits wasted on pickups rescued with no push; ₹200 held until a silent reversal, or kept on a
  mismatch; ₹200 risk after a Technician bind.
- **Wiom Ops team:** manual-review dues; no tool to cancel or rescue CSP-side; reconciling the legacy record
  with the CSP-platform chain by hand (ISS-NBREC-75).

| Truth a change here would touch | Owner |
|---|---|
| Connection state, stored reason, pause count | Connection Lifecycle OS |
| Recharge window | Renewal Validator |
| Rescue intent (its own copy of the connection state) | CAEO |
| Recharge hand-off into the CSP platform | Platform bridge, then CRV |
| Netbox custody, binding, exposure, liability request | Asset Custody OS |
| Dues and reversals | Payment Settlement OS |
| Pickup task and its cancel reason | TAS |
| Customer SD order | Customer deposit service |
| Plan, the cancel endpoint, customer status | Customer backend |
| Legacy pickup record | Legacy ticket service |

## 8. Upstream and downstream

- **Fed by:** stage 1, which stores the reason deciding cancellability and starts exit recoveries that cannot
  be reversed; stages 2–4 supply the open task and field work in flight; stage 3's report-unable and the loss
  sweep (stage 6) produce the lost Netboxes a rescue reverses; stage 8's idle Netbox makes a rescue a no-op.
- **Why the step exists** (`inferred`): to stop a pickup when the customer comes back, and to undo a CSP
  charge that no longer applies.
- **Feeds:** stage 6 (reversals; the written-off gap); stage 7 (order closed, refund forfeited); stage 8 (a
  revived connection closed by a later warehouse return; exposure changes device-ordering room). A paused
  landing also delays every consumer waiting on activation (ISS-NBREC-108).

## 9. Issues here

- **ISS-NBREC-06:** a Technician bind cancels the pickup but leaves the 30-day loss clock running.
- **ISS-NBREC-07:** recovered connections stay pending deactivation, and a later recharge revives them.
- **ISS-NBREC-26:** a recharge cancels a refund that is already owed.
- **ISS-NBREC-54:** a CSP mismatch on rescue or recharge leaves the Netbox lost and the charge in place.
- **ISS-NBREC-73:** a plan-inactive cancel says "cancelled" and cancels nothing.
- **ISS-NBREC-74:** every cancel failure is answered as success, which the app takes at face value.
- **ISS-NBREC-88:** an unpaid customer can be shown as finished and blocked from recharging.
- **ISS-NBREC-108:** a rescue lands paused when no recharge window is open.
- **ISS-NBREC-147:** customer status stays grace forever while the Netbox is attached.
- **ISS-NBREC-180:** a paid recharge can be dropped or misrouted before it can rescue the pickup.

Related: ISS-NBREC-01, ISS-NBREC-75, ISS-NBREC-81, ISS-NBREC-123.

## 10. Known vs assumed

- **`implemented`:** the four reversal paths, the CSP-match asymmetry, the window rule, the shared restore
  step, the silent cancel failures, the recharge close in any status, the unused staff cancel.
- **`inferred`:** the bind leaves customer-side records open; there is no physical check behind a restore;
  raise-cancel cycles are uncapped.
- **Open questions**
  - How often recharges are dropped by CRV, or land on a newer connection (data).
  - Whether the loss sweep runs in production (ISS-NBREC-01).
  - Whether the recharge window is usually open by the time a rescue processes (data: rescues landing paused).
  - Whether the customer has internet while the connection is still pending deactivation after a dropped
    recharge (`UNKNOWN`).
  - Cancel message copy (`UNKNOWN`).
  - Who works manual-review reversals (`UNKNOWN`).
