# Step 3 · Visit and scan

Workflow step 3 of 8 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

**Entry.** Pickup task: PENDING_PICKUP or Pickup task: IN_PROGRESS, held by the CSP or a delegated Technician
([step 2](02-pickup-assignment.md)), with Netbox custody: CUSTOMER_RECOVERY_PENDING.

| Exit | Pickup task (TAS) | Netbox custody (Asset Custody OS) | Next |
|---|---|---|---|
| Scan matches | COMPLETED | IDLE | steps 6, 8 |
| Photos sent | VERIFICATION_PENDING | CUSTOMER_RECOVERY_PENDING | step 4 |
| CSP reports unable | CANCELLED | LOST, loss reason not recovered from customer | step 6 |
| Custody scan on the Netbox tab | COMPLETED | IDLE | steps 6, 8 |
| Customer hands the Netbox to the CSP | stays open until a warehouse return | RETRIEVAL_PENDING | step 8 |
| Pickup called off | CANCELLED | DEPLOYED | step 5 |
| Loss deadline passes | FAILED | LOST | step 6 |

**Feeds it:** the task and its holder from step 2; the Netbox identifier and customer from
[step 1](01-pickup-raised.md).

**Owners of the truth here.** TAS owns the task and its state. Asset Custody OS owns the Netbox's state and recorded
holder. Compensation OS owns the payout and the charge. IVR owns the call bridge.

## 2. Flow

Visit and the three outcomes of a scan attempt:

```mermaid
sequenceDiagram
    participant CU as Customer
    participant CSP as CSP or Technician
    participant APP as CSP app or Technician App
    participant GW as CSP gateway
    participant IVR as IVR
    participant TAS
    participant ACO as Asset Custody OS
    participant COMP as Compensation OS
    Note over APP,GW: every app request passes through the CSP gateway
    CSP->>APP: CSP app: call the customer
    alt app IVR flag on and IVR PIN loaded
        APP->>IVR: masked call request
        IVR-->>APP: bridge number, or the real number if the CSP has no phone-line record or is outside the masked-calling cohort
    else otherwise
        APP->>GW: customer number request
        GW-->>APP: the customer real number
    end
    CSP->>CU: call, then visit
    CSP->>APP: CSP app: start
    APP->>TAS: acknowledge, unless the task's reason reads acknowledged or photo-rejected
    TAS->>TAS: Pickup task: PENDING_PICKUP → IN_PROGRESS
    alt scan path: barcode or label text matches the task Netbox
        APP->>TAS: CSP app: scan the Netbox, recovery confirmation with a blank one-pixel image
        TAS->>TAS: Pickup task: IN_PROGRESS → COMPLETED
        TAS->>ACO: recovery confirmed, method CSP pickup
        ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE
        ACO->>COMP: recovery confirmed
        COMP->>COMP: recovery payout decision (step 6)
    else photo path: after a missed scan, the user taps Need more help
        APP->>TAS: CSP app: send photos
        TAS->>TAS: Pickup task: IN_PROGRESS → VERIFICATION_PENDING (step 4)
    else CSP reports unable
        APP->>TAS: CSP app: report unable, one of five reasons
        TAS->>TAS: Pickup task: PENDING_PICKUP, IN_PROGRESS → CANCELLED
        TAS->>ACO: pickup cancelled by the CSP
        ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST
        ACO->>COMP: Netbox lost
        COMP->>COMP: ₹200 Path B charge on the holder (step 6)
    end
```

Ways the task leaves step 3 without a scan attempt:

```mermaid
sequenceDiagram
    participant CU as Customer
    participant CSP
    participant APP as CSP app
    participant ACO as Asset Custody OS
    participant TAS
    participant COMP as Compensation OS
    Note over APP,ACO: app requests pass through the CSP gateway
    alt custody scan on the Netbox tab
        CSP->>APP: CSP app: custody scan, with a where-found note
        APP->>ACO: custody confirm
        ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE
        ACO->>TAS: recovery confirmed
        TAS->>TAS: Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → COMPLETED
        ACO->>COMP: recovery confirmed for the CSP that scanned
    else customer brings the Netbox to the CSP
        CU->>CSP: hands over the Netbox
        CSP->>APP: CSP app: accept a self-drop
        APP->>ACO: accept return
        ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → RETRIEVAL_PENDING
        Note over TAS: the task stays open until a warehouse return closes it (step 8)
    else customer recharges or cancels, or a new install binds the Netbox
        ACO->>TAS: Netbox rescued
        TAS->>TAS: Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED (step 5)
    else loss deadline passes
        ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST
        ACO->>TAS: Netbox lost
        TAS->>TAS: Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → FAILED (step 6)
    end
```

