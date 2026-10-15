# Netbox Recovery · Lifecycles

**Status:** DRAFT · **As of:** 2026-10-14 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The back-end view: each entity this workflow moves, each stored status field on it, its states (exactly as the
code stores them) and its transitions. Actions are in [01-actions.md](01-actions.md); steps join the two in time.

## Netbox

### Netbox custody · Asset Custody OS

The main lifecycle. One record per Netbox, holding the custody state, the recorded holder (a CSP), the last
connection and the recovery start.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING_CSP_RECEIPT | Dispatched from the warehouse, not yet received by the CSP | No | reached in other workflows |
| CUSTODIED | Received by the CSP, never installed | No | 5, 8 |
| DEPLOYED | Installed on a connection | No | 1, 5 |
| IDLE | In the CSP's stock, not installed | No | 3, 4, 6, 8 |
| CUSTOMER_RECOVERY_PENDING | Still at the customer's home after a deactivation started | No | 1 to 6, 8 |
| RETRIEVAL_PENDING | Going back to the warehouse (hand-back) | No | 3, 8 |
| RECOVERY_HOLD | A lost Netbox found late, waiting for hand-over; nothing calls the move here | No | reached in other workflows |
| RETURNED | Back in the warehouse; ends the custody episode | Yes | 8 |
| DAMAGED | Classed damaged on return; no readable caller makes the move, though a full pricing chain sits behind it. Only a warehouse return moves it on | No | reached in other workflows |
| LOST | Declared lost; its loss reason picks Path A or Path B | No | 2, 3, 5, 6, 8 |
| WRITTEN_OFF | Written off | No | 2, 5, 6, 8 |
| WIOM_INVENTORY | Parked with Wiom between custody episodes; exists only inside a re-dispatch | No | reached in other workflows |
| REASSIGNED | Passing from one CSP to another on a reallocation; no code sends the reallocation | No | reached in other workflows |

