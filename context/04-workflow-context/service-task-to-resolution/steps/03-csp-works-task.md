# Step 3 · CSP works the task

Workflow step 3 of 7 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

**Entry.** Restore task: PENDING_ACCEPTANCE, after step 2; the CSP owner and Admins have a push and a card.

| Exit | Who acts | Restore task (TAS) | Next |
|---|---|---|---|
| Resolve tapped | CSP owner, Admin or Technician | Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS → AWAITING_VERIFICATION | step 4 |
| Swap started | CSP owner, Admin or Technician | no move; Swap mirror: (new) → REQUESTED | step 6 |
| Taken away | Support Resolution OS | Restore task: PENDING_ACCEPTANCE, ACCEPTED, ASSIGNED_TECHNICIAN, IN_PROGRESS, AWAITING_VERIFICATION → CANCELLED | step 5 |
| Closed elsewhere | Wiom CX team, Connection Lifecycle OS | COMPLETED or CANCELLED | step 4 |

**Owners of the truth here.** TAS owns who holds the task inside the CSP and its urgency. Support Resolution OS
still holds the service task at ASSIGNED and learns nothing of what the CSP does here.

## 2. Flow

```mermaid
sequenceDiagram
    participant CSP as CSP owner or Admin
    participant APP as CSP app
    participant GW as CSP gateway
    participant TAS
    participant TECH as Technician
    participant IVR as IVR service
    participant CU as Customer
    CSP->>APP: open the restore task
    APP->>GW: task detail and timeline
    GW->>TAS: restore tasks for the token's CSP
    alt send to team, picking self
        CSP->>APP: send to team (self)
        APP->>GW: accept
        GW->>TAS: accept
        Note over TAS: Restore task: PENDING_ACCEPTANCE → ACCEPTED
    else send to team, picking a member
        CSP->>APP: send to team (member)
        APP->>GW: accept, then name the member
        Note over TAS: Restore task: PENDING_ACCEPTANCE → ACCEPTED, then ACCEPTED → ASSIGNED_TECHNICIAN
        TAS-->>TECH: push, task named to you
        TAS-->>IVR: member named (wiring UNKNOWN)
    end
    Note over TAS: first response recorded inside TAS only
    opt calls
        CSP->>APP: call the customer
        alt IVR PIN read back (IVR connection flag on, or test cohort)
            APP->>IVR: masked number
            IVR-->>CU: call
            CU->>IVR: key in the IVR PIN
            IVR-->>TECH: call to the named member, else the CSP owner
        else no IVR PIN (main path: the flag is off by code default)
            APP->>GW: the customer's own number
            APP-->>CU: direct call
        end
    end
    opt urgency timers
        TAS->>TAS: Restore urgency: NORMAL → URGENT, then OVERDUE
        Note over APP: card line turns urgent or overdue
    end
    opt take back
        CSP->>APP: change the member
        Note over TAS: Restore task: ASSIGNED_TECHNICIAN → ACCEPTED
    end
```

