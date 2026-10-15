# Step 6 · Netbox swap

Workflow step 6 of 7 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

**Entry.** The CSP or a Technician decides the customer's Netbox is faulty and opens the swap from the restore
task's menu. The menu shows the swap only while the swap flag is on in that app; the flag is a remote flag whose
`code default` is off, so on the main path no swap entry exists and this whole step is a business branch of step 3
(`TEMPLATE.md`, "Main path"). In the CSP app and the Technician App the restore drilldown is the swap's only entry,
and the new Netbox is in the CSP's stock: Netbox custody: CUSTODIED or IDLE.

**A second swap, outside the apps.** Staff with Wiom Hub's change-device permission can swap a customer's Netbox
from the customer detail page (Wiom Hub: swap the Netbox). It has no flag, so on the main path it is the only swap
that exists. It runs through the inventory system and the Netbox remote service, needs no service task, and reaches
neither Support Resolution OS nor Asset Custody OS: no record in this step moves, while custody keeps the Netbox now
at the home as the CSP's stock, where carry fee can charge it (§3 "Money"; ISS-SERVICE-65 (Critical)).

| Exit | Who acts | Netbox swap (Asset Custody OS) | Next |
|---|---|---|---|
| Verified | Asset Custody OS's liveness check | Netbox swap: PROVISIONAL → COMMITTED | service task resolved (step 4's tail) |
| Self-attested | CSP or Technician | Netbox swap: PROVISIONAL → COMMITTED | as above |
| Automatic override | Asset Custody OS, at the exhaust cap | Netbox swap: PROVISIONAL → COMMITTED | as above |
| Remote swap failed or a deactivation started | Asset Custody OS | Netbox swap: REQUESTED, PROVISIONAL → FAILED | back to step 3, though the apps say Wiom ops has it |
| Gate rejected, or the CSP leaves before confirming | Support Resolution OS, CSP | no swap record | back to step 3 |
| Wiom Hub swap | Staff (team UNKNOWN) | no swap record; Netbox custody unchanged | the service task and restore task as they were; carry fee and the cap recall can go on for the new Netbox (§3 "Money") |

**Owners of the truth here.** Asset Custody OS owns the swap and both Netboxes' custody; Support Resolution OS owns
the gate, the lock and the service task; the Netbox remote service moves the connection to the new Netbox. For
Wiom Hub's swap the inventory system holds the only record, its swap audit.

## 2. Flow

```mermaid
sequenceDiagram
    participant ACT as CSP or Technician
    participant APP as CSP app or Technician App
    participant SR as Support Resolution OS
    participant AC as Asset Custody OS
    participant RM as Netbox remote service
    participant CHK as Connection Validation Service
    ACT->>APP: reason, new Netbox, then "I've swapped the NetBox"
    APP->>SR: gate check, through the CSP gateway
    SR->>SR: saves the diagnosis and "device replaced" first
    SR->>AC: eligibility (same CSP, old Netbox deployed here, new one in stock)
    alt rejected
        SR-->>APP: rejection screen, after the hardware is already changed
    else passed
        APP->>SR: confirm, in the same tap
        Note over SR: Swap mirror: (new) → REQUESTED; the apps swap Resolve for continue swap
        SR->>AC: swap request
        AC->>RM: replace the Netbox on the connection
        alt remote swap succeeded
            Note over AC: Netbox swap: REQUESTED → PROVISIONAL
            loop at the recheck interval from the first-check delay, or the CSP retries
                AC->>CHK: did the connection ping?
                CHK-->>AC: yes, no or no data
            end
            alt yes
                Note over AC: Netbox swap: PROVISIONAL → COMMITTED, verified
            else three misses, CSP self-attests
                ACT->>APP: self-attest
                APP->>SR: self-confirm
                SR->>AC: self-attest, with the caller's CSP
                Note over AC: Netbox swap: PROVISIONAL → COMMITTED, CSP override
            else the exhaust cap passes
                Note over AC: Netbox swap: PROVISIONAL → COMMITTED, automatic override
            end
            Note over AC: Netbox custody: DEPLOYED → RETRIEVAL_PENDING (old); Netbox custody: IDLE → DEPLOYED (new)
            AC->>SR: swap committed
            Note over SR: Swap mirror: REQUESTED → COMMITTED; Service task: ASSIGNED → RESOLVED
            SR-->>APP: restore task completed (through TAS)
            Note over APP: a screen that stopped at not verified never learns of the commit
        else remote swap failed
            Note over AC: Netbox swap: REQUESTED → FAILED
            AC->>SR: swap failed
            Note over SR: Swap mirror: REQUESTED → FAILED; logged only, nothing escalated
            APP-->>ACT: "escalated to the Wiom ops team"
        end
    end
```