```mermaid
stateDiagram-v2
  DEPLOYED --> CUSTOMER_RECOVERY_PENDING : deactivation started
  LOST --> CUSTOMER_RECOVERY_PENDING : Blocked pickup correction
  WRITTEN_OFF --> CUSTOMER_RECOVERY_PENDING : Blocked pickup correction
  CUSTOMER_RECOVERY_PENDING --> IDLE : recovery confirmed or custody scan
  CUSTOMER_RECOVERY_PENDING --> LOST : report unable or loss sweep
  CUSTOMER_RECOVERY_PENDING --> DEPLOYED : rescue or install
  LOST --> DEPLOYED : rescue or install
  WRITTEN_OFF --> DEPLOYED : rescue or install
  CUSTOMER_RECOVERY_PENDING --> RETRIEVAL_PENDING : accept a self-drop
  LOST --> IDLE : custody scan or self-revert
  WRITTEN_OFF --> IDLE : custody scan
  IDLE --> RETRIEVAL_PENDING : return, cap recall or exit
  RETRIEVAL_PENDING --> IDLE : CSP cancels its return
  RETRIEVAL_PENDING --> LOST : hand-back sweep
  RETRIEVAL_PENDING --> WRITTEN_OFF : write-off sweep or exit completed
  RETRIEVAL_PENDING --> RETURNED : warehouse return
  RETRIEVAL_PENDING --> DAMAGED : classification, no caller
  IDLE --> DEPLOYED : install
  CUSTOMER_RECOVERY_PENDING --> RETURNED : warehouse return
  CUSTODIED --> RETRIEVAL_PENDING : return, cap recall or exit
  RETRIEVAL_PENDING --> CUSTODIED : CSP cancels its return
  CUSTODIED --> DEPLOYED : install
  DEPLOYED --> RETRIEVAL_PENDING : exit retrieval or swap committed (old Netbox)
  IDLE --> DEPLOYED : swap committed (new Netbox)
  CUSTODIED --> DEPLOYED : swap committed (new Netbox)
  DEPLOYED --> DEPLOYED : install elsewhere
  IDLE --> LOST : mark lost (Wiom Ops or CSP)
  CUSTODIED --> LOST : mark lost (Wiom Ops or CSP)
  LOST --> CUSTODIED : custody scan or self-revert
  LOST --> RETURNED : warehouse return
  WRITTEN_OFF --> RETURNED : warehouse return
  IDLE --> RETURNED : warehouse return
  DEPLOYED --> RETURNED : warehouse return
  CUSTODIED --> RETURNED : warehouse return
  DAMAGED --> RETURNED : warehouse return
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| DEPLOYED → CUSTOMER_RECOVERY_PENDING | Connection Lifecycle OS's *deactivation started*, after Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION | Asset Custody OS | The Netbox custody links to that connection, which after a Wiom Hub swap is the removed Netbox (ISS-SERVICE-65 (Critical, service-task-to-resolution)). Asset Custody OS fails any Netbox swap in flight first, with no remote reversal, so it names the removed Netbox (ISS-SERVICE-42 (Critical)) | Pickup task: (new) → PENDING_PICKUP, for the connection's CSP, never compared with the holder; stamps the non-recovery value (a deploy setting with no `code default`) and the recovery start; asks for a loss timer | 1 |
| LOST, WRITTEN_OFF → CUSTOMER_RECOVERY_PENDING | Wiom Hub: confirm a Blocked pickup correction | Asset Custody OS | Connection: PENDING_DEACTIVATION, no open pickup task, the same customer and the same CSP | Pickup task: (new) → PENDING_PICKUP; a fresh recovery start and ₹200 value; no loss timer of its own; no reversal of the earlier loss charge | 2 |
| CUSTOMER_RECOVERY_PENDING → IDLE | *Recovery confirmed* from TAS (CSP app or Technician App: scan; Wiom Hub: approve photos), from an internal recovery call, or CSP app: custody scan | Asset Custody OS | Only from CUSTOMER_RECOVERY_PENDING; the holder never changes; the method and CSP come from the caller. A custody scan needs a where-found note and a state token from its own resolve call, and records the method CSP pickup | Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED (TAS first for a scan; on Asset Custody OS's signal for a custody scan); Carry fee: (new) → WITHIN_THRESHOLD for a Netbox ever deployed; Compensation OS decides the recovery payout | 3, 4, 6 |
| CUSTOMER_RECOVERY_PENDING → LOST | CSP app: report unable (via Pickup task: PENDING_PICKUP, IN_PROGRESS → CANCELLED); or the loss sweep at the loss deadline | Asset Custody OS | Loss reason not recovered from customer. Report unable acts only on that cancel reason. The sweep takes every Netbox past the deadline | Compensation OS prices Path B for the recorded holder; Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → FAILED (sweep only); Outstanding Netbox Count falls by one; Asset Custody OS cancels the loss timer; carry fee stops; IDLE is recorded as the state to restore if the Netbox turns up | 2, 3, 6 |
| CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED | Connection Lifecycle OS's *rescued* (after Connection: PENDING_DEACTIVATION → ACTIVE or PAUSED), or a later activation of the same connection | Asset Custody OS | Last connection and CSP both match; a CSP mismatch restores nothing | Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED (reason rescued); from LOST or WRITTEN_OFF, a loss reversal request; Outstanding Netbox Count rises by one from LOST or WRITTEN_OFF | 5 |
| CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED | The install signal of an install on a new connection, at the task completion handshake (happy code; address-to-install) | Asset Custody OS | The install's CSP holds the Netbox. The install's earlier bind, at its connection-info step, moves no state: it links the Netbox to the new connection and, only from CUSTOMER_RECOVERY_PENDING, sends *Netbox rescued* | The bind's *Netbox rescued* moves Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED (reason rescued); the install signal itself tells TAS nothing. From LOST, a loss reversal request; from WRITTEN_OFF, none; Outstanding Netbox Count rises by one from LOST or WRITTEN_OFF | 5 |
| CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → RETRIEVAL_PENDING | CSP app: accept a self-drop | Asset Custody OS | Finds the Netbox by identifier alone; refuses DEPLOYED; passes through IDLE inside one transaction; marks a system return, so no cancel. Also accepted from RETRIEVAL_PENDING | No payout, no reversal; the pickup task stays open; a carry-fee spell opens and closes in the same pass | 3, 8 |
| LOST, WRITTEN_OFF → IDLE | CSP app: custody scan of a lost or written-off Netbox | Asset Custody OS | A where-found note and a live scan session | *Custody reconfirmed*: Payment Settlement OS reverses a due only when the Netbox was LOST (CSP due: PENDING, SETTLED → REVERSED); from WRITTEN_OFF nothing moves. The event carries no connection for a Netbox lost through this workflow (the link was cleared when recovery started), so Connection Lifecycle OS does nothing and the connection stays PENDING_DEACTIVATION, still rescuable. A reversal push | 6 |
| LOST → CUSTODIED | CSP app: custody scan | Asset Custody OS | The recorded earlier state is CUSTODIED: only the CSP's mark as lost and the hand-back sweep record one. Wiom Hub's mark lost records none, so a CUSTODIED Netbox that Wiom Ops marked lost comes back IDLE (ISS-NBREC-265 (Low)) | As above | 6 |
| LOST → IDLE | CSP self-revert, through the CSP gateway's revert route | Asset Custody OS | Restores the recorded earlier state (IDLE after a report unable or the loss sweep), or IDLE when none is recorded, as after Wiom Hub's mark lost. Needs only that no deduction has run yet; no scan, no permission check. The gateway offers it for every LOST Netbox; the current CSP app sends "found it" to the custody scan instead, so no readable app calls it | A *loss reversal request* to Payment Settlement OS; Outstanding Netbox Count rises by one; carry fee opens; no *custody reconfirmed* | 6 |
| IDLE, CUSTODIED → RETRIEVAL_PENDING | CSP app: return this Netbox; the carry-fee cap recall; exit retrieval at CSP exit: S5 | Asset Custody OS | A CSP return records the CSP as starter and the earlier state; a cap recall records a system return. Exit retrieval writes neither (what that allows: Netbox custody: RETRIEVAL_PENDING → IDLE) | Carry fee: WITHIN_THRESHOLD, EXEMPT, PENDING_CADENCE, CARRY_FEE_ACTIVE → PAUSED (CSP return); a recall or exit retrieval closes the spell | 8 |
| DEPLOYED → RETRIEVAL_PENDING | Exit retrieval at CSP exit: S5 | Asset Custody OS | Every Netbox with a legal move; skips CUSTOMER_RECOVERY_PENDING, LOST and WRITTEN_OFF; writes no starter or earlier state, as above | Exit Netbox gate: (new) → PENDING | 8 |
| DEPLOYED → RETRIEVAL_PENDING | A Netbox swap commits, for the old Netbox. The swap's start checks and commit triggers have their home in service-task-to-resolution's Netbox swap lifecycle ([02-lifecycles.md](../service-task-to-resolution/02-lifecycles.md#netbox-swap)) | Asset Custody OS | Starts the hand-back clock; clears the connection, last connection and customer; writes no starter or earlier state, as exit retrieval does | Netbox custody: CUSTODIED, IDLE → DEPLOYED for the new Netbox, in the same transaction. The holder stays the same CSP, so the hand-back sweep (Path A), the write-off sweep and the warehouse return now reach it; a warehouse return of it names no connection and ends none | 8 |
| CUSTODIED, IDLE → DEPLOYED | The same swap commit, for the new Netbox | Asset Custody OS | The swap's own checks: service-task-to-resolution | Takes over the old Netbox's connection and customer, so a later deactivation start sends this Netbox into recovery. Zeroes carry-fee accrual but leaves the Carry fee value in place | 1 |
| RETRIEVAL_PENDING → IDLE | CSP app: cancel the return | Asset Custody OS | Only a CSP-started return; checks the starter type, not which CSP asks. Exit retrieval writes no starter, so a stale CSP starter left by an earlier cancelled return passes, and the exiting CSP can cancel the exit hand-back before the write-off. Restores the recorded earlier state | Carry fee: PAUSED → CARRY_FEE_ACTIVE (or the other value held before the pause) | 8 |
| RETRIEVAL_PENDING → CUSTODIED | CSP app: cancel the return | Asset Custody OS | As above, when the earlier state was CUSTODIED | As above | 8 |
| RETRIEVAL_PENDING → LOST | The hand-back sweep, called by an outside scheduler | Asset Custody OS | Past the hand-back window, read from state and start date alone; loss reason hand-back timeout | Compensation OS prices Path A | 8 |
| RETRIEVAL_PENDING → WRITTEN_OFF | The write-off sweep (no gateway route), or Payment Settlement OS's *exit completed* | Asset Custody OS | Past the write-off window, or every Netbox awaiting hand-back at exit completion | *Liability settled* to Payment Settlement OS, which posts a ₹0 deposit forfeiture | 8 |
| RETRIEVAL_PENDING, CUSTOMER_RECOVERY_PENDING, IDLE, LOST, WRITTEN_OFF, DEPLOYED, CUSTODIED, DAMAGED, PENDING_CSP_RECEIPT, RECOVERY_HOLD, REASSIGNED, WIOM_INVENTORY → RETURNED | Warehouse return: the inventory system's message, through the bridge service | Asset Custody OS | Accepted from every state except RETURNED, including DAMAGED, which no other move leaves; flags anomalies, never rejects; an unknown returner type counts as the CSP | Connection: PENDING_DEACTIVATION → DEACTIVATED; from CUSTOMER_RECOVERY_PENDING, a recovery payout to the holder; Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED; the carry-fee spell closes; writes the custody episode's close record (liability disposition lost for a third-party return) | 8 |
| IDLE, CUSTODIED → DEPLOYED | Install on a new connection | Asset Custody OS | The install's CSP holds the Netbox | Carry fee spell closes | 8 |
| DEPLOYED → DEPLOYED | The install signal for a Netbox already deployed on another connection (address-to-install) | Asset Custody OS | The install's CSP holds the Netbox. The bind refuses DEPLOYED, so the record takes the new connection and customer but keeps its current-connection link to the first connection | The first connection does not end. A deactivation start on the first connection still sends this Netbox into recovery; one on the second finds no Netbox and starts no pickup task | 1 |
| IDLE, CUSTODIED, RETRIEVAL_PENDING, CUSTOMER_RECOVERY_PENDING → LOST | Wiom Hub: mark lost | Asset Custody OS | The state is in the mark-lost states (set at deployment, no code default); a fresh quote | Loss reason Wiom Ops loss; Compensation OS prices Path A; TAS ignores it, so an open pickup task stays open; the carry-fee value is left in place, not closed | 6 |
| IDLE, CUSTODIED, RETRIEVAL_PENDING, CUSTOMER_RECOVERY_PENDING → LOST | CSP app: mark as lost | Asset Custody OS | The app offers it on IDLE, CUSTODIED and RETRIEVAL_PENDING; the route also accepts CUSTOMER_RECOVERY_PENDING | Loss reason CSP custody loss; Compensation OS prices Path A on the declaring CSP; TAS ignores it, so an open pickup task stays open; carry fee closes; Outstanding Netbox Count falls by one | 6, 8 |
| RETRIEVAL_PENDING → DAMAGED | Condition classification on Asset Custody OS's classify route | Asset Custody OS | No readable caller; the route's named-permission check passes any token | Compensation OS prices one of three tiers: minor, repairable (capped at the Netbox's remaining value) or non-repairable (the ₹200 non-recovery value, code default). Payment Settlement OS collects it from the wallet, then future payouts, then the Security Deposit | none |
| LOST → RECOVERY_HOLD | Late recovery | Asset Custody OS | Nothing calls it | — | none |
| RECOVERY_HOLD → RETURNED | Late hand-over | Asset Custody OS | Nothing calls it | — | none |
| DEPLOYED → REASSIGNED | Reallocation | Asset Custody OS | No code sends the reallocation; needs a deactivated connection; never from CUSTOMER_RECOVERY_PENDING | — | none |
| REASSIGNED → CUSTODIED | Reallocation, same handler | Asset Custody OS | As above | The holder becomes the new CSP | none |

### Carry fee · Asset Custody OS

A second status field on the custody record: whether a Netbox held in stock costs the CSP. An empty value means
no carry fee is tracked. Asset Custody OS's daily carry-fee run picks Netboxes by custody state alone (IDLE and
ever deployed, or CUSTODIED while the custodied carry-fee switch is on) and never checks where a Netbox is. After a
Wiom Hub swap puts a Netbox from the CSP's stock into a home, custody still reads it IDLE or CUSTODIED, so the run
charges the CSP for it and the cap recalls it (ISS-SERVICE-65 (Critical, service-task-to-resolution)).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| WITHIN_THRESHOLD | Inside the Carry Fee Idle Days Threshold after arriving in stock | No | 8 |
| EXEMPT | Inside the CSP's free allowance; never charged | No | 8 |
| PENDING_CADENCE | Carry Fee Idle Days Threshold passed, or the Netbox left the free allowance; charging starts on a set charge date | No | 8 |
| CARRY_FEE_ACTIVE | Charged every day: each daily carry-fee run adds one unit per day since the last charge | No | 8 |
| HARD_CAP_REACHED | The cap is reached; the Netbox is recalled. Stored only after a paused return reaches the cap: a cap recall from stock clears the value in the same pass | Yes | 8 |
| PAUSED | Frozen during a CSP-started return | No | 8 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → WITHIN_THRESHOLD | Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE, or any other arrival in stock | Asset Custody OS | An IDLE Netbox was ever deployed. A CUSTODIED Netbox opens in the daily carry-fee run, only while the custodied carry-fee switch is on | Starts the Carry Fee Idle Days Threshold clock | 3, 8 |
| WITHIN_THRESHOLD → EXEMPT | Daily carry-fee run | Asset Custody OS | Carry Fee Idle Days Threshold passed, with a free slot in the CSP's allowance | — | 8 |
| WITHIN_THRESHOLD, EXEMPT → PENDING_CADENCE | Daily carry-fee run | Asset Custody OS | Carry Fee Idle Days Threshold passed with no free slot; displaced from the free allowance by a newer arrival; or past the age limit | Sets the charge date: the next one on or after today, or strictly after today for a displaced Netbox | 8 |
| PENDING_CADENCE → CARRY_FEE_ACTIVE | The first daily carry-fee run on or after the Netbox's charge date | Asset Custody OS | Netbox custody: IDLE (ever deployed), or CUSTODIED while the custodied carry-fee switch is on. Nothing checks that the Netbox is in the CSP's hands (ISS-SERVICE-65 (Critical, service-task-to-resolution)) | The same run charges the first unit | 8 |
| CARRY_FEE_ACTIVE → HARD_CAP_REACHED | Daily carry-fee run | Asset Custody OS | This charge reaches the cap | Netbox custody: IDLE, CUSTODIED → RETRIEVAL_PENDING (cap recall, a system return), which clears the Carry fee value in the same pass. The recall can name a Netbox at a home after a Wiom Hub swap (ISS-SERVICE-65 (Critical, service-task-to-resolution)) | 8 |
| WITHIN_THRESHOLD, EXEMPT, PENDING_CADENCE, CARRY_FEE_ACTIVE → PAUSED | CSP app: return this Netbox | Asset Custody OS | A CSP-started return | — | 8 |
| PAUSED → WITHIN_THRESHOLD | CSP app: cancel the return | Asset Custody OS | Restores the value held before the pause | — | 8 |
| PAUSED → EXEMPT | CSP app: cancel the return | Asset Custody OS | As above | — | 8 |
| PAUSED → PENDING_CADENCE | CSP app: cancel the return | Asset Custody OS | As above | — | 8 |
| PAUSED → CARRY_FEE_ACTIVE | CSP app: cancel the return | Asset Custody OS | As above | — | 8 |
| PAUSED → HARD_CAP_REACHED | Daily carry-fee run | Asset Custody OS | Paused days advance the clock to the cap | Paused CSP returns turn into system returns | 8 |

**Stays in step by:** Asset Custody OS writes it in the same transaction as each custody move. A warehouse return,
an install, an accepted self-drop, exit retrieval, a write-off, the CSP's mark as lost, the hand-back sweep and a
reallocation clear it. A committed Netbox swap does not: it zeroes accrual on the new Netbox but leaves the value,
so when that Netbox next reaches stock, carry fee resumes at the old value with no new Carry Fee Idle Days Threshold. A cap recall from stock clears it too; a paused return that reaches the cap leaves it at HARD_CAP_REACHED. A Wiom Ops mark lost leaves the value on
the LOST record, and a later custody scan back to IDLE resumes it with no new Carry Fee Idle Days Threshold. Its clock runs from the stock
arrival, not from the recovery start.

## Pickup task

### Pickup task · TAS

The main lifecycle: one task per Netbox recovery episode, for the CSP the *Netbox entered recovery* signal names.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING_PICKUP | Open, not yet acknowledged | No | 2, 3, 5 |
| IN_PROGRESS | Acknowledged and being worked; also where a rejected photo review returns | No | 2 to 5 |
| PROOF_SUBMITTED | Defined; TAS passes through it in memory when photos arrive and never stores it | No | 4 |
| VERIFICATION_PENDING | Photos sent; waiting for a verdict | No | 4, 5 |
| COMPLETED | Closed as recovered | Yes | 3, 4, 8 |
| CANCELLED | Closed by report unable, a rescue or a supersede | Yes | 2, 3, 5 |
| FAILED | Closed by the timed loss | Yes | 2, 3, 6 |

```mermaid
stateDiagram-v2
  [*] --> PENDING_PICKUP : Netbox entered recovery
  PENDING_PICKUP --> IN_PROGRESS : acknowledge
  IN_PROGRESS --> VERIFICATION_PENDING : photos sent
  VERIFICATION_PENDING --> IN_PROGRESS : rejected
  PENDING_PICKUP --> CANCELLED : report unable, rescue, supersede
  IN_PROGRESS --> CANCELLED : report unable, rescue, supersede
  VERIFICATION_PENDING --> CANCELLED : rescue, supersede
  PENDING_PICKUP --> COMPLETED : recovery confirmed
  IN_PROGRESS --> COMPLETED : recovery confirmed
  VERIFICATION_PENDING --> COMPLETED : recovery confirmed
  PENDING_PICKUP --> FAILED : timed loss
  IN_PROGRESS --> FAILED : timed loss
  VERIFICATION_PENDING --> FAILED : timed loss
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING_PICKUP | Asset Custody OS's *Netbox entered recovery* | TAS | No open task for the same Netbox and connection (a repeat is dropped). An open task on an older connection is superseded first | Photo check: (new) → NONE; Pickup badge: (new) → NORMAL; a new-pickup push to the Owner, Manager Plus and Manager | 2 |
| PENDING_PICKUP → IN_PROGRESS | CSP app: start or name a member (both acknowledge); Technician App: start | TAS | Only from PENDING_PICKUP; records no acting member | — | 2, 3 |
| IN_PROGRESS → VERIFICATION_PENDING | CSP app or Technician App: send photos | TAS | Attempts below the cap; passes through PROOF_SUBMITTED in memory | Photo check: NONE, REJECTED → PENDING; one attempt counted | 4 |
| VERIFICATION_PENDING → IN_PROGRESS | A rejection from the photo verifier, Wiom Hub: reject, or the verdict timer; after a verifier approval, only a second verifier rejection | TAS | At the cap, TAS also sets the task not actionable by the CSP (the final rejection) | Photo check: PENDING → REJECTED, or APPROVED → REJECTED (verifier only) | 4 |
| PENDING_PICKUP, IN_PROGRESS → CANCELLED | CSP app: report unable | TAS | Cancel reason CSP reported unable; refused under VERIFICATION_PENDING. Nothing in the Technician App opens its report-unable dialog (ISS-NBREC-261 (Medium)) | Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST | 2, 3 |
| PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED | CSP app or Technician App: scan (recovery confirmation); Wiom Hub: approve photos; Asset Custody OS's *recovery confirmed* (custody scan) or warehouse return | TAS | The order depends on the route. Scan and Wiom Hub approval: the request's CSP equals the task's CSP and the Netbox matches; proof optional; TAS completes and emits first, and Asset Custody OS moves custody after. Custody scan and warehouse return: Asset Custody OS moves custody first, then TAS completes the open task for that Netbox on its signal, with no CSP check | Photo check: NONE, PENDING, REJECTED → APPROVED (scan and approval); Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE after a scan or approval, if the Netbox is still CUSTOMER_RECOVERY_PENDING (a custody scan or a warehouse return has already moved it). On every one of these moves TAS emits the customer-addressed recovery event, with the customer id when its lookup finds one; the customer backend's picked route would run the refund release on it, if the routing registry lists that route (UNKNOWN; [step 7](steps/07-customer-refund.md), ISS-NBREC-27 (Critical)) | 3, 4, 7, 8 |
| PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED | Asset Custody OS's *Netbox rescued* (sent on a rescue, on a later activation of the connection, and when an install binds a Netbox in CUSTOMER_RECOVERY_PENDING), or a supersede | TAS | Cancel reason rescued, for all of them | — | 5 |
| PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED | Asset Custody OS moves the Netbox to RETRIEVAL_PENDING with the retrieval reason exit during recovery | TAS | Cancel reason exit escalation. Nothing sends it: Asset Custody OS's custody change event has no retrieval-reason field, and its state rules have no move from CUSTOMER_RECOVERY_PENDING to RETRIEVAL_PENDING ([step 8](steps/08-after-recovery.md), ISS-NBREC-37 (High)) | — | 8 |
| PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → FAILED | Asset Custody OS moves the Netbox to LOST with loss reason not recovered from customer | TAS | TAS ignores any other loss reason, and every other custody move except RETURNED | — | 2, 6 |

