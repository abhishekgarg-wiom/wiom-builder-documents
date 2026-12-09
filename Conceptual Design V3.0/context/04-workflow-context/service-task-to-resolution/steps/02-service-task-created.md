# Step 2 · Service task created

Workflow step 2 of 7 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

**Entry.** The legacy tickets service sends an intake notice for a record in the CSP queue (step 1), or a reopen (step 7);
or the newer record service sends a title change for a record with no service task.

| Exit | Who acts | Service task (Support Resolution OS) | Next |
|---|---|---|---|
| Handed to the CSP | Support Resolution OS, TAS | Service task: CLASSIFIED → ASSIGNED; Restore task: (new) → PENDING_ACCEPTANCE | step 3 |
| Handed to the platform (system anomaly; no sender produces it) | Support Resolution OS | Service task: CLASSIFIED → ASSIGNED, platform executor; no restore task | step 5 (no work surface) |
| Refused (unknown title) | Support Resolution OS | none: it writes nothing | ends; nothing tells anyone |
| Held by an exiting CSP | Support Resolution OS, TAS | Service task: CLASSIFIED → ASSIGNED; no restore task | step 5 (nobody works it) |
| Redirected (blank title, or shadow mode on) | Support Resolution OS | Service task: INTAKE → REDIRECTED | waits for a title change |
| Joined to an earlier task | Support Resolution OS | none; the earlier task is returned | that task's step |

**Owners of the truth here.** Support Resolution OS owns the service task and its assignment; Connection Lifecycle
OS names the connection and the CSP; TAS owns the restore task the CSP will see.

## 2. Flow

```mermaid
sequenceDiagram
    participant LG as Legacy tickets service
    participant SR as Support Resolution OS
    participant CLO as Connection Lifecycle OS
    participant TAS
    participant NT as CSP notification service
    participant CSP as CSP owner and Admins
    LG->>SR: intake notice (record, customer, title)
    SR->>CLO: latest connection for the customer
    CLO-->>SR: connection, zone, CSP (any state)
    SR->>SR: title to class and subtype
    alt unknown title, shadow mode off (code default)
        SR-->>LG: refused; nothing written
        Note over LG: only logs the refusal
    else live task for the same record
        SR-->>LG: the earlier task
    else new
        Note over SR: Service task: (new) → INTAKE
        alt blank title, or unknown title with shadow mode on
            Note over SR: Service task: INTAKE → REDIRECTED
        else a problem class
            Note over SR: Service task: INTAKE → CLASSIFIED, deadline set
            Note over SR: Service task: CLASSIFIED → ASSIGNED; Assignment: (new) → OPEN
            SR->>SR: first-response, deadline and TAT breach timers
            alt executor is the CSP
                SR->>TAS: task created, with the deadline
                alt CSP not on TAS's exit list
                    Note over TAS: Restore task: (new) → PENDING_ACCEPTANCE
                    TAS->>NT: restore task created
                    NT->>CSP: new restore task push
                else CSP exiting
                    TAS->>TAS: refused, no restore task, nothing sent back
                end
            else executor is the platform (system anomaly, no sender today)
                SR->>TAS: task created for the platform
                TAS->>TAS: refused, no restore task
            end
        end
    end
```

Actions:
1. The legacy tickets service posts the record identifier, the customer and the title to Support Resolution OS (no channel,
   no connection).
2. Support Resolution OS asks Connection Lifecycle OS for the customer's newest connection, in any state, and takes
   its zone and CSP.
3. It maps the title to a class and subtype, and refuses an unknown title before it writes anything.
4. It returns an existing live task for the same record. Otherwise it creates the service task, marking it a
   reopen when a task for the same connection, class and subtype was resolved inside the reopen window; then it
   sets the deadline, picks the executor, creates the assignment and arms its timers.
5. For a CSP executor, TAS creates the restore task with the same deadline; the CSP owner and Admins get a push.

Business branches:
- **Unknown title** → refused, no service task, nobody told (shadow mode off, the main path); with shadow mode on,
  Service task: INTAKE → REDIRECTED. Support Resolution OS redirects a blank title in both modes. The condition and what each side
  does: [Service task](../02-lifecycles.md#service-task), (new) → INTAKE. A later title change in Kapture can revive
  a redirected task: Service task: REDIRECTED → CLASSIFIED.
- **Exiting CSP** → Support Resolution OS assigns the task to the CSP as usual, but TAS refuses the restore task
  while the CSP is on its exit list: the task sits ASSIGNED with nobody working it until the ladder, a Kapture
  closure or a deactivation moves it (ISS-SERVICE-64 (High)) → [step 5](05-escalation.md).
- **System anomaly** (network outage or telemetry subtypes) → would go to the platform executor, with no restore
  task. No sender in the code read produces this class (no title maps to it, and the only intake sender sends a
  problem type only for shifting), so on the main path no case takes this branch (ISS-SERVICE-13 (High)).
- **Reopen inside the window** → a new task linked to the earlier one; its own deadline; [step 7](07-reopen-and-after.md).
- **Same record already live** → nothing new.
- **Duplicate check in the legacy tickets service** → a record the Wiom CX team puts in the CSP queue can be diverted to the
  duplicate queue before any intake notice ([02-lifecycles.md](../02-lifecycles.md)); no service task.
- **Title change with no task** → the newer record service creates one the same way, as call-centre intake.

## 3. Rules, timers and money

- **Who is the CSP.** The CSP on the customer's newest connection, whatever its state; a connection already ended
  still routes to its CSP.
- **Class from title.** Fixed title texts (the internet-issue dispositions and shifting) and a database list for
  the three direct-close subtypes map to a problem; any other title takes the unknown-title branch above. No title
  reaches the installation-defect class: Kapture's "Others | Improper installation" (named in a code comment as
  already handled) is not in the map, so such a record, and a retitle of a live task to it, take the unknown-title
  branch too. No title reaches the system-anomaly class either: the map has no outage or telemetry entry, and the
  seeded database list holds only the three direct-close subtypes. A problem type sent with the intake would bypass
  the map, but the legacy tickets service sends one only for shifting records.