Actions:
1. The CSP or Technician takes CSP app: start a Netbox swap: a fault reason (hardware, software or connectivity),
   then the new Netbox by scan, stock list or typed ID ([01-actions.md](../01-actions.md#csp-owner)). Nothing
   reaches the server yet.
2. They change the hardware and take CSP app: confirm the Netbox is swapped. That one tap sends the gate check:
   Support Resolution OS saves the diagnosis and the device pair, checks the task is open and the reason is a Netbox
   fault, and asks Asset Custody OS whether the swap is allowed.
3. When the gate passes, the app sends the confirm in the same tap. Support Resolution OS marks the swap mirror
   REQUESTED and sends the swap request; the apps then show "continue swap" instead of Resolve while Asset Custody
   OS reports the swap live. Asset Custody OS checks again, asks the Netbox remote service to move the connection,
   and on success marks the swap PROVISIONAL.
4. Asset Custody OS checks the connection's ping after the first-check delay and then at each recheck interval, on
   its callback scheduler (off by code default; see [clocks](../02-lifecycles.md#measures-and-clocks)). The app
   counts down the first-check delay Support Resolution OS reports (code default 10 minutes), then
   polls until the first result; after a first miss it shows "Swap not verified" and stops checking, offering retry
   and then self-attestation ([01-actions.md](../01-actions.md#csp-owner)). A later verification or the automatic
   override never reaches that screen.
5. On commit, the old Netbox goes to hand-back and the new one is deployed on the connection. Support Resolution OS
   resolves the service task as with a passed check; TAS completes the restore task.

Business branches:
- **Gate rejected** (task not open, not a Netbox fault, the Netbox in another swap, not deployed here, the new one
  not in stock, another CSP's) → a rejection screen, shown after the CSP has already changed the hardware; what the
  home is then on is UNKNOWN in the code read. The CSP can try again from the setup step, or leave and resolve
  normally. The device pair stays saved, so a direct confirm still sends the swap request past Support Resolution
  OS's own checks.
- **Self-attestation escape** → after three missed checks (the CSP can force them with retries) the CSP confirms
  the customer's internet works with no proof; the swap commits as a CSP override.
- **Automatic override** → at the exhaust cap a still-provisional swap commits with no check.
- **Remote swap fails** → FAILED; the task returns to step 3 with the same CSP, while both apps tell the CSP or
  Technician the swap "has been escalated to the Wiom ops team". Nothing is escalated.
- **Connection deactivation starts mid-swap** → Asset Custody OS fails the swap, then moves the old Netbox to
  CUSTOMER_RECOVERY_PENDING. After the provisional step the new Netbox serves the home while custody keeps it in the
  CSP's stock, and the pickup names the old Netbox the CSP holds (ISS-SERVICE-42 (Critical)).
- **Wiom Hub swap** → staff type the old and new Netbox identifiers, a reason and "yes". The inventory system
  checks only that the two differ, exist, share a CSP and that the new one is not in transit (its checks that the old
  Netbox is in use and the new one is not are commented out); asks the Netbox remote
  service to change the Netbox; moves its own device records; and emits *device swapped*, which only the legacy
  installation service reads. Custody keeps the old Netbox DEPLOYED on the connection and the new one in the CSP's
  stock. So a later deactivation start sends the removed Netbox into recovery, and, when custody holds the new Netbox
  IDLE and ever deployed (or CUSTODIED with the custodied carry-fee switch on), carry fee keeps running on the Netbox
  at the home and the carry-fee cap recall can send it to hand-back (§3 "Money"; ISS-SERVICE-65 (Critical)). Support
  Resolution OS resolves no service task, and nothing tells the CSP or the customer.

```mermaid
sequenceDiagram
    participant ST as Staff
    participant HUB as Wiom Hub
    participant INV as Inventory system
    participant NR as Netbox remote service
    participant LI as Legacy installation service
    participant AC as Asset Custody OS
    ST->>HUB: old Netbox (twice), new Netbox, reason, "yes"
    HUB->>INV: swap (typed identifiers, staff email)
    INV->>NR: change the old Netbox for the new one
    Note over INV: new Netbox installed on the old one's NAS ID; old one idle; swap audit row
    INV-->>HUB: done
    HUB-->>ST: "NAS swap completed successfully"
    INV->>LI: device swapped
    Note over LI: closes an open older pickup task for the old Netbox
    Note over AC: nothing arrives: Netbox custody unchanged (old DEPLOYED, new in the CSP's stock)
    Note over AC: new Netbox IDLE and ever deployed (or CUSTODIED, switch on): the daily carry-fee run counts it as stock; at the cap, to RETRIEVAL_PENDING
```

- **Asset Custody OS refuses the request** → no swap record and no failure; the swap mirror stays REQUESTED, so a
  new confirm returns the stuck request and the swap cannot restart. The apps read Asset Custody OS and offer Resolve
  again, which the server accepts.

## 3. Rules, timers and money

- **Who can swap.** In the apps' swap, any caller with a task identifier: Support Resolution OS reads the gate's CSP header
  only for eligibility, and the later steps check no ownership. Wiom Hub's swap is offered to staff with the change-device
  permission; the inventory system's route checks no caller and takes the staff identity from the request.
- **Eligibility.** No other live swap on either Netbox or the task; the old Netbox DEPLOYED on this connection; the
  new one CUSTODIED or IDLE; all on the same CSP.
- **Liveness check.** Asks whether the connection pinged, not the new Netbox.
- **Timers.** Asset Custody OS arms the liveness checks and the automatic override only while its callback
  scheduler is on. With the scheduler off (its `code default`) it arms neither: the swap stays PROVISIONAL until a
  deactivation start fails it, the apps' status poll never reaches a result, so retry and self-attest never appear,
  and "continue swap" keeps Resolve hidden. Only a Kapture closure or a deactivation then ends the case; the
  escalation ladder only takes the card away.
- **Lock.** Only the apps keep Resolve away during a swap; the live Resolve path does not read the swap mirror, so a
  Resolve mid-swap is accepted and the later commit re-resolves the task.
- **Custody.** Moves only at an app swap's commit; Wiom Hub's swap never moves it. At commit: the old Netbox to
  RETRIEVAL_PENDING (its hand-back clock starts), the new one to DEPLOYED. The commit writes no audit row and emits
  no custody-changed event for either Netbox, and gives the old one no retrieval reason, initiator or prior status.
  The CSP gateway reads the Netbox history the CSP app shows from that audit log alone, so neither Netbox's history shows the swap,
  and nothing on the old Netbox's hand-back says it came from a swap, which visit or which service task; only the
  swap record holds that link (ISS-SERVICE-24 (Medium)). The carry-fee flags on the new Netbox are
  cleared by hand; its carry-fee state is left as it was. Carry fee picks Netboxes by custody state alone (IDLE ever
  deployed, and CUSTODIED while the custodied carry-fee switch is on, off by `code default`), so a DEPLOYED Netbox is
  never charged. The stale state can keep the Netbox on the CSP's carry-fee summary and, when it next turns IDLE,
  skips a fresh Carry Fee Idle Days Threshold (the days in IDLE before carry fee starts) and resumes where it was.
- **Money.** An app swap's commit writes no charge or payout: Compensation OS reads no swap, service-task or restore
  event, and of custody's state changes it prices only a move to LOST. The old Netbox's hand-back carries the Netbox
  recovery folder's loss and write-off rules if it never reaches the warehouse. A Wiom Hub swap takes money wrongly
  from the CSP (ISS-SERVICE-65 (Critical)) when custody still holds the new Netbox, now at the home, as stock that
  carry fee reads. Which swaps cost money turns on the new Netbox's custody state at the swap: one received and never
  installed (CUSTODIED, or IDLE and never deployed) costs the CSP nothing under the `code default`:
  - an IDLE new Netbox (ever deployed) keeps its carry-fee clock from its arrival in stock. Past the Carry Fee Idle
    Days Threshold (7 days, `code default`) it takes a slot in the CSP's free allowance, which a Netbox really in
    stock then lacks, and which it can later lose to a newer arrival or at the age limit; or carry fee charges it one unit a day, which Compensation OS turns into a carry-fee debit on the
    CSP's wallet. Carry fee charges a CUSTODIED new Netbox only while the custodied switch is on;
  - at the carry-fee cap (25 units, `code default`) the carry-fee cap recall moves it from IDLE (or CUSTODIED) to
    RETRIEVAL_PENDING, a system return the CSP cannot cancel. The CSP can meet it only by taking the Netbox off the
    customer's home; when the hand-back window passes, the hand-back sweep marks it LOST and Compensation OS prices
    Path A on the CSP;
  - nothing on any of these charges names the swap, and carry fee never charges or recalls the old Netbox, now
    with the CSP, because custody holds it DEPLOYED.
  How carry fee, the free allowance, the recall and Path A work: netbox-recovery
  ([lifecycles](../../netbox-recovery/02-lifecycles.md#carry-fee--asset-custody-os), step 8 and step 6).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Swap flag | Remote flag in the apps; off until the remote value arrives (code default) | Remote config | Whether CSPs can swap at all |
| Change-device permission | Wiom Hub permission (holders UNKNOWN) | Wiom Hub roles | Who can swap through Wiom Hub, outside custody |
| First check, cadence | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting, Asset Custody OS | When a swap can verify |
| Retries before self-attest | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | When the escape opens |
| Exhaust cap | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | When the automatic override commits |
| Callback scheduler | Off (code default) | Deploy setting | Whether checks and the override fire |
| Swap resolves the task | Rule in Support Resolution OS | Code change | Whether a swap is itself a resolution |
| Ownership checks on swap steps | None (rule) | Code change | Who can drive a swap |
| Custodied carry-fee switch | Off (`code default`) | Deploy setting, Asset Custody OS | Whether carry fee also charges a CUSTODIED Netbox, including one now at a home after a Wiom Hub swap |
| Carry Fee Idle Days Threshold, carry-fee cap | 7 days and 25 units (`code default`; netbox-recovery) | Deploy setting, Asset Custody OS | When carry fee starts on a Netbox at a home after a Wiom Hub swap, and when the cap recall takes it |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 3 (a faulty Netbox diagnosed on site).
- **Why it exists** (`inferred`): to replace a faulty Netbox and keep custody right in the same visit.
- **Depends on it:** step 4 (resolution), the Netbox recovery folder's hand-back of the old Netbox, Quality OS
  (records the connection's new Netbox type).
- **Systems touched:** CSP app, Technician App, CSP gateway, Support Resolution OS, Asset Custody OS, the remote
  router service, the Connection Validation Service, TAS, Quality OS.
- **Other workflows:** netbox-recovery (the old Netbox's hand-back, carry fee; after a Wiom Hub swap, a pickup of the
  wrong Netbox, and, for a new Netbox IDLE and ever deployed, carry fee, a cap recall and a Path A loss on the
  Netbox at the home), netbox stock (the new Netbox came from the CSP's stock). Full list: core §8.
- **Two swaps, two systems.** The app swap lives in Support Resolution OS and Asset Custody OS; Wiom Hub's lives in
  the inventory system, whose swap audit is the only record of it. A design that fixes custody after swaps must
  cover both.
- **Precedents.** The Netbox recovery folder's custody scan moves custody on a scan; this swap moves it on a ping
  or the CSP's word. The only way a CSP stuck on a swap reaches Wiom from the app is the restore drilldown's Help
  item (CSP app: open Help from the task); the swap screens' Help does nothing. Wiom Hub's Network Diagnostics tab
  already reads a Netbox's ping and runs a remote speed test (Wiom Hub: run network diagnostics), a precedent for
  checking a Netbox from outside the visit.

## 6. Design hazards

- ISS-SERVICE-46 · the apps tell the CSP and Technician a failed swap went to the Wiom ops team; nothing does ·
  must not rely on the apps' account of who holds a failed swap, or promise a hand-off without building it.
- ISS-SERVICE-05 · swap steps check no ownership, and self-attestation never compares the CSP · must not treat
  the override actor as accountable or rely on a swap being the task's CSP's.
- ISS-SERVICE-04 · a late swap commit re-resolves a closed or unresolvable task and resends the quality signal ·
  must not rely on the service task's status or resolution time after a swap.
- ISS-SERVICE-06 · the gate check writes "device replaced" on any task before checking · must not read the
  resolution type as proof of a swap.
- ISS-SERVICE-42 · a swap failed after the provisional step leaves both Netboxes' custody wrong and the pickup on
  the wrong Netbox · must not read custody as truth after a failed swap.
- ISS-SERVICE-07 · the self-attested and automatic commits are recorded as system verified · must not weight
  them as checked.
- ISS-SERVICE-65 · Wiom Hub's swap changes the Netbox at a home without telling Asset Custody OS, so a later pickup
  names the removed Netbox, and, when custody holds the new Netbox IDLE and ever deployed (or CUSTODIED with the
  custodied switch on), carry fee charges the CSP for the Netbox at the home and the cap recall can end in a Path A
  loss · must not trust custody to say which Netbox is at a home after any swap, read carry-fee debits,
  recalls or Path A losses as charges for stock the CSP holds, or fix swaps through the app swap alone; a fix must
  say what happens to charges, recalls and losses already made.

## 7. Unknowns

- Whether the Netbox remote service reverses a mapping on its own after a failure, and what it changes on a Wiom
  Hub swap. Settles: that service's code.
- Which staff team holds Wiom Hub's change-device permission. Settles: the owner.