### Photo check · TAS

A second status field on the task: the photo verdict.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NONE | No photos sent | No | 2, 3 |
| PENDING | Photos waiting for a verdict | No | 4 |
| APPROVED | Approved, by the verifier (advisory), Wiom Ops, or a completed scan | No | 3, 4 |
| REJECTED | Rejected | No | 4 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → NONE | The task opens | TAS | — | — | 2 |
| NONE, REJECTED → PENDING | CSP app or Technician App: send photos | TAS | As for Pickup task: IN_PROGRESS → VERIFICATION_PENDING | — | 4 |
| PENDING → APPROVED | The photo verifier approves | TAS | Advisory only: it cancels the verdict timer, and the task stays VERIFICATION_PENDING | — | 4 |
| NONE, PENDING, REJECTED → APPROVED | A recovery confirmation or Wiom Hub: approve photos | TAS | — | Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED | 3, 4 |
| PENDING → REJECTED | A rejection from the photo verifier, Wiom Hub: reject, or the verdict timer | TAS | — | Pickup task: VERIFICATION_PENDING → IN_PROGRESS | 4 |
| APPROVED → REJECTED | A later rejection from the photo verifier | TAS | The verifier route checks the task state only, so its rejection after a verifier approval still reopens the task. TAS refuses Wiom Hub's verdict unless Photo check: PENDING, and the approval cancelled the verdict timer, so neither can | Pickup task: VERIFICATION_PENDING → IN_PROGRESS | 4 |