Actions:
1. The CSP owner or an Admin opens the restore task from the card or the push
   ([01-actions.md](../01-actions.md#csp-owner)).
2. With a team, they take CSP app: send to team and pick themselves or a member; a solo CSP's main button is
   CSP app: Resolved, which accepts and resolves in one tap (step 4), but it can also take CSP app: add a team
   member from the task and then send the task to that member.
3. A named Technician sees the card in the Technician App and can resolve from there
   ([01-actions.md](../01-actions.md#technician)).
4. The CSP or Technician calls the customer; the customer can call back with the IVR PIN.
5. TAS's urgency timers and nudges change the card line; nothing else moves.

Business branches:
- **Change the member or take back** → Restore task: ASSIGNED_TECHNICIAN → ACCEPTED, and a new member if picked.
- **Netbox is faulty** → [step 6](06-netbox-swap.md).
- **No action until the first-response window** → [step 5](05-escalation.md).
- **Kapture closure, connection deactivated, or a reopen of the same record** → [step 4](04-resolve-and-close.md).
- **The CSP needs Wiom** → CSP app: open Help from the task: a trust-line call or a report page outside the code
  read; nothing ties either to the task.

## 3. Rules, timers and money

- **Who can act.** Any token whose CSP matches the task's CSP; TAS never checks the named member, and the app
  checks no role. An Admin who resolves is recorded as "other".
- **What first response means.** TAS counts the first action from PENDING_ACCEPTANCE (accept, name a member,
  Resolve), but never sends it out, so Support Resolution OS keeps the service task ASSIGNED and its first-response
  timer counts as if nothing happened. Both ends are built (TAS declares the event, Support Resolution OS subscribes,
  stamps it and skips tier 0 on it); only TAS's outbox listener for it is missing.
- **Urgency.** TAS marks URGENT at the deadline less the urgent buffer and OVERDUE at the deadline plus the Overdue
  Time Buffer: 1 hour and 0 (`code default`), so a task turns overdue at the deadline itself. TAS reads both values
  as durations with no unit: a bare number an environment sets is milliseconds, not hours. A task that returns to
  work after the deadline turns overdue at once, whatever the buffer. Once marked, a restore task keeps its mark:
  TAS has no path back to Restore urgency: NORMAL in the code read. Nudges at 30 minutes (pending) and 15 minutes
  (working) (code defaults) change only the card line. All run on TAS's restore scheduler (on by code default).
- **What the visiting member is told.** The CSP app shows a recharge-expired task's "visit anyway" notice and an
  adapter task's kit list; the Technician App shows neither (ISS-SERVICE-57 (Medium)). A Technician's feed lists
  only the tasks named to them, so a take-back silently removes the card.
- **Not live in the apps.** Start work, diagnose, escalate and the customer check exist in TAS but no live app
  sends them: the CSP app's diagnose sheet has no control that opens it, and the Technician App's has no caller.
  TAS allows diagnose only from IN_PROGRESS (which no live app reaches); it takes a Netbox and one of
  four Netbox fault codes (malfunction, power failure, physical damage, firmware); TAS stores them and emits an event
  nothing consumes. It has no wiring or installation fault and moves nothing in Support Resolution OS.
- **Calls.** Both apps ask for an IVR PIN while their app IVR flag is on (`code default`), and get one only where
  IVR PINs are shown ([IVR PIN](../02-lifecycles.md#ivr-pin)). On the main path, then, both apps dial the customer's own number, and the
  customer's calls are not bridged.
- **Money.** No per-task payout or charge exists; only the quality verdict, through the tier band and so the bonus, depends on
  this work ([step 4](04-resolve-and-close.md)). A Wiom Hub swap made during the case is the exception: when custody holds
  the new Netbox IDLE and ever deployed (or CUSTODIED with the custodied carry-fee switch on), it leaves carry fee
  charging the CSP for the Netbox at the home ([step 6](06-netbox-swap.md#3-rules-timers-and-money)).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Urgent buffer, Overdue Time Buffer | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting, TAS | When the card turns urgent or overdue |
| Nudges | [clocks](../02-lifecycles.md#measures-and-clocks) | Deploy setting, TAS | Card reminders |
| Restore scheduler | On (code default); a different flag from TAS's per-task scheduler, off by code default, that other task families' badges need (terminology) | Deploy setting, TAS | Whether urgency timers fire at all |
| IVR connection flag | Off (`code default`); the test cohort gets IVR PINs either way | Deploy setting, IVR service | Whether IVR PINs and masked calls work |
| App IVR flag | On (`code default`), in both apps | Remote config | Whether the apps ask for an IVR PIN at all |
| One-tap accept and resolve | Rule in the CSP app | App release | The easiest path is to resolve without a visit |
| Member check on restore actions | None (rule in TAS) | Code change | Who can act on a named task |

## 5. Upstream, downstream and interfaces

- **Feeds it:** step 2.
- **Why it exists** (`inferred`): lets the CSP route the visit inside its team.
- **Depends on it:** step 4 (the resolver), step 5 (first response), step 6 (the swap entry).
- **Systems touched:** CSP app, Technician App, CSP gateway, TAS, CSP notification service, IVR service.
- **Other workflows:** delegation and badges are shared with pickup and install tasks; the Netbox recovery folder's
  step 2 describes the same naming pattern for pickups. Full list: core §8.
- **Precedents.** The install module checks that the acting Technician is the named one; restore does not. The
  install task's task completion handshake proves the visit with the customer's happy code; no restore path has one
  ([step 4](04-resolve-and-close.md#5-upstream-downstream-and-interfaces)).

## 6. Design hazards

- ISS-SERVICE-08 · TAS checks the CSP, not the named Technician, and the CSP gateway's restore reads trust a path
  CSP id or no token · must not rely on naming to limit who acts or sees customer data.
- ISS-SERVICE-10 · the customer's raw number reaches both apps · must not assume masked calling hides numbers.
- ISS-SERVICE-01 · Resolve is allowed straight from PENDING_ACCEPTANCE ([step 4](04-resolve-and-close.md)) · must
  not treat an accepted or named task as a visit.

## 7. Unknowns

- Does the IVR service receive member-named and take-back events? It has a route for them, but no subscription is in
  the code read. Settles: the routing registry's data.
- Who allocates IVR PINs for restore tasks? Nothing in the code read calls the IVR service's allocate route.
  Settles: code outside the snapshot.
