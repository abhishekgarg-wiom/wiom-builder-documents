# Step 7 · Reopen, rating and after close

Workflow step 7 of 7 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

**Entry.** Service task: RESOLVED or CLOSED (step 4); or Legacy service record: RESOLVED after a Kapture
closure; and the customer's internet is, or is not, back.

| Exit | Who acts | Record | Next |
|---|---|---|---|
| Rated and closed | Customer | Legacy service record: RESOLVED, OPEN → CLOSED | ends |
| Reopened by the customer in chat | Customer | Legacy service record: RESOLVED, CLOSED → OPEN; Service task: (new) → INTAKE | step 2 |
| Reopened by the Wiom CX team | Wiom CX team | as above | step 2 |
| Nothing happens | — | the legacy record stays OPEN or RESOLVED; the service task stays CLOSED | ends |

**Owners of the truth here.** The legacy tickets service owns reopen and close of what the customer sees; Support Resolution
OS creates a new service task for each reopen and links it; the customer backend owns the compensation message.

## 2. Flow

```mermaid
sequenceDiagram
    participant CU as Customer
    participant APP as Customer app
    participant BK as Booking service
    participant LG as Legacy tickets service
    participant CB as Customer backend
    participant SR as Support Resolution OS
    participant QO as Quality OS
    opt Wiom CX team resolved the record
        LG->>CU: resolved message, rating link
        LG->>CB: record resolved
        CB->>CU: apology push, quoting extra internet hours (service type)
    end
    alt customer rates
        CU->>APP: stars and a reason
        APP->>CB: rating (account and record from the request)
        CB->>QO: rating, through the CSP gateway, saved or not (current CSP and latest connection only)
        APP->>LG: close
        Note over LG: Legacy service record: RESOLVED, OPEN → CLOSED
    else same issue, record updated within 48 hours
        CU->>APP: report an internet problem
        APP->>BK: chat text
        BK->>CU: same issue?
        CU->>APP: same issue
        APP->>BK: reopen
        Note over BK: Chat session: C_ASK_SAME → TICKET_CREATE
        BK->>LG: reopen, chat source
        Note over LG: Legacy service record: RESOLVED → OPEN, priority high
        LG->>SR: intake notice, as call centre
        Note over SR: Service task: (new) → INTAKE, a reopen when inside 48 hours of the last resolution
        LG->>CU: reopened, with the IVR PIN
    else Wiom CX team reopens in Kapture
        LG->>LG: Legacy service record: CLOSED → OPEN
        LG->>SR: intake notice, as call centre
    end
```

Actions:
1. When the legacy record resolves (a Kapture closure), the customer gets a "resolved" message with a rating link,
   and, for a service-type record, an apology push from the customer backend quoting extra internet hours.
