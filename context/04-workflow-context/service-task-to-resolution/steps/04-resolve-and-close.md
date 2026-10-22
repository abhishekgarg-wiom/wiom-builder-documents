# Step 4 · Resolve and close

Workflow step 4 of 7 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

**Entry.** A CSP owner, Admin or Technician taps Resolve (step 3); or the Wiom CX team resolves in Kapture; or
Connection Lifecycle OS deactivates the connection while the service task stays open.

| Exit | Who acts | Service task (Support Resolution OS) | Next |
|---|---|---|---|
| Resolved by the CSP | CSP or Technician, then Support Resolution OS | Service task: ASSIGNED, ESCALATED → RESOLVED, then RESOLVED → CLOSED | step 7 |
| Resolved by the Wiom CX team | Wiom CX team, through the newer record service | Service task: ASSIGNED, ESCALATED → RESOLVED, then CLOSED | step 7 |
| Connection deactivated | Connection Lifecycle OS | Service task: ASSIGNED, ESCALATED → UNRESOLVABLE | ends |
| Unresolved close (direct-close subtypes) | No live app; any caller through the CSP gateway | Service task: ASSIGNED, ESCALATED → UNRESOLVABLE | ends |

The legacy service record does not move in any of these exits unless the Wiom CX team resolves it in Kapture.

**Owners of the truth here.** Support Resolution OS decides resolution and sends the quality signal; TAS follows;
Quality OS scores; the legacy tickets service and Kapture hold what the customer sees, and nothing joins them to the service
task's close.

## 2. Flow

```mermaid
sequenceDiagram
    participant ACT as CSP or Technician
    participant APP as CSP app or Technician App
    participant TAS
    participant SR as Support Resolution OS
    participant CHK as Connection Validation Service
    participant QO as Quality OS
    participant LG as Legacy tickets service
    participant CU as Customer
    ACT->>APP: Resolve
    APP->>TAS: system check action, through the CSP gateway
    Note over TAS: Restore task: ACCEPTED → AWAITING_VERIFICATION; System check result: NOT_RUN → PENDING
    TAS->>SR: run the system check
    alt no-internet subtypes
        SR->>CHK: did the connection come back?
        CHK-->>SR: yes, no or no answer
    else any other subtype
        SR->>SR: not run
    end
    Note over SR: Service task: ASSIGNED → RESOLVED, whatever the answer
    SR->>TAS: service task resolved, with the result
    Note over TAS: Restore task: AWAITING_VERIFICATION → COMPLETED
    TAS-->>ACT: completed push (the CSP and every Technician)
    SR->>QO: quality signal, with the turnaround flag
    QO->>QO: resolution score row
    Note over SR: Service task: RESOLVED → CLOSED on delivery
    Note over LG,CU: legacy record stays OPEN; nothing tells the customer
    opt Wiom CX team resolves in Kapture
        LG->>LG: Legacy service record: OPEN → RESOLVED
        LG->>CU: resolved message and rating link
        LG-->>SR: closure, only through the newer record service, at the agent's time
        Note over SR: Service task: ASSIGNED → RESOLVED, restore task completed
    end
    opt connection deactivated
        SR->>QO: unresolvable signal
        Note over QO: row with no resolution time: a long-open breach 48 hours after classification, unless its subtype is excluded
        Note over SR: Service task: ASSIGNED → UNRESOLVABLE on delivery
        SR->>TAS: unresolvable
        Note over TAS: Restore task: ACCEPTED → CANCELLED
    end
```