- **Executor.** Service issue and installation defect go to the CSP; system anomaly would go to the platform, which
  nothing reaches today.
- **De-duplication.** Only field intake (a connection identifier sent) is checked against the window; call-centre
  intake, which is every legacy notice, is not.
- **Deadline.** Per subtype ([02-lifecycles.md](../02-lifecycles.md#measures-and-clocks)): a configured window and
  clock basis for each service-issue subtype, with no code default.
- **Timers armed.** First-response (tier 0) and deadline (tier 1) timers on the task scheduler (on by code
  default); the TAT breach timer on the callback scheduler (off by code default), for seven class and subtype pairs
  with a CSP executor. With a scheduler's setting off, the code arms none of its timers.
- **Customer access.** Support Resolution OS fixes the access state at enabled during intake, so no customer is
  redirected or reclassified by access. Support Resolution OS has the branches behind it written: blocked → Service task: INTAKE →
  REDIRECTED with no executor; blocked by supply → the system-anomaly class with a supply-blocked subtype and the
  platform as executor, which has no work surface (ISS-SERVICE-13 (High)). Customer Access Entitlement OS already
  sends Support Resolution OS each access change; Support Resolution OS logs it, marks it processed and stores no
  state an intake could read (ISS-SERVICE-25 (Medium)). A connection PAUSED for a missed ISP renewal therefore
  becomes a restore task for the same CSP that holds the open ISP renewal task, with nothing linking the two
  (recharge-to-isp-renewal, step 8).
- **Money.** None moves in this step.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Title map | Fixed texts in code plus a database list of three | Code or data change | Which titles reach a CSP |
| Shadow mode | Off (`code default`) | Deploy setting, Support Resolution OS | Off: unknown titles refused, no service task; on: redirected |
| Per-subtype deadline | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | The deadline, escalation timing, the turnaround flag |
| First-response window | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | When tier 0 fires |
| De-duplication window | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | Field intake only |
| Reopen window | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | Which intakes become reopens |
| Task scheduler | On (code default) | Deploy setting | Whether any escalation timer exists |
| Class to executor | Code | Code change | Which cases reach a CSP |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 1 and step 7 (intake notices); the newer record service (title changes).
- **Why it exists** (`inferred`): to give each problem one owner, class and deadline that quality can score.
- **Depends on it:** steps 3, 4 and 5; Quality OS (the TAT breach signal).
- **Systems touched:** legacy tickets service, Support Resolution OS, Connection Lifecycle OS, TAS, CSP notification
  service, the IVR service (IVR PINs; the caller that allocates them is UNKNOWN).
- **Other workflows:** shifting shares the intake (records with shifting titles) and the restore task's family; it
  has no folder. Full list: core §8.
- **Precedents.** TAS creates the install task the same way it creates the restore task, with a member check
  the restore task lacks. Pieces for grouping one Outage's service tasks already exist in code, and nothing joins them:
  - every service task stores its connection's zone and CSP; nothing groups by either;
  - TAS's queue folds cards that share an incident key into one incident card with an affected count (cards the CSP
    cannot act on fold in; the others show the incident as context), and the CSP gateway and the CSP app render
    it. Only a task family for Outages, which no sender creates, makes such a card, and nothing sets a restore
    task's incident key. The gateway sends the card with no title and no class, and its "Details" tap opens nothing;
  - Quality OS declares a per-CSP, per-zone service-task volume flag with its sender; nothing creates it;
  - router outage detection keeps, per CSP, each Outage's Netbox list ([step 1](01-problem-raised.md#2-flow)).
  The incident card and the terms are in the [terminology](../SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md#3-records-and-measures).

## 6. Design hazards

- ISS-SERVICE-02 · Support Resolution OS's intake and every other route accept any caller · must not treat an
  intake as coming from the legacy tickets service, or add money-moving intake without an identity check.
- ISS-SERVICE-09 · the legacy tickets service's routes that feed intake take no identity · must not trust a record as the
  customer's.

## 7. Unknowns

- Whether the newer record service also sends intake notices: [core §9](../00-core.md).
- Who allocates IVR PINs for restore tasks: [step 3](03-csp-works-task.md).