**Stays in step by:** TAS writes both fields in the same transactions. They disagree after a verifier approval:
Photo check: APPROVED while Pickup task: VERIFICATION_PENDING.

### Pickup badge · TAS

A third status field on the task: the attention badge. It changes only what the CSP app shows: the task's tint,
and whether the Unified Attention Framework's overdue banner counts the pickup (step 2).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NORMAL | No badge | No | 2 |
| URGENT | Past the urgent threshold | No | 2 |
| OVERDUE | Past the overdue threshold | No | 2 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → NORMAL | The task opens | TAS | — | — | 2 |
| NORMAL → URGENT | The urgent timer | TAS | Timers arm only while TAS's scheduler flag is on (off by code default); counted from task creation | — | 2 |
| NORMAL, URGENT → OVERDUE | The overdue timer | TAS | As above | — | 2 |

**Stays in step by:** timers set at task creation, never reset; a closed task suppresses them. With the scheduler
flag off, its code default, the badge stays NORMAL while the deadline passes.

## Connection

### Connection · Connection Lifecycle OS

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | Booked; not yet accepted by a CSP | No | reached in other workflows (an exit or a warehouse return can end it) |
| PENDING_INSTALL | A CSP accepted; not yet installed | No | reached in other workflows (an exit or a warehouse return can end it) |
| ACTIVE | Serving the customer | No | 1, 5 |
| PAUSED | Held, for example with no ISP renewal window open | No | 1, 5 |
| PENDING_DEACTIVATION | A deactivation has started; stays here until a warehouse return or a rescue | No | 1, 5, 8 |
| DEACTIVATED | Ended | Yes | 6, 8 |

