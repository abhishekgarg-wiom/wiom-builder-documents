# Step 1 · Problem raised

Workflow step 1 of 7 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

**Entry.** A customer has no internet, slow internet or drops. They type it in the customer app's chat, call the
helpline, or the Wiom CX team takes it on a call and logs it in Kapture.

| Exit | Who acts | Record | Next |
|---|---|---|---|
| A record in the CSP queue | Customer in chat, or the Wiom CX team | Legacy service record: (new) → OPEN | step 2 |
| A recently resolved record reopened | Customer in chat ("same issue") | Legacy service record: RESOLVED, CLOSED → OPEN | step 7 |
| Plan expired | Booking service | none; the session is deleted | recharge (other workflow) |
| An open record found | Booking service | none; the customer is shown the open record | waits on that record (steps 3, 4) |
| Fixed by self-help, or the session runs out | Customer | none | ends |
| A helpline call | IVR service, Kapture, legacy tickets service | Legacy service record: (new) → OPEN through the Kapture webhook | step 2 only in the CSP queue, with a title in the title map |

**Owners of the truth here.** The booking service owns the chat session; the legacy tickets service owns the record and
mirrors it in Kapture. Support Resolution OS knows nothing until step 2.

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant APP as Customer app chat
    participant BK as Booking service
    participant CL as Chat intent classifier
    participant LG as Legacy tickets service
    participant PG as Router outage detection
    participant KP as Kapture
    participant SR as Support Resolution OS
    CU->>APP: types the problem
    APP->>BK: chat text
    BK->>CL: classify
    CL-->>BK: internet problem
    BK->>BK: Chat session: (new) → A
    alt plan expired
        BK->>CU: recharge prompt; session deleted
    else plan active
        BK->>LG: newest open record for the account
        alt open internet record
            LG-->>BK: record and its turnaround time
            BK->>CU: open-record message; session deleted
            BK->>LG: IVR PIN trigger
            LG->>CU: IVR PIN (if IVR PINs are shown) and a contact card
        else none open
            BK->>LG: record resolved in the last 2 days
            alt resolved record updated within 48 hours
                BK->>CU: same issue? (step 7)
            else none
                BK->>PG: last ping of the Netbox
                alt pinged within 10 minutes
                    BK->>CU: what is the problem?
                else no ping or error
                    BK->>CU: is your Netbox on?
                end
                CU->>APP: create the record
                APP->>BK: create, with the problem
                BK->>LG: new record, CSP queue, chat source
                Note over LG: Legacy service record: (new) → OPEN
                LG->>KP: create the record
                LG->>SR: intake notice (step 2)
                LG->>CU: record created, with a 4- or 24-hour turnaround time
            end
        end
    end