Actions:
1. The CSP (owner or Admin) or the delegated Technician takes CSP app: call the customer
   ([01-actions.md](../01-actions.md#csp-owner)).
2. The CSP or Technician calls and visits. TAS holds no visit slot, arrival or customer confirmation.
3. On CSP app: start, the app acknowledges unless the task's reason reads acknowledged or photo-rejected, and TAS
   makes Pickup task: PENDING_PICKUP → IN_PROGRESS. The app decides by the reason, not the state, so the overflow's
   "Resolve ticket" under photo review, or on a closed pickup, sends an acknowledge that TAS refuses, and the CSP
   sees only "Acknowledgment failed, try again" (ISS-NBREC-266 (Low)).
4. CSP app: scan the Netbox reads the Netbox identifier from the barcode or the label text, in timed attempts. A
   read that matches the task's Netbox passes only if enough label words also show.
5. On a match, TAS makes Pickup task: IN_PROGRESS → COMPLETED and emits *recovery confirmed*; Asset Custody OS
   makes Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE; Compensation OS decides the recovery payout.
6. A delegated Technician does the same in the Technician App ([01-actions.md](../01-actions.md#technician)).

Business branches:
- **A scan misses and the user taps "Need more help?"** → photos → [step 4](04-photo-review.md). Neither app moves
  anyone to photos on its own.
- **CSP reports unable** (customer unreachable, customer refused, address not found, Netbox damaged, other) → Pickup
  task: PENDING_PICKUP, IN_PROGRESS → CANCELLED and Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST, then the ₹200
  charge → [step 6](06-csp-money.md). Of the two apps, the CSP app alone offers it: nothing in the Technician App opens its
  report-unable dialog, so a named Technician who can't recover the Netbox must ask the owner or an Admin (ISS-NBREC-261 (Medium)).
- **Custody scan on the CSP app's Netbox tab** → Asset Custody OS confirms recovery itself, TAS completes the task,
  Compensation OS decides the payout → steps 6, 8.
- **Customer hands the Netbox to the CSP**, and the CSP takes CSP app: accept a self-drop → Netbox custody:
  CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → RETRIEVAL_PENDING with no payout; the task stays open →
  [step 8](08-after-recovery.md).
- **Customer recharges or cancels, or a new install binds the Netbox** → Asset Custody OS signals the rescue and
  TAS cancels the task → [step 5](05-pickup-called-off.md).
- **Loss deadline passes** → Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST and the task FAILED → step 6.

## 3. Rules, timers and money

- **Transition conditions:** acknowledge, recovery confirmation, report unable, custody scan and accept a
  self-drop each carry their conditions and knock-ons in [02-lifecycles.md](../02-lifecycles.md#pickup-task)
  (Pickup task) and [02-lifecycles.md](../02-lifecycles.md#netbox) (Netbox custody).
- **Order of records.** It depends on the route. After a scan, TAS completes the task and emits *recovery
  confirmed* first; Asset Custody OS then moves the Netbox only if it is still CUSTOMER_RECOVERY_PENDING. After a
  custody scan the order runs the other way: Asset Custody OS moves the Netbox first, and TAS completes the open
  task for that Netbox on its signal, with no CSP check. A warehouse return runs in the same order as a custody
  scan ([step 8](08-after-recovery.md)).
- **Proof.** Neither app sends a picture of the Netbox as scan proof: both upload a blank one-pixel image and send
  its link. The CSP app also sends the real frame to TAS's scan-attempt log, apart from the task; the Technician's
  app keeps no frame. So a scan-completed task carries no image evidence, and photo review
  ([step 4](04-photo-review.md)) is the only image evidence in the workflow. Asset Custody OS passes no proof link
  onward.
- **Who holds it after a scan.** A recovery confirmation never changes the recorded holder. The Netbox lands in the
  holder's stock, and carry fee and the Outstanding Netbox Count stay with the holder, while the payout goes to the
  CSP the confirmation names. When the task's CSP is not the holder, one CSP is paid and another holds the Netbox.
- **Who pays the charge.** Compensation OS charges the CSP that Asset Custody OS records as holder, not the user who
  reported, and not necessarily the task's CSP ([step 1](01-pickup-raised.md)). The reason chosen does not change
  the charge, and no Wiom record keeps it. TAS stores only the text typed for "other", as the task's cancellation
  note, and writes the chosen reason to a log line. Its cancelled event carries the note, not the reason. The CSP
  app's analytics event to the push provider is the only other copy (ISS-NBREC-268 (Low)).
- **Self-drop accepted.** TAS ignores this custody move.
- **Identity.** TAS checks only the CSP identifier, as for every pickup command ([step 2](02-pickup-assignment.md)).
- **Money.** A scan earns the CSP the recovery payout; report unable costs it the Path B charge. Amounts, gates and
  the Security Deposit: [step 6](06-csp-money.md).
- **Timers.** TAS sets no timer on the visit itself; the pickup deadline and loss deadline are in
  [02-lifecycles.md](../02-lifecycles.md#measures-and-clocks).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Masked-calling global flag; masked-calling cohort | flag set at deployment, no code default; cohort members are rows in a table | Engineering (deploy setting; cohort table) | Bridge number or real number |
| CSP app masked-calling flag | remote flag | Engineering | Masked call or real-number lookup |
| Label-text check | a share of the label words (**code default**, a constant copied in each app) | App release, both apps | Rejects a matched read whose label text falls short |
| Scan attempts | timed, a fail screen after each miss, no cap (**code default**, both apps) | App release, both apps | How soon the user is offered scan again or photos |
| Member check on photo sends | written in TAS, never called | Engineering | Would tie photo sends to the delegated member |
| States that allow report unable | Pickup task: PENDING_PICKUP, IN_PROGRESS (rule in TAS) | Code change | When the CSP can give up |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 2's task, holder and delegate; step 1's Netbox identifier and customer.
- **Why it exists:** the scan is the main check that the Netbox came back before money moves.
- **Depends on it:** step 4 (photos), step 6 (payout or charge), step 8 (a Netbox in IDLE goes back to the
  warehouse), and possibly step 7: every completion emits TAS's customer-addressed recovery event, which releases
  the customer's refund and removes the account if it is routed to the customer backend's picked route (UNKNOWN).
  Step 5 can end the task at any point here.
- **Systems touched:** the CSP app, the Technician App, the CSP gateway, IVR, TAS, Asset Custody OS, Compensation
  OS, and Payment Settlement OS (charge collection, step 6).
- **Other workflows:** install and service tasks share masked calling. The CSP app's older pickup flow sends the
  same commands on the same task, uploads the real camera frame and offers no report unable; it is still reached
  from the Connections list's pickup button and from a Netbox's detail ([01-actions.md](../01-actions.md#csp-owner)). Which Netbox the task
  names comes from custody: an app swap moves it when it commits (service-task-to-resolution), while nothing in the code
  read carries a Wiom Hub swap to custody, so the task can name the removed Netbox ([step 1](01-pickup-raised.md),
  ISS-SERVICE-65 (Critical, service-task-to-resolution)). Full list: core §8.
- **Precedents.** Install tasks bind the acting Technician to a server-checked doorstep code; pickup tasks have
  none. A Netbox swap lets the CSP self-confirm after three failed retries, recorded as an override. Reporting a
  held Netbox damaged turns into a return to the warehouse.

## 6. Design hazards

- ISS-NBREC-18 · the CSP gateway takes the CSP id from the request path, so any CSP can run any command on another
  CSP's pickup · must not rely on a path CSP id, or on a completed task, as proof of who acted.
- ISS-NBREC-19 · scan, report unable and custody scan run with no working permission check, as in
  [step 2](02-pickup-assignment.md) · must not count one as access control.
- ISS-NBREC-27 · a completion here, on the caller's word and a blank proof, may also release the customer's
  refund and remove the account ([step 7](07-customer-refund.md)) · must not route TAS's customer-addressed recovery
  event to the customer side without a customer-bound caller check and a check that custody accepted the recovery.
- ISS-NBREC-63 · any member can scan or report unable on a pickup named to another, as in step 2 · must not rely on
  naming to limit who acts.
- ISS-NBREC-254 · report unable charges the recorded holder, who may not be the task's CSP
  ([step 1](01-pickup-raised.md)) · must not read a report unable as the charged CSP's act.
- ISS-NBREC-20 · Asset Custody OS takes the CSP and the recovery method from the confirmation and never checks the
  holder · must not treat either as checked.
- ISS-NBREC-47 · scan confirmations carry no recovery start time, so the payout cut-off never applies
  ([step 6](06-csp-money.md)) · must not rely on it as a cap.
- ISS-NBREC-60 · the custody-scan confirm does not recheck the holder · must not treat its state token as proof of
  custody, or move money there without a holder check.
- ISS-NBREC-21 · accepting a self-drop finds the Netbox by identifier alone and can take another CSP's Netbox ·
  must not add callers or treat it as a hand-back.
- ISS-NBREC-22 · the real-number lookup gives any signed-in CSP the number of any customer · must not describe
  pickup contact as masked.
- ISS-NBREC-175 · a masked call request can return the real number · must not rely on this path for privacy.

## 7. Unknowns

- How often does the label check reject a right Netbox? Settles: TAS's scan-attempt log lines (CSP app only).
