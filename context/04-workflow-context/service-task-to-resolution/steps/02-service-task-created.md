# Step 2 · Service task created

Workflow step 2 of 7 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

**Entry.** The legacy tickets service sends an intake notice for a record in the CSP queue (step 1), or a reopen (step 7);
or the newer record service sends a title change for a record with no service task.

| Exit | Who acts | Service task (Support Resolution OS) | Next |
|---|---|---|---|
| Handed to the CSP | Support Resolution OS, TAS | Service task: CLASSIFIED → ASSIGNED; Restore task: (new) → PENDING_ACCEPTANCE | step 3 |
| Handed to the platform | Support Resolution OS | Service task: CLASSIFIED → ASSIGNED, platform executor; no restore task | step 5 (no work surface) |
| Refused (unknown title) | Support Resolution OS | none: it writes nothing | ends; nothing tells anyone |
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
                Note over TAS: Restore task: (new) → PENDING_ACCEPTANCE
                TAS->>NT: restore task created
                NT->>CSP: new restore task push
            else executor is the platform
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
- **Unknown title** → Support Resolution OS refuses it before writing anything, while shadow mode is off (its `code
  default`); the legacy tickets service only logs it and the record reaches no CSP (ISS-SERVICE-26 (Medium)). With
  shadow mode on, the title becomes the request class instead: Service task: INTAKE → REDIRECTED, no executor, and
  nothing tells anyone. Support Resolution OS redirects a blank title in both modes. A later title change in Kapture can revive a redirected task: Service task:
  REDIRECTED → CLASSIFIED.
- **System anomaly** (network outage or telemetry subtypes) → the platform executor; TAS creates nothing → step 5's
  platform branch.
- **Reopen inside the window** → a new task linked to the earlier one; its own deadline; [step 7](07-reopen-and-after.md).
- **Same record already live** → nothing new.
- **Duplicate check in the legacy tickets service** → a record the Wiom CX team puts in the CSP queue can be diverted to the
  duplicate queue before any intake notice ([02-lifecycles.md](../02-lifecycles.md)); no service task.
- **Title change with no task** → the newer record service creates one the same way, as call-centre intake.

## 3. Rules, timers and money

- **Who is the CSP.** The CSP on the customer's newest connection, whatever its state; a connection already ended
  still routes to its CSP.
- **Class from title.** Fixed title texts (the internet-issue dispositions) and a database list for the three
  direct-close subtypes map to a problem. Support Resolution OS refuses any other title while shadow mode is off
  (its `code default`), and maps it to "other", the request class, while it is on. No title reaches the
  installation-defect class: Kapture's "Others | Improper installation" (named in a code comment as already handled)
  is not in the map, so Support Resolution OS refuses such a record (or, in shadow mode, redirects it), and refuses a
  retitle of a live task to it (or, in shadow mode, changes nothing).
- **Executor.** Service issue and installation defect go to the CSP; system anomaly goes to the platform.
- **De-duplication.** Only field intake (a connection identifier sent) is checked against the window; call-centre
  intake, which is every legacy notice, is not.
- **Deadline.** Per subtype ([02-lifecycles.md](../02-lifecycles.md#measures-and-clocks)): a configured window and
  clock basis for each service-issue subtype, with no code default.
- **Timers armed.** First-response (tier 0) and deadline (tier 1) timers on the task scheduler (on by code
  default); the TAT breach timer on the callback scheduler (off by code default), for seven class and subtype pairs
  with a CSP executor. With a scheduler's setting off, the code arms none of its timers.
- **Customer access.** Read as enabled in code; blocked customers are not redirected. A connection PAUSED for a
  missed ISP renewal therefore becomes a restore task for the same CSP that holds the open ISP renewal task, with
  nothing linking the two (recharge-to-isp-renewal, step 8).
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
  the restore task lacks.

## 6. Design hazards

- ISS-SERVICE-02 · Support Resolution OS's intake and every other route accept any caller · must not treat an
  intake as coming from the legacy tickets service, or add money-moving intake without an identity check.
- ISS-SERVICE-09 · the legacy tickets service's routes that feed intake take no identity · must not trust a record as the
  customer's.

## 7. Unknowns

- Whether the newer record service also sends intake notices: [core §9](../00-core.md).
- Who allocates IVR PINs for restore tasks: [step 3](03-csp-works-task.md).
- How often titles fall through to "other". Settles: Support Resolution OS's logs.