```mermaid
stateDiagram-v2
  ACTIVE --> PENDING_DEACTIVATION : customer or CSP-wide deactivation
  PAUSED --> PENDING_DEACTIVATION : customer or CSP-wide deactivation
  REQUESTED --> PENDING_DEACTIVATION : CSP-wide deactivation
  PENDING_INSTALL --> PENDING_DEACTIVATION : CSP-wide deactivation
  PENDING_DEACTIVATION --> ACTIVE : rescue, window open
  PENDING_DEACTIVATION --> PAUSED : rescue, no window
  PENDING_DEACTIVATION --> DEACTIVATED : Netbox returned
  PAUSED --> PENDING_DEACTIVATION : pause exceeded, never sent
  ACTIVE --> DEACTIVATED : Netbox returned or custody reconfirmed
  PAUSED --> DEACTIVATED : Netbox returned or custody reconfirmed
  PENDING_INSTALL --> DEACTIVATED : Netbox returned or custody reconfirmed
  REQUESTED --> DEACTIVATED : Netbox returned or custody reconfirmed
  PENDING_DEACTIVATION --> DEACTIVATED : custody reconfirmed naming it
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| ACTIVE, PAUSED → PENDING_DEACTIVATION | The customer backend's deactivation request (return request, a lapse check, the legacy pickup-created message) | Connection Lifecycle OS | Exactly one ACTIVE or PAUSED connection for the customer; stores the reason customer request for every such start | Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING | 1 |
| REQUESTED, PENDING_INSTALL, ACTIVE, PAUSED → PENDING_DEACTIVATION | Exit OS's CSP-wide deactivation: at an integrity exit start; or at the reallocation timeout, which Exit OS arms only when an environment sets its timeout (`code default` empty, so on the main path a voluntary or system-viability exit sends none and its customers keep service until exit retrieval at CSP exit: S5) | Connection Lifecycle OS | Every such connection of the CSP; stores Exit OS's reason | Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING, per connection with a deployed Netbox | 1 |
| PENDING_DEACTIVATION → ACTIVE | Customer Access Entitlement OS's *rescue intent* after a recharge; or the customer backend's staff cancel after a customer cancel | Connection Lifecycle OS | The rescue gate: a rescue-eligible stored reason and a prior customer-access state that is present and not CLOSED. The staff cancel needs exactly one PENDING_DEACTIVATION connection for the customer, stored as a customer request, and makes up the prior state. An ISP renewal window in the future lands ACTIVE; otherwise PAUSED | Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED (when it matches); Capacity Coverage OS counts the connection again | 5 |
| PENDING_DEACTIVATION → PAUSED | The same rescue | Connection Lifecycle OS | The ISP renewal window is past or unknown; resets a pause clock that no timer reads | As above; Customer access: CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY | 5 |
| PENDING_DEACTIVATION → DEACTIVATED | Asset Custody OS's *Netbox returned* (warehouse return) | Connection Lifecycle OS | The Netbox's current or last connection. For this workflow's Netboxes a custody scan does not do this: see Netbox custody: LOST, WRITTEN_OFF → IDLE. The deactivation-complete event that would also do this has no sender | *Connection deactivated*: Customer access moves to CLOSED; Support Resolution OS ends every open service task on the connection as unresolvable, each a long-open breach against the CSP in Quality OS (ISS-SERVICE-66 (Critical, service-task-to-resolution)) | 8 |
| PAUSED → PENDING_DEACTIVATION | A pause-exceeded event | Connection Lifecycle OS | Stores the reason pause exceeded; nothing readable sends the event (the pause timer is removed in code) | Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING | none |
| ACTIVE, PAUSED, PENDING_INSTALL → DEACTIVATED | Asset Custody OS's *Netbox returned* | Connection Lifecycle OS | Passes through PENDING_DEACTIVATION in one step; nothing tells the customer | *Connection deactivated*, with the same effects as from PENDING_DEACTIVATION | 8 |
| REQUESTED → DEACTIVATED | Asset Custody OS's *Netbox returned* | Connection Lifecycle OS | Moves straight to DEACTIVATED | As above | none |
| REQUESTED, PENDING_INSTALL, ACTIVE, PAUSED, PENDING_DEACTIVATION → DEACTIVATED | Asset Custody OS's *custody reconfirmed* (a CSP's custody scan of a LOST or WRITTEN_OFF Netbox) that names a connection | Connection Lifecycle OS | The event names a connection only when the Netbox is linked to one not flagged as ended. Never for a Netbox lost through this workflow: recovery start clears the link. ACTIVE, PAUSED and PENDING_INSTALL pass through PENDING_DEACTIVATION in one step | As above | none |

## Customer security deposit order

### Customer security deposit order · customer profile service

| State | Meaning | End state? | Steps |
|---|---|---|---|
| CREATED | Open, with amounts set; the late fee can step up | No | 1, 5, 7 |
| PROCESSING | Payout asked for | No | 7 |
| FAILED | The payments service reported the payout failed or reversed. A refused or failed payout request writes FAILED and rolls it back, so it never stays (ISS-NBREC-24 (High)) | No | 7 |
| SUCCESSFUL | Paid | No | 7 |
| CLOSED | Closed by a plan activation or a cancel; frees the customer for a new order | No | 5, 7 |
| ROUTER_PICKED_BUT_NO_UPI | Released, but no UPI ID to pay to | No | 7 |

```mermaid
stateDiagram-v2
  [*] --> CREATED : return request or lapse check
  CREATED --> PROCESSING : released with a UPI ID
  CREATED --> ROUTER_PICKED_BUT_NO_UPI : released without one
  ROUTER_PICKED_BUT_NO_UPI --> PROCESSING : UPI ID added
  PROCESSING --> SUCCESSFUL : payout succeeded
  PROCESSING --> FAILED : payout failed
  CREATED --> CLOSED : plan activation or cancel
  PROCESSING --> CLOSED : plan activation
  FAILED --> CLOSED : plan activation
  SUCCESSFUL --> CLOSED : plan activation
  ROUTER_PICKED_BUT_NO_UPI --> CLOSED : plan activation
  CLOSED --> SUCCESSFUL : late payout result
  CLOSED --> FAILED : late payout result
  CREATED --> FAILED : payout result, any status
  SUCCESSFUL --> FAILED : failure result after a success
  ROUTER_PICKED_BUT_NO_UPI --> FAILED : payout result, any status
  FAILED --> PROCESSING : second release, replayed
  SUCCESSFUL --> PROCESSING : re-close after a reopen, replayed
  FAILED --> SUCCESSFUL : payout result, any status
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → CREATED | Customer app: return request; or the customer backend at a lapse check | customer profile service | No order other than CLOSED for the account (else the open one is updated); a non-blank name; a lapse needs a deposit or migrated status | The customer backend raises the pickup first (Legacy pickup record: (new) → OPEN); late-fee step-ups scheduled | 1, 7 |
| CREATED → PROCESSING | The customer backend releases the refund: after Legacy pickup record: OPEN → CLOSED with resolution picked, or when its picked route takes a call (TAS's customer-addressed recovery event, if routed there: UNKNOWN) | customer profile service | A UPI ID on the order, and the payout request accepted. If the payments service refuses it (a refund above ₹500, or of ₹0 or less: ISS-NBREC-23 (High)) or cannot be reached, the customer profile service writes FAILED, then throws, and the transaction rolls back: the order stays CREATED and nothing records the failure (ISS-NBREC-24 (High)) | One payout to the UPI ID, asked of the payments service and keyed on the order | 7 |
| CREATED → ROUTER_PICKED_BUT_NO_UPI | The same release | customer profile service | No UPI ID | A message asking for one | 7 |
| ROUTER_PICKED_BUT_NO_UPI → PROCESSING | Customer app: add a UPI ID | customer profile service | The payout request accepted; a refused or failed request rolls back as above, so the order stays ROUTER_PICKED_BUT_NO_UPI and the rollback drops the new UPI ID (ISS-NBREC-24 (High)) | One payout to the UPI ID | 7 |
| PROCESSING → SUCCESSFUL | The payments service's payout result, relayed by the customer backend | customer profile service | — | A paid message | 7 |
| PROCESSING → FAILED | The same result, failed | customer profile service | — | Nothing tells the customer; nothing retries | 7 |
| FAILED → PROCESSING | A second release (another close with resolution picked, or a picked-route call) | customer profile service | The order is still the account's open one | The payments service replays the stored payout for the same order key: no money moves and no new result arrives, so the order stays PROCESSING | 7 |
| SUCCESSFUL → PROCESSING | A re-close with resolution picked after a Kapture reopen, or a picked-route call after a legacy release | customer profile service | As above | As above: nothing pays and the order stays PROCESSING | 7 |
| CREATED, PROCESSING, FAILED, SUCCESSFUL, ROUTER_PICKED_BUT_NO_UPI → CLOSED | The customer backend after any plan activation (keyed by account), paid or not: a bulk outage-compensation plan closes it too; or after a customer cancel on a running plan | customer profile service | Any status except CLOSED | Closing a SUCCESSFUL order removes the only "already refunded" check | 5, 7 |
| CLOSED → SUCCESSFUL | A payout result arriving after the close | customer profile service | The result handler does not read the status, so a result also overwrites CREATED, FAILED or ROUTER_PICKED_BUT_NO_UPI | — | 7 |
| CREATED, FAILED, ROUTER_PICKED_BUT_NO_UPI → SUCCESSFUL | A payout result for the order, whatever its status | customer profile service | As above | — | 7 |
| CLOSED, CREATED, ROUTER_PICKED_BUT_NO_UPI, SUCCESSFUL → FAILED | A failed payout result for the order, whatever its status | customer profile service | As above. The payments service sends a failure for a failed or reversed payout even when it refused to move its own record off success, so a paid order can turn FAILED (ISS-NBREC-65 (High)) | — | 7 |

## Legacy pickup record

### Legacy pickup record · legacy tickets service

The older pickup record that drives what the customer sees. Its close as picked is one of the customer backend's two
refund-release doors; the other, the picked route, never reads or closes this record ([step 7](steps/07-customer-refund.md)).
Its resolution type (picked, retained, migrated, shifting completed) is a condition on the close, not a state.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| OPEN | Open | No | 1, 5, 7 |
| RESOLVED | Defined; a pickup record passes through it to CLOSED in the same update | No | 7 |
| CLOSED | Closed, with a resolution type | No | 5, 7 |

```mermaid
stateDiagram-v2
  [*] --> OPEN : pickup raised
  OPEN --> CLOSED : picked, retained or replaced
  CLOSED --> OPEN : reopened in Kapture
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → OPEN | The customer backend raises a pickup (return request, lapse check, legacy pickup-created message) | legacy tickets service | One OPEN record per NAS ID under 50 days old; a newer request closes the older one with resolution retained first | — | 1 |
| OPEN → CLOSED | Resolution picked: the legacy task side, or the Wiom CX team in Kapture | legacy tickets service | A pickup record goes through RESOLVED in the same update | The customer backend frees the Netbox in the Netbox remote service, revokes autopay, marks the whole account removed (Customer status: PAID, DUE_ON, OVERDUE, OVERDUE_INTEREST, DISCONNECTED → REMOVED), schedules archival 30 minutes later, and releases the refund (Customer security deposit order: CREATED → PROCESSING or ROUTER_PICKED_BUT_NO_UPI) | 7 |
| OPEN → CLOSED | Resolution retained: a recharge on this NAS ID (including a plan given without payment through the same plan activation, such as a bulk outage-compensation plan, which then runs the same rescue chain), a customer cancel on a running plan (it reuses the legacy record close on recharge), a newer request, or the Wiom CX team in Kapture | legacy tickets service | A recharge closes only the recharged connection's records | Nothing is released | 1, 5, 7 |
| OPEN → CLOSED | A close-all message for a connection (sender UNKNOWN), or the legacy tickets service's admin bulk close, resolution picked | legacy tickets service | Both write picked without the report to the customer backend (the bulk close passes "do not notify") | Nothing is released | 5, 7 |
| CLOSED → OPEN | Wiom CX team reopens in Kapture | legacy tickets service | — | No other record moves | 5 |

### Legacy photo check · slot service

The older photo review of the legacy pickup chain: one row per photo attempt, with front and back photos, the
customer's mobile, the CSP and the attempt count. It never touches TAS or Asset Custody OS.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Photos waiting for a verdict | No | 4 |
| APPROVED | Approved on Wiom Hub's older Pickup Tickets screen | Yes | 4, 7 |
| REJECTED | Rejected there | Yes | 4 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING | A new photo attempt sent to the slot service | slot service | No readable app sends one, so whether rows still arrive is UNKNOWN | — | 4 |
| PENDING → APPROVED | Wiom Hub: approve on the Pickup Tickets screen | slot service | Only from PENDING; no approver recorded | Sends the verdict to the legacy task service first. What that service does next is UNKNOWN (its code is not in the snapshot); if it reports the Netbox recovered, Legacy pickup record: OPEN → CLOSED with resolution picked follows, with the refund release and account removal. No pickup task or custody state moves | 4, 7 |
| PENDING → REJECTED | Wiom Hub: reject on the Pickup Tickets screen | slot service | Only from PENDING | Sends the verdict to the legacy task service, with a force-close at the attempt cap (2, code default) | 4 |

**Stays in step by:** nothing. It never follows Pickup task, Photo check or Netbox custody, so it can read APPROVED
while the pickup task stays open. A Kapture resolution removes the legacy task but leaves this row PENDING and still
approvable.

## CSP due

### CSP due · Payment Settlement OS

One loss charge to collect from a CSP. A text field; these are the values the code writes, plus one it documents.
Whether a due is dated for collection depends on the CSP's go-live date: a condition, not a state.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Open, not yet collected | No | 6 |
| DISPUTED_PENDING_REVIEW | Documented in code; nothing writes it | No | none |
| MANUAL_REVIEW_REQUIRED | Parked for the Wiom Finance team; no code moves it on | Yes | 6 |
| SETTLED | Collected | No | 6 |
| REVERSED | Cancelled or refunded | Yes | 5, 6 |
| NOT_COLLECTABLE | Created before the CSP's go-live date | Yes | 6 |

```mermaid
stateDiagram-v2
  [*] --> PENDING : loss charge
  [*] --> NOT_COLLECTABLE : created before go-live
  PENDING --> NOT_COLLECTABLE : collection run finds it before go-live
  PENDING --> SETTLED : collection run
  PENDING --> REVERSED : reversal, nothing collected
  SETTLED --> REVERSED : reversal, refunded
  PENDING --> MANUAL_REVIEW_REQUIRED : reversal, unknown source
  SETTLED --> MANUAL_REVIEW_REQUIRED : reversal, unknown source
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING | Compensation OS's Path A or Path B loss charge | Payment Settlement OS | Dated to the first collection date after its cool-off; undated while the CSP has no go-live date | — | 6 |
| (new) → NOT_COLLECTABLE | The same charge | Payment Settlement OS | Created before the CSP's go-live date | — | 6 |
| PENDING → NOT_COLLECTABLE | A collection run | Payment Settlement OS | Created before a go-live date set since | — | 6 |
| PENDING → SETTLED | A collection run on a collection date | Payment Settlement OS | Only the run settles a Path A or Path B due. An incoming wallet credit sweeps only carry-fee overflow dues (carry-fee-accrual), then takes loss excess, a separate ledger, so a payout landing while a loss due is PENDING leaves it PENDING. Path A before Path B; Path A from the wallet, the rest as loss excess; Path B from the Security Deposit, all or nothing, else the date moves on | A top-up request when the deposit falls under its minimum; a deduction push per path | 6 |
| PENDING, SETTLED → REVERSED | Asset Custody OS's *custody reconfirmed* (scan route) or *loss reversal request* (request route) | Payment Settlement OS | The scan route takes the newest open or collected due for the Netbox, any CSP or kind; the request route the newest loss due for that CSP and Netbox | Refunds a collected amount to its source | 5, 6 |
| PENDING, SETTLED → MANUAL_REVIEW_REQUIRED | The same reversal | Payment Settlement OS | The source of the collected money is unknown | No refund | 6 |

## CSP exit

### CSP exit · Exit OS

A CSP's exit, in stages. The code names them only in comments.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| S0 | No exit (normal operation; also an aborted exit) | No | reached in other workflows |
| S1 | Exit declared | No | reached in other workflows |
| S2 | Notice period | No | reached in other workflows |
| S3 | Routing restricted | No | reached in other workflows |
| S4 | Execution: re-routing; no abort after this | No | 6 |
| S5 | Offboarding | No | 6, 8 |
| S6 | Exit complete | Yes | 6, 8 |

```mermaid
stateDiagram-v2
  S3 --> S4 : restriction timer or stage move
  S4 --> S5 : execution timer or stage move
  S5 --> S6 : completion gate or absolute cap
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| S3 → S4 | Exit OS's restriction timer, or a Wiom Ops stage move | Exit OS | — | Payment Settlement OS moves the wallet to settling and pays out its balance. Collection runs skip the CSP only while the wallet is settling, so until CSP exit: S5 | 6 |
| S4 → S5 | Exit OS's execution timer, or a Wiom Ops stage move | Exit OS | — | Netbox custody: IDLE, CUSTODIED → RETRIEVAL_PENDING and DEPLOYED → RETRIEVAL_PENDING (exit retrieval); Exit Netbox gate: (new) → PENDING; Payment Settlement OS releases the Security Deposit balance without netting open dues, closes the wallet and sends *exit completed* with its own financial status and residual (Netbox custody: RETRIEVAL_PENDING → WRITTEN_OFF; what Exit OS keeps of it: Exit financial status). From then on collection runs take the CSP up again ([step 6](steps/06-csp-money.md)). Compensation OS moves the CSP's compensation posture to exit-settled: connection credits and carry-fee charges stop, while the recovery payout and loss pricing carry on | 6, 8 |
| S5 → S6 | The completion gate (Exit Netbox gate past PENDING and settlement complete; a Wiom Ops stage move checks the same gate), or the offboarding absolute cap forcing closure | Exit OS | The gate cannot pass today (see Exit Netbox gate), so only the forced closure ends an exit. Exit OS arms it only when an environment sets the cap; its `code default` is empty, so with no cap the exit stays at S5. Exit OS reads a bare number for the cap as milliseconds | Exit financial status: (new) → CLEAN, RESIDUAL_DUE or WRITTEN_OFF | 8 |

### Exit Netbox gate · Exit OS

A second status field on the exit record: whether the CSP's Netboxes are resolved.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Netboxes not yet resolved | No | 8 |
| RESOLVED | Netboxes resolved | No | 8 |
| WRITTEN_OFF | Defined; nothing writes it | No | none |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING | CSP exit: S4 → S5 | Exit OS | — | — | 8 |
| PENDING → RESOLVED | A custody confirmation of the exit-release type | Exit OS | Nothing sends that type: Asset Custody OS never does | CSP exit: S5 → S6 | 8 |

**Stays in step by:** nothing; it never follows Netbox custody, so it reads PENDING after every Netbox is written off.

### Exit financial status · Exit OS

A third status field on the exit record: how the exit ended for money. Exit OS writes it once, at CSP exit: S5 → S6.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| CLEAN | Netboxes resolved and settlement complete | Yes | 6, 8 |
| RESIDUAL_DUE | Forced closure with a residual on the exit record | Yes | 6, 8 |
| WRITTEN_OFF | Forced closure with no residual on the exit record; the CSP app reads it as waived | Yes | 6, 8 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → CLEAN | CSP exit: S5 → S6 through the completion gate | Exit OS | Exit Netbox gate past PENDING and settlement complete. The gate cannot pass today, so nothing reaches this | — | 8 |
| (new) → RESIDUAL_DUE | CSP exit: S5 → S6 by the forced closure | Exit OS | The exit record's residual is above zero. Nothing in Exit OS writes that residual, so nothing reaches this | — | 6, 8 |
| (new) → WRITTEN_OFF | CSP exit: S5 → S6 by the forced closure | Exit OS | No residual on the exit record, which is always so. Every exit that completes today records WRITTEN_OFF, whatever the CSP still owes | — | 6, 8 |

**Stays in step by:** nothing. At CSP exit: S4 → S5 Payment Settlement OS works out its own status, CLEAN or RESIDUAL_DUE, and a
residual equal to the CSP's liability balance (loss excess, carry-fee overflow and the other liability entries). Open
Path A and Path B dues are separate records, so the residual leaves them out. It sends both on *exit completed*.
Exit OS reads that event only to mark settlement complete and drops the status and the residual. So the two can
disagree: Payment Settlement OS can compute RESIDUAL_DUE while Exit OS records WRITTEN_OFF. Exit OS serves the field
as the exit's final status to the CSP app's exit status ([01-actions.md](01-actions.md#csp-owner)). Exit OS's
re-entry route checks outstanding liability against the same unwritten residual, so that check never refuses.

## Customer

### Customer status · customer backend

The customer's stored payment status. The day-15 lapse check and the customer app compute their own status from
plan dates when they run; this workflow writes only REMOVED.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PAID | Plan paid | No | reached in other workflows |
| DUE_ON | Payment due | No | reached in other workflows |
| OVERDUE | Payment overdue | No | reached in other workflows |
| OVERDUE_INTEREST | Overdue with interest | No | reached in other workflows |
| INTERNET_STOPPED | Service stopped. Defined; nothing in the code read writes it | No | none |
| DISCONNECTED | Disconnected. In the code read, the day-23 lapse event is its one writer; the day-20 lapse event is the one scheduler of that, and nothing schedules the day-20 event | No | none |
| REMOVED | Removed after the Netbox came back; archival follows | Yes | 7 |

```mermaid
stateDiagram-v2
  PAID --> REMOVED : close as picked, or picked route
  DUE_ON --> REMOVED : close as picked, or picked route
  OVERDUE --> REMOVED : close as picked, or picked route
  DISCONNECTED --> REMOVED : close as picked, or picked route
  OVERDUE_INTEREST --> REMOVED : close as picked, or picked route
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| PAID, DUE_ON, OVERDUE, OVERDUE_INTEREST, DISCONNECTED → REMOVED | Legacy pickup record: OPEN → CLOSED with resolution picked, reported to the customer backend; or a call to the customer backend's picked route (TAS's customer-addressed recovery event, if routed there: UNKNOWN) | customer backend | Keyed by the whole account, not the returned Netbox's connection. Either door writes REMOVED whatever the earlier value | The release's other effects: Legacy pickup record: OPEN → CLOSED | 7 |