Actions:
1. The CSP or Technician takes CSP app: Resolved or Technician App: Resolve
   ([01-actions.md](../01-actions.md#csp-owner)). TAS moves the restore task to AWAITING_VERIFICATION and calls
   Support Resolution OS in the same request.
2. Support Resolution OS runs the connection check for the two no-internet subtypes and records "not run" for the
   rest. It resolves the service task whatever the answer, computes the turnaround flag and sends the resolved
   event and the quality signal.
3. TAS completes the restore task with the check result and the resolver; the CSP and all its Technicians get a
   push.
4. When the quality signal is delivered, Support Resolution OS closes the service task; Quality OS writes the
   resolution score row.

Business branches:
- **Kapture closure** → Kapture: resolve ([01-actions.md](../01-actions.md#wiom-cx-team)). The legacy record turns
  RESOLVED and the customer is told. The service task resolves at the agent's closing time only if the newer record
  service sends the closure; the CSP's card then reads "Customer says internet is working" for every agent closure,
  though most are closed without asking the customer.
- **Connection deactivated** → every open service task on the connection gets an unresolvable signal; its assignment
  closes and TAS cancels the restore task (the CSP's drilldown shows it as resolved). Quality OS scores the row as
  a long-open breach once 48 hours have passed since classification, whoever caused the deactivation, unless the
  subtype is on its exclusion list (ISS-SERVICE-66).
- **Direct-close subtypes** (television or camera, adapter, recharge expired) → TAS has a direct close with no
  check, and an unresolved close with a reason; no live app sends either, so these subtypes resolve through Resolve
  like the rest. Quality OS excludes them from scoring (`code default`), so neither close of these subtypes, nor a
  deactivation of one, counts in any quality metric.
- **Customer verification** → the route that waits for the customer has no caller, and what sits behind it is not
  a working loop: the telemetry step always records inconclusive, the customer prompt is only a log line, silence
  resolves the task, and its timers need the task scheduler that also runs tier 0
  ([02-lifecycles.md](../02-lifecycles.md#service-task)). A restore task sent down the customer path sticks in
  AWAITING_VERIFICATION until an outside event.
- **A swap is in progress** → the apps offer "continue swap" instead of Resolve, and the swap's commit closes the task;
  the server itself accepts a Resolve mid-swap → [step 6](06-netbox-swap.md).

## 3. Rules, timers and money

- **Resolution gate.** None: any answer of the connection check, or none, resolves. The check runs only for no
  internet and recharge done but no internet.
- **From which states.** TAS accepts Resolve from PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN and
  IN_PROGRESS; Support Resolution OS from any open state.
- **Turnaround flag.** Within turnaround time when resolved at or before the deadline; for a Kapture closure the
  time is the closing time the closure carries.
- **Labels.** Every close here is recorded with the verification method "system verified" and the customer outcome
  "not required", checked or not.
- **Close on delivery.** CLOSED (or UNRESOLVABLE) follows only when the quality signal is delivered.
- **Money.** No payout or charge per service task. Quality OS's resolution-timeliness, long-open and
  customer-rating metrics are three of four in the CSP's quality verdict; one failing metric sets the tier band to
  none, and with it the cycle's bonus is lost ([02-lifecycles.md](../02-lifecycles.md#measures-and-clocks)). A late
  resolution and a deactivation's end both count in long-open (an unresolved close never does: Quality OS
  excludes its subtypes); an unresolvable end never counts as on time. A verdict, and the Bonus it decides, are final once a
  verdict day has taken them; a later change to a row reaches only later verdicts, while the row stays inside the
  metric's lookback. Under the `code default` Quality OS does not send the verdict to Compensation OS at all
  ([Bonus hand-off](../02-lifecycles.md#measures-and-clocks)). The rating comes only after the legacy record
  resolves, and is credited to whichever CSP holds the customer then ([step 7](07-reopen-and-after.md),
  ISS-SERVICE-61 (Critical)). The Technician App tells the Technician each Resolve earns ₹20,
  which nothing in the code read pays ([01-actions.md](../01-actions.md#technician)). Customer compensation
  follows the legacy record, not this step ([step 7](07-reopen-and-after.md)).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Subtypes checked | No internet and recharge done but no internet (code) | Code change, Support Resolution OS | Which resolutions get any check |
| Check result gates resolution | No (rule in Support Resolution OS) | Code change | Whether a failed check keeps the task open |
| States Resolve is allowed from | Four, including PENDING_ACCEPTANCE (rule in TAS) | Code change | Whether a visit must precede Resolve |
| Quality pass marks | 80% within turnaround time, at least 10 due; long-open 48 hours, at most 2, judged from 10 tasks; four metrics passing for compliant (code defaults) | Deploy setting, Quality OS | How resolutions turn into the quality verdict |
| Scoring exclusion list | Television camera, adapter, recharge expired (`code default`) | Deploy setting, Quality OS | Which tasks count; any unresolvable end of a listed subtype costs nothing |
| Unresolvable ends in long-open | Counted as breaches unless excluded: long-open reads only the resolution time (rule in Quality OS) | Code change, Quality OS | Whether a deactivation, or any new unresolvable end for a scored subtype, costs the CSP its bonus |
| Metric lookbacks | Resolution timeliness and long-open each count back a configured number of days from each daily snapshot (no `code default`) | Deploy setting, Quality OS | How many verdicts one late or long-open task can count in |
| Cycle-closed emission switch | Off (`code default`; remote flag) | Deploy setting, Quality OS | Whether any verdict reaches Compensation OS and so the Bonus |
| Resolution message to the legacy tickets service | None today | Code change | Whether the customer hears a CSP resolution |

## 5. Upstream, downstream and interfaces

- **Feeds it:** steps 3 and 6; Kapture; Connection Lifecycle OS.
- **Why it exists** (`inferred`): to close the case and score the CSP on time to fix.
- **Depends on it:** step 7 (reopens and the rating), Quality OS, Compensation OS through the quality verdict.
- **Systems touched:** CSP app, Technician App, CSP gateway, TAS, Support Resolution OS, the Connection
  Validation Service (not in the snapshot), Quality OS, CSP notification service, legacy tickets service, Kapture, newer record service.
- **Other workflows:** CSP quality and earnings (bonus); the Netbox recovery folder's deactivations end open service
  tasks. Full list: core §8.
- **Precedents.** The Netbox recovery folder's photo review completes a pickup only on a Wiom Ops verdict; install
  verification has a review window. On the legacy side, the ping completion check already confirms supply-down and
  recharge-done closures by the Netbox's ping, at resolve and 2 and 24 hours later, but only in Kapture's status: the
  legacy record and the service task do not wait for it
  ([Legacy service record](../02-lifecycles.md)). Support Resolution OS's own connection check runs at Resolve, for the no-internet subtypes only.
- **Precedent for proving a visit.** The install task already proves a visit with the customer's word: the task
  completion handshake. The customer reads the happy code to the Technician, who enters it in the Technician App or
  the CSP app; TAS asks the booking service whether it matches, and only a match moves the install task on. When the
  task names a Technician, TAS refuses any other Technician. The booking service makes the code, one per booking; TAS's
  own issue step does nothing. So a restore visit would need its own code. The handshake's known weakness: after the
  booking service's 24-hour auto-verify, any code passes (ISS-INSTALL-10 (Critical)). No restore path in TAS, the
  CSP app or the Technician App asks for a code. Detail: the address-to-install folder's
  [Technician actions](../../address-to-install/01-actions.md#technician).

## 6. Design hazards

- ISS-SERVICE-01 · Resolve closes the service task on the CSP's word, whatever the check says · must not pay,
  reward or score on RESOLVED without a real gate.
- ISS-SERVICE-07 · closes with no check are recorded as system verified · must not weight a resolution by its
  verification method.
- ISS-SERVICE-03 · a Kapture closure scores the turnaround time on a caller-supplied time · must not extend the
  external-time path.
- ISS-SERVICE-02 · Support Resolution OS's closure and system-check routes accept any caller · must not add
  closures without an identity check.
- ISS-SERVICE-66 · a connection deactivation's unresolvable end counts as a long-open breach against the CSP 48
  hours after classification, whatever the cause, for every subtype outside the exclusion list · must not add an unresolvable end for a scored subtype (customer
  unreachable, say) without keeping such ends out of long-open.

## 7. Unknowns

- Whether the newer record service carries every Kapture closure, and whether anything tells the legacy record of a
  CSP resolve: [core §9](../00-core.md).
- What the Connection Validation Service checks. Settles: that service's code.