2. The customer can take Customer app: rate the resolution ([01-actions.md](../01-actions.md#customer)); the
   legacy record closes after the rating saves.
3. If the internet is still down, the customer reports it again in chat: the recently-resolved gate offers "same
   issue?", and a yes reopens the legacy record. A message button can also reopen it directly.
4. The legacy tickets service sends Support Resolution OS an intake notice for every reopen; Support Resolution OS creates a
   new service task, linked to the earlier one when inside the reopen window, and step 2 runs again.

Business branches:
- **CSP resolved, legacy record still OPEN** → no rating link and no "resolved" message; a new chat report finds the
  open record and shows it, so the customer cannot raise a new one ([step 1](01-problem-raised.md)).
- **Reopen after 48 hours from chat** → refused with a message; the customer must raise a new problem. The chat
  can still offer "same issue?" first, because its gate counts from the record's last update, not its resolution
  (ISS-SERVICE-63 (Medium)).
- **Rating a reopened record** → the close takes any status but CLOSED, so a rating from an older message closes a
  reopened (OPEN) legacy record while the reopen's service task stays open.
- **Direct reopen button** → sends no source; the legacy tickets service's default source carries the same 48-hour window.
- **"Still facing the issue" button** → posts the customer's reply and asks for a message workflow; nothing in the
  code read reopens the record (ISS-SERVICE-59 (Medium)).
- **Customer recharges** → no service record closes: the recharge message in the snapshot closes only pickup and
  cash-collection records (an older message that would close all records of a type has no sender in the snapshot).

## 3. Rules, timers and money

- **Reopen window.** 48 hours from the legacy record's resolution for chat and internal sources (code); Support
  Resolution OS's own reopen window is 48 hours from the last service task's resolution (code default), and only
  then links the new task.
- **A reopen is a new service task.** It gets its own deadline and executor; its resolution minutes count from the
  first task's intake. The old task's state does not move.
- **Every reopen reaches Support Resolution OS**, whatever the record's type or queue, as call-centre intake.
- **Rating.** Required: a star and a reason. The close that follows takes a record in any status but CLOSED. The
  customer backend takes the account and the record from the request, and forwards every post to Quality OS, saved
  or not, without the record or task, against the customer's current CSP and latest connection. Each post counts
  once more in the CSP's customer-rating metric, part of the quality verdict that sets the tier band and so the bonus
  (ISS-SERVICE-61 (Critical)).
- **Compensation.** On a service-type record resolving, the customer backend matches the hours from creation to
  resolution against the resolution buckets (database data) and sends an apology quoting extra internet hours, and
  can issue a coupon. It counts the customer's service-type records in the current plan cycle: one record picks the
  single-record buckets, more than one the repeat buckets, and the count also decides whether another apology coupon
  is given. Its entitlement-extension call (a plan extension in code) is commented out, so it adds no hours. The
  legacy tickets service's shared library holds an older extension path (single record in the plan cycle, under 29
  days in total), but on an older record model that the current legacy service record never enters, and nothing in
  the snapshot calls it. So no path in the code read applies the hours the apology quotes, for any bucket
  (ISS-SERVICE-23 (High)). Both follow the legacy record, not the service task.
- **Quality.** Each service task, reopens included, gets its own resolution score row scored only on its own turnaround flag;
  Quality OS ignores the reopen flag, the lineage and the reopen count ([02-lifecycles.md](../02-lifecycles.md#measures-and-clocks)).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Legacy reopen window | 48 hours (code), chat and internal sources only | Code change, legacy tickets service | Which reopens are allowed |
| Support Resolution OS reopen window | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting | Which new tasks are linked as reopens |
| Resolution buckets | Database data (UNKNOWN) | Data change | Hours promised to the customer |
| Entitlement-extension call | Commented out in the customer backend (removed in code); the legacy library's older path has no caller | Code change | Whether the customer gets the promised hours |
| Rating closes the record | Rule in the customer app | App release | The only customer-driven close |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 4.
- **Why it exists** (`inferred`): lets a customer whose problem came back reach the CSP again, and closes the loop
  on what the customer sees.
- **Depends on it:** step 2 (reopens), Quality OS (ratings, reopen rows).
- **Systems touched:** customer app, booking service, legacy tickets service, Kapture, customer backend, CSP gateway,
  Quality OS, Support Resolution OS, the message orchestrator.
- **Other workflows:** recharge (closes open records; entitlement extension belongs with customer access, which no
  service-task code calls). Full list: core §8.
- **Precedents.** Staff's bulk outage-compensation plan (netbox-recovery terminology) is the one route in the code
  read that gives a customer compensation: free plan days for an outage, through the same plan activation as a
  recharge, tied to no legacy record or service task. It gives days, not the resolution bucket's hours, so the
  apology's hours stay unapplied (ISS-SERVICE-23 (High)); a design that applies them could reuse that activation.
  Which folder owns the route is an open owner question. The Netbox recovery folder's legacy pickup record has the
  same reopen-in-Kapture path. Repeat counts in the code read: the customer backend's per-plan-cycle count
  of the customer's service-type records (it picks the compensation buckets); Support Resolution OS's reopen count
  along a lineage, sent to Quality OS, which ignores it, and its submission count per task, raised only by field
  intake's de-duplication ([02-lifecycles.md](../02-lifecycles.md#service-task--support-resolution-os)); the legacy
  reopen count per record, with each reopen's source and time; and the IVR service's per-number call counts behind
  high-pain routing ([step 1](01-problem-raised.md#5-upstream-downstream-and-interfaces)). No interface in the
  inventory shows the second, third or fourth to the CSP or the Wiom CX team.

## 6. Design hazards

- ISS-SERVICE-09 · the booking service's reopen route reopens any record for any account, and the legacy routes
  take no identity · must not treat a reopen as the customer's act.
- ISS-SERVICE-61 · the customer backend takes a rating's account from the request, counts every post, and credits
  the customer's current CSP · must not pay, reward or gate on ratings without an identity check, one rating per
  record and the CSP that worked it.
- ISS-SERVICE-01 · a false resolution comes back as a reopen with a new deadline, after the first was scored on
  time · must not count reopens as new faults without the lineage.

## 7. Unknowns

- The bucket values. Settles: the customer backend's and the legacy system's data.
- Does the legacy rating service change the record? Settles: that service's code (not in the snapshot).
- Which chat messages carry the reopen and rating buttons, and what the "still facing the issue" workflow sends:
  [core §9](../00-core.md).