## Customer access record

### Customer access · Customer Access Entitlement OS

The customer's access state on one connection. The rescue intent depends on it, and a rescue landing moves it.
This section holds the record's start and the moves this workflow makes. The recharge, pause, ISP renewal and
expiry moves are in recharge-to-isp-renewal's lifecycles (Customer access).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| CAEO_STATE_ENABLED | Access open | No | 5 |
| CAEO_STATE_BLOCKED | Access blocked, for example after the entitlement ran out | No | 5 |
| CAEO_STATE_BLOCKED_BY_SUPPLY | Access blocked because the CSP's ISP plan lapsed (supply side) | No | 5 |
| CLOSED | The connection ended; no rescue intent goes out from here | Yes | 5, 8 |

```mermaid
stateDiagram-v2
  [*] --> CAEO_STATE_BLOCKED : first activation
  CAEO_STATE_ENABLED --> CAEO_STATE_BLOCKED_BY_SUPPLY : rescue landed PAUSED
  CAEO_STATE_BLOCKED --> CAEO_STATE_BLOCKED_BY_SUPPLY : rescue landed PAUSED
  CAEO_STATE_BLOCKED_BY_SUPPLY --> CAEO_STATE_ENABLED : rescue landed ACTIVE
  CAEO_STATE_BLOCKED --> CAEO_STATE_ENABLED : rescue landed ACTIVE, re-evaluated
  CAEO_STATE_ENABLED --> CLOSED : connection deactivated
  CAEO_STATE_BLOCKED --> CLOSED : connection deactivated
  CAEO_STATE_BLOCKED_BY_SUPPLY --> CLOSED : connection deactivated
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → CAEO_STATE_BLOCKED | Connection Lifecycle OS's first *connection activated* for the connection, at the install (address-to-install) | Customer Access Entitlement OS | No record yet for the connection; created with no customer entitlement end. The first plan's *recharge confirmed*, when it arrives before this record, finds no record and is dropped (address-to-install and recharge-to-isp-renewal record the effect) | Connection copy: (new) → ACTIVE; a block-access signal | none |
| CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY | Connection Lifecycle OS's *rescued*, landed PAUSED (Connection: PENDING_DEACTIVATION → PAUSED) | Customer Access Entitlement OS | Not CLOSED | Opens a supply obligation if entitlement remains, which becomes ISP renewal work for the CSP | 5 |
| CAEO_STATE_BLOCKED_BY_SUPPLY → CAEO_STATE_ENABLED | *Rescued*, landed ACTIVE (Connection: PENDING_DEACTIVATION → ACTIVE) | Customer Access Entitlement OS | — | — | 5 |
| CAEO_STATE_BLOCKED → CAEO_STATE_ENABLED | *Rescued*, landed ACTIVE | Customer Access Entitlement OS | Re-evaluated on activation; it can stay CAEO_STATE_BLOCKED | — | 5 |
| CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED, CAEO_STATE_BLOCKED_BY_SUPPLY → CLOSED | Connection Lifecycle OS's *deactivated* (Connection: PENDING_DEACTIVATION → DEACTIVATED) | Customer Access Entitlement OS | — | — | 8 |

### Connection copy · Customer Access Entitlement OS

Customer Access Entitlement OS's own copy of the Connection state. The rescue intent goes out only when this copy
reads PENDING_DEACTIVATION and Customer access is not CLOSED.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ACTIVE | As Connection: ACTIVE | No | 5 |
| PAUSED | As Connection: PAUSED | No | 5 |
| PENDING_DEACTIVATION | As Connection: PENDING_DEACTIVATION | No | 1, 5 |
| DEACTIVATED | As Connection: DEACTIVATED | Yes | 8 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ACTIVE | The first *connection activated* | Customer Access Entitlement OS | — | Customer access: (new) → CAEO_STATE_BLOCKED | none |
| ACTIVE, PAUSED → PENDING_DEACTIVATION | Connection Lifecycle OS's *deactivation started* | Customer Access Entitlement OS | — | No Customer access move; an open supply obligation stays open (recharge-to-isp-renewal) | 1 |
| PENDING_DEACTIVATION → ACTIVE | *Rescued*, landed ACTIVE | Customer Access Entitlement OS | — | Customer access as above | 5 |
| PENDING_DEACTIVATION → PAUSED | *Rescued*, landed PAUSED | Customer Access Entitlement OS | — | Customer access as above | 5 |
| ACTIVE, PAUSED, PENDING_DEACTIVATION → DEACTIVATED | *Deactivated* | Customer Access Entitlement OS | — | Customer access: CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED, CAEO_STATE_BLOCKED_BY_SUPPLY → CLOSED | 8 |

Its pause and resume moves are in recharge-to-isp-renewal. **Stays in step by:** Connection Lifecycle OS's events
only. It can lag or disagree when an event is missed; a
recharge then rescues nothing, because the rescue intent reads this copy, not Connection Lifecycle OS.

## Measures and clocks

**Outstanding Netbox Count** (Asset Custody OS): the CSP's Netboxes in Netbox custody: CUSTODIED, DEPLOYED, IDLE,
CUSTOMER_RECOVERY_PENDING, RETRIEVAL_PENDING or RECOVERY_HOLD. Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING
and CUSTOMER_RECOVERY_PENDING → IDLE leave it as it is; a move to LOST, RETURNED or WRITTEN_OFF lowers it.

**Netbox credit** (Asset Custody OS): ordering room. Payment Settlement OS turns the Security Deposit balance into a
number of Netboxes it covers; Asset Custody OS subtracts the Outstanding Netbox Count. The CSP sees only this.
No code turns the count into rupees net of the Security Deposit: **Netbox Risk Exposure is not computed in code
today.**

**The four clocks:**

| Clock | Owner | Runs from | Moves | Value |
|---|---|---|---|---|
| Pickup deadline | TAS | Recovery start | Nothing: it is shown with the pickup and cuts the reward line off; badges run on their own timers from task creation | Pickup window, set at deployment, no code default |
| Payout cut-off | Compensation OS | Recovery start | A late recovery payout becomes ₹0, only where the confirmation carries the start | 30 days, code default |
| Loss deadline | Asset Custody OS | Recovery start | Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST, through the global loss sweep | Set at deployment, no code default |
| Hand-back window | Asset Custody OS | Hand-back start | Netbox custody: RETRIEVAL_PENDING → LOST | Set at deployment, no code default |

The write-off window (Netbox custody: RETRIEVAL_PENDING → WRITTEN_OFF) and the Carry Fee Idle Days Threshold and the carry-fee cap (Carry fee)
also move states; their values are in [step 8](steps/08-after-recovery.md).