```

Actions:
1. The customer takes Customer app chat: report an internet problem ([01-actions.md](../01-actions.md#customer)).
   The booking service asks the chat intent classifier, then runs the plan-active, open-record, recently-resolved
   and ping gates in one request.
2. On the ping gate the customer gets either the problem choice or the Netbox question, and self-help steps.
3. The customer takes Customer app chat: create the record. The booking service sends the legacy tickets service a record
   typed by the problem (supply down to the service type, frequent disconnection to the others type), in the CSP
   queue, and deletes the session.
4. The legacy tickets service writes the record, creates it in Kapture, sends the intake notice to Support Resolution OS,
   schedules a one-time TAT breach message, and messages the customer.

Business branches:
- **Plan expired** → a recharge prompt; no record. The customer's recharge belongs to other workflows.
- **Open record found** → the customer sees it, with the CSP's contact; no new record.
- **Resolved record updated in the last 48 hours** → "same issue?" → [step 7](07-reopen-and-after.md).
- **Fixed by self-help** → no record.
- **Wiom CX team logs it in Kapture** → Kapture: create an internet-problem record, then Kapture: move to the CSP
  queue ([01-actions.md](../01-actions.md#wiom-cx-team)); the intake notice goes out on the move → step 2.
- **Helpline call** → the IVR service routes the call by its helpline call flow, in code: for a customer whose
  install is complete it checks, in order, the CSP's block status, the install grace period, high-pain routing, the
  plan, the Netbox's ping, the Outage flag and an open record ([terminology](../SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md#1-rules-and-timers)).
  The stage it ends at picks, from queue data, the call queue and the half-record's title, folder and queue. For every
  stage but unregistered it raises a Kapture half-record through the newer record service; the legacy tickets
  service's Kapture webhook turns it into a legacy record like any other, and it reaches step 2 only in the CSP queue
  ([01-actions.md](../01-actions.md#customer)). A failed lookup routes the call as unregistered and raises nothing
  (ISS-SERVICE-68 (Medium)). When the webhook creates a record in the call-centre queue with an existing-customer
  disposition and it is still there 2 hours later, the legacy tickets service closes it with no service task, and
  nothing tells the customer
  ([Legacy service record](../02-lifecycles.md), OPEN → CLOSED).
- **Internet-down conversion** → a second write for the same call, by settings, with no agent. The IVR service has a
  route, named and shaped for a call provider, that takes a call's id; nothing in the code read calls it. It finds
  that call in its call log, takes the record id the call's half-record got back, and sends the newer record service
  a second half-record with that id: the title, folder and queue from the internet-supply-down row of the queue
  data (its first entry, whatever the call count), status open, its do-not-send-webhook flag off, and marked
  eligible for full conversion. No call-flow stage routes to that row; in the IVR service's code, only this route reads it. A call the log does not hold is
  refused; a call with no half-record yet goes with no record id. What the newer record service does with either,
  and whether that row names the CSP queue and a title in the title map, are UNKNOWN (§7). The route checks no caller
  (ISS-SERVICE-09 (Critical)).

```mermaid
sequenceDiagram
    participant CU as Customer
    participant IVR as IVR service
    participant DS as Device-status route
    participant NR as Newer record service
    participant KP as Kapture
    participant LG as Legacy tickets service
    CU->>IVR: calls the helpline
    IVR->>IVR: booking, plan, CSP block status, install date
    alt CSP blocked, or inside the 5-day install grace period
        Note over IVR: that check's stage
    else past the grace period
        IVR->>NR: caller's latest record, by phone number
        IVR->>IVR: high-pain routing on its own call log
        alt high pain (open record past the high-pain age, fifth call today, fifth call day in a week)
            Note over IVR: a high-pain stage
        else plan inactive
            Note over IVR: plan-inactive stage, with that stage's call count
        else plan active
            IVR->>DS: Netbox ping and Outage flag
            Note over IVR: pinging, Outage (with today's Outage calls), or a stage by open record and its age
        end
    end
    IVR-->>CU: the call queue the stage's data names
    IVR->>NR: half-record with the stage's settings
    NR-->>KP: half-record (path UNKNOWN)
    KP->>LG: webhook
    Note over LG: Legacy service record: (new) → OPEN; only the CSP queue goes on to step 2
    opt internet-down conversion (a call provider's route; caller UNKNOWN)
        IVR->>NR: same record id, internet-supply-down settings, open, eligible for full conversion
        Note over NR,LG: what follows is UNKNOWN; reaches step 2 only in the CSP queue with a mapped title
    end
```

- **Outage hand-off** → none. Router outage detection's Outage check works per CSP, not per zone: every 15
  minutes it compares the CSP's pinging Netboxes with an earlier window and records an Outage when enough of them
  drop ([terminology](../SERVICE-TASK-TO-RESOLUTION-TERMINOLOGY.md#1-rules-and-timers)). It keeps the Outage and its
  list of Netboxes, sends each customer on that list a WhatsApp notice at detection and again at recovery, and ends
  the Outage when 90% recover. Its only outbound messages are those customer notices: it tells neither the CSP nor
  the Wiom CX team, and no chat gate reads it, so a customer inside a known Outage still raises a record. The
  legacy tickets service reads a per-Netbox outage flag from a device-status route (code not in the snapshot) and
  never uses it; Wiom Hub's network diagnostics read the same route and do not show the flag. The IVR service reads
  an Outage flag from a device-status route of its own (code also not in the snapshot) and, for a caller whose Netbox
  does not ping, routes the call to its Outage stage, ignoring an Outage sized tiny; that call still raises a
  half-record.

## 3. Rules, timers and money

- **Who gets the chat flow.** Free text goes through the booking service's enhanced chat (on by `code default`),
  which classifies it with a language model; the internet-problem intent, a customer state of active, active with a
  pickup raised, or inactive after expiry, and an app at or above the chat version gate start the flow. Any later
  free text ends the flow: the booking service deletes the session.
- **Gate order.** Plan active, then open record, then recently resolved, then ping, then problem choice. The flow
  stops at the first gate that sends a message.
- **Open record.** The legacy tickets service returns the newest record that is open, or resolved within 2 days; the gate
  counts it only for the service or others type and one of two internet subtypes.
- **Ping.** The Netbox's last ping within the ping recency (10 minutes, code default). Any error counts as no ping.
- **Record type.** Supply down is the service type; frequent disconnection is the others type. Both go to the CSP
  queue. Only the CSP queue sends an intake notice.
- **Customer turnaround time.** 4 hours (service type) or 24 hours (others type), shown at creation; the legacy
  system sends one TAT breach message if the record is still OPEN then. It is not the service task's deadline.
- **IVR PIN.** The open-record message carries an IVR PIN only when one is shown ([IVR PIN](../02-lifecycles.md#ivr-pin)); otherwise the
  customer gets only the contact card with a real number.
- **Session.** 60 minutes after the last update (code default); free text, a gate stop or a created record deletes
  it.
- **Money.** None moves in this step.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Chat version gate | 3042 (code default) | Deploy setting, booking service | Which apps get the flow |
| Enhanced chat | On (`code default`) | Deploy setting, booking service | Whether a language model classifies free text first |
| IVR connection flag | Off (`code default`); the test cohort gets IVR PINs either way | Deploy setting, IVR service | Whether the customer gets an IVR PIN or only a real number |
| Recently-resolved window | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting, booking service | Whether "same issue?" is offered |
| Ping recency | [clocks](../02-lifecycles.md#measures-and-clocks); ping mode actual (code default), or set to force a pass or a fail | Deploy setting, booking service | Which customers get the Netbox question |
| Chat session life | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting, booking service | When an idle flow expires |
| Gate messages and buttons | Rows in the message orchestrator's workflow table (UNKNOWN in code) | Data change | What the customer is told and offered |
| Customer turnaround time | 4 or 24 hours (code) | Code change, legacy tickets service | What the customer is promised |
| Problem to record type | Supply down to the service type; frequent disconnection to the others type (code) | Code change, booking service | Which subtype and deadline the service task gets |

## 5. Upstream, downstream and interfaces

- **Feeds it:** the customer's problem; the customer state from the booking service.
- **Why it exists** (`inferred`): to filter out expired plans, duplicates and problems self-help can fix before a
  CSP is sent.
- **Depends on it:** step 2 (the intake notice), step 7 (the same-issue reopen).
- **Systems touched:** customer app, booking service, chat intent classifier, message orchestrator (renders
  messages), legacy tickets service, Kapture, router outage detection (ping), IVR service, Support Resolution OS.
- **Other workflows:** recharge (expired plan); Outage (none today); the Netbox recovery folder's legacy pickup
  records share the legacy tickets service. Full list: core §8.
- **Precedents.** In the chat, the same-issue reopen and the open-record check are the only checks that stop a second
  record. The helpline counts repeats but stops no record: high-pain routing sends a caller with a fifth call today,
  a fifth call day in a week or an old open record to its own stage, counted per calling number over calls only, and
  every call still raises a half-record (what the newer record service does with repeats is UNKNOWN). The
  internet-down conversion (§2) already turns a call's half-record into an open record by settings, with no agent: a
  design that raises a helpline record in the CSP queue would extend it rather than add a path. A design for
  repeat contacts would extend or reconcile that count, keyed per connection across chat, Kapture and calls.
  Support Resolution OS's reopen and submission counts, and the legacy reopen count, are the other repeat counts
  ([step 7](07-reopen-and-after.md#5-upstream-downstream-and-interfaces)). Router outage detection already keeps, per CSP, which Netboxes dropped together and messages
  their customers; a design that links records to an Outage would key on the CSP and that Netbox list, not a zone.

## 6. Design hazards

- ISS-SERVICE-09 · the legacy tickets service's open-record fetch, IVR PIN trigger, resolve route and Kapture webhook,
  and the IVR service, take no identity · must not add actions there without an identity check.
- ISS-SERVICE-10 · the contact card gives the customer the CSP Admin's or owner's real number · must not assume
  numbers stay hidden.

## 7. Unknowns

- Which service serves the ping gate's route (no snapshot repo defines it)? Settles: the deployed router outage
  detection branch.
- The helpline half-record's title, folder and queue, and the call queue, for each call-flow stage, and what the
  newer record service does with it on the way to Kapture. Settles: the IVR service's queue data and the newer record
  service's code.
- The internet-down conversion: which call provider calls it and on what event, what "full conversion" does to the
  record, and whether the internet-supply-down row names the CSP queue and a title in the title map. Settles: the
  call provider's set-up, the newer record service's code and the IVR service's queue data.
- Which service serves the IVR service's device-status route, and how it decides an Outage flag and its size.
  Settles: that service's code.
- The message wording and buttons for each gate. Settles: the message orchestrator's workflow table.
