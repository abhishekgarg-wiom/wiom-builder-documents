# Service Task to Resolution · Core

**Status:** DRAFT · **As of:** 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`.

## 1. Purpose and outcomes

A customer's internet problem, raised in the customer app's chat, by a helpline call or through the Wiom CX team,
becomes a service task for the connection's CSP; the CSP or a Technician works it, may swap the Netbox, and
resolves it, or the case escalates and may pass to the platform. This folder covers the inventory slugs
`restore-flow`, `restore-escalation-ladder`, `netbox-swap`, `swap-self-attestation-escape` and the service part of
`technician-job-execution`. Outage detection is out, except where it touches one customer's request (§8).

Three records hold one problem and nothing reconciles them: the **legacy service record** (legacy tickets service, mirrored
in Kapture: what the customer and the Wiom CX team see), the **service task** (Support Resolution OS: the case, its
deadline and its quality score) and the **restore task** (TAS: the card the CSP works).

**Working looks like:** the customer raises the problem once and is told who will come; the CSP gets one task,
fixes the fault and resolves it; the customer is told and can confirm or reopen; a stalled case reaches someone who
acts; the CSP is scored on real fixes.

**Failing looks like:** the case reaches nobody (redirected, orphaned, given to the platform); the CSP resolves
without fixing and is scored on time; the customer never hears of the resolution, or is promised compensation that
never comes; the CSP is never told it was escalated or taken over.

## 2. Actors

What each actor can do, when, and what they are told: [01-actions.md](01-actions.md).

| Actor | Interfaces | What they gain or lose |
|---|---|---|
| [Customer](01-actions.md#customer) | Customer app chat and rating screen; helpline call; IVR call with an IVR PIN; messages | Internet back; an apology and, by one path only, an entitlement extension for the service failure, given as extra internet hours; loses time when the case reaches nobody |
| [CSP owner](01-actions.md#csp-owner) | CSP app (home feed card, restore drilldown, team sheet, Netbox swap screens); pushes; calls | No payout per task; its quality verdict, and so bonus eligibility, counts resolutions within turnaround time, long-open tasks and customer ratings |
| [Admin](01-actions.md#admin) (manager, manager plus) | CSP app, as the owner | None of its own: acts for the owner |
| [Technician](01-actions.md#technician) | Technician App (feed, restore drilldown, swap screens); pushes; calls | Nothing recorded; a celebration screen on Resolve |
| [Wiom CX team](01-actions.md#wiom-cx-team) | Kapture; calls | — |
| [Platform executor](01-actions.md#platform-executor) (team UNKNOWN) | None | — |

## 3. Systems and interfaces

```mermaid
flowchart LR
  CUST([Customer]) --> CAPP[Customer app]
  CUST --> PHONE[Helpline and IVR calls]
  CSP([CSP owner or Admin]) --> CSPAPP[CSP app]
  TECH([Technician]) --> TAPP[Technician App]
  CX([Wiom CX team]) --> KAP[Kapture]

  CAPP -- "chat text, create, same issue" --> BK[Booking service]
  BK -- "classify chat text" --> CLS[Chat intent classifier]
  BK -- "last ping of the Netbox" --> PING[Router outage detection]
  BK -- "fetch open or resolved record, create, reopen" --> LEG[Legacy tickets service]
  CAPP -- "close after rating, direct reopen" --> LEG
  CAPP -- "rating" --> CB[Customer backend]
  KAP -- "create, resolve, reopen, retitle" --> LEG
  LEG -- "records and status" --> KAP
  KAP -. "closure, title change, UNKNOWN path" .-> NEW[Newer record service]
  PHONE -- "internet down, IVR PIN" --> IVR[IVR service]
  IVR -- "half-record for Kapture" --> NEW
  NEW -. "half-record, UNKNOWN path" .-> KAP
  LEG -- "intake notice for new and reopened records" --> SR[Support Resolution OS]
  NEW -- "Kapture closure, title change" --> SR
  LEG -- "customer messages" --> MSG[Message orchestrator]
  LEG -- "record resolved" --> CB
  LEG -- "IVR PIN fetch" --> IVR
  SR -- "latest connection" --> CLO[Connection Lifecycle OS]
  SR -- "task created, resolved, escalated, reassigned, takeover" --> TAS[TAS]
  TAS -- "system check, restore task completed" --> SR
  SR -- "connection check" --> CHK[Connection Verification Service]
  SR -- "quality signal, breach signal" --> QO[Quality OS]
  SR -- "swap request, status, retry, self-attest" --> AC[Asset Custody OS]
  AC -- "swap committed or failed" --> SR
  AC -- "replace the Netbox" --> RM[Remote router service]
  AC -- "liveness check" --> CHK
  AC -- "swap committed" --> QO
  CLO -- "connection deactivated" --> SR
  CLO -- "deactivation started" --> AC
  QO -- "quality verdict" --> COMP[Compensation OS]
  CSPAPP --> GW[CSP gateway]
  TAPP --> GW
  GW -- "accept, name, take back, Resolve, reads" --> TAS
  GW -- "swap steps" --> SR
  CB -- "rating" --> GW
  GW -- "rating" --> QO
  TAS -- "restore events" --> NOT[CSP notification service]
  NOT -- "pushes" --> CSPAPP
  NOT -- "pushes" --> TAPP
  CSPAPP -- "masked call" --> IVR
  TAPP -- "masked call" --> IVR
  TAS -. "member named, wiring UNKNOWN" .-> IVR
```

## 4. Journey

```mermaid
flowchart TD
  START([Customer has an internet problem]) --> S1[1 Problem raised]
  S1 -->|plan expired| RECH([Recharge prompt])
  S1 -->|open record| SHOWN([Shown the open record])
  S1 -->|fixed by self-help| FIX([No record])
  S1 -->|same issue| S7
  S1 --> S2[2 Service task created]
  S2 -->|unknown title| RED([Redirected, nobody works it])
  S2 -->|system anomaly| PLAT([Platform executor, no work surface])
  S2 --> S3[3 CSP works the task]
  S3 -->|faulty Netbox| S6[6 Netbox swap]
  S6 -->|committed| S4[4 Resolve and close]
  S6 -->|failed or rejected| S3
  S3 --> S4
  S3 -.->|timers, if they run| S5[5 Escalation and takeover]
  S5 -->|reassigned, card cancelled| ORPH([Nobody works it])
  S5 -.->|hand-off limit, only if set to 2 or less| PLAT
  ORPH -.->|Kapture closure or connection ended| S4
  PLAT -.->|Kapture closure or connection ended| S4
  S4 -->|connection ended| UNR([Unresolvable])
  S4 --> CLOSED([Service task closed, legacy record may stay open])
  CLOSED --> S7[7 Reopen, rating, after close]
  S7 -->|reopen| S2
  S7 --> RATED([Rated, legacy record closed])
```

## 5. Problem router

| If the problem is about… | Actor section | Lifecycle | Read steps |
|---|---|---|---|
| The customer says it was marked resolved but the internet is still down | [Customer](01-actions.md#customer) | Service task, System check result | 4, 3, 7 |
| The CSP resolved, but the customer's record stays open and no rating comes | [Customer](01-actions.md#customer) | Legacy service record, Service task | 4, 7 |
| Tasks closed with no visit, or resolution times too short to be real | [CSP owner](01-actions.md#csp-owner) | Restore task, System check result | 4, 3 |
| A task escalated although the CSP accepted it in time | [CSP owner](01-actions.md#csp-owner) | Service task, Assignment | 5, 3 |
| A restore task vanished from the CSP's list, or shows resolved though nothing was done | [CSP owner](01-actions.md#csp-owner) | Restore task | 5, 4 |
| Cases stuck with nobody working them after escalation or takeover | [Platform executor](01-actions.md#platform-executor) | Service task, Assignment | 5, 2 |
| A Technician acting on a task named to someone else, or seeing other CSPs' customers | [Technician](01-actions.md#technician) | Restore task | 3 |
| The Wiom CX team closed it in Kapture, but a Technician was still sent | [Wiom CX team](01-actions.md#wiom-cx-team) | Service task, Legacy service record | 4, 1 |
| Duplicate records or tasks for one customer | [Customer](01-actions.md#customer) | Legacy service record, Chat session, Service task | 1, 2 |
| A problem raised never reached any CSP | [Wiom CX team](01-actions.md#wiom-cx-team) | Service task | 2, 1 |
| The customer cannot reach whoever is coming, or numbers are exposed | [Customer](01-actions.md#customer) | IVR PIN, Restore task | 3, 1 |
| A failed swap "escalated to Wiom ops" that nobody holds, or a swap that verified but still shows not verified | [Technician](01-actions.md#technician) | Netbox swap, Swap check result, Swap mirror | 6, 5 |
| A Netbox swap stuck in progress, and the CSP cannot resolve | [CSP owner](01-actions.md#csp-owner) | Swap mirror, Netbox swap | 6 |
| A swap committed but the new Netbox does not work, or self-attestation abuse | [CSP owner](01-actions.md#csp-owner) | Netbox swap, Swap check result | 6 |
| The old Netbox after a swap: hand-back, loss or carry fee | [CSP owner](01-actions.md#csp-owner) | Netbox custody | 6 |
| A CSP's quality verdict, breach count or bonus moved by service tasks | [CSP owner](01-actions.md#csp-owner) | Service task | 4, 5 |
| The customer was promised extra days that never came | [Customer](01-actions.md#customer) | Legacy service record | 7 |
| A reopen refused, or a fresh task instead of the old one | [Customer](01-actions.md#customer) | Chat session, Legacy service record, Service task | 7, 1 |
| A customer with a lapsed plan or an ended connection still raises tasks | [Customer](01-actions.md#customer) | Connection, Chat session | 1, 2 |
| Many customers raise records during an area outage | [Customer](01-actions.md#customer) | Chat session, Service task | 1, 2 |
| The CSP never hears of an escalation, a breach or a takeover | [CSP owner](01-actions.md#csp-owner) | Restore urgency, Service task | 5, 3 |

## 6. Entities and their states

States, transitions and measures: [02-lifecycles.md](02-lifecycles.md).

| Entity | Status fields (owning system) | Steps |
|---|---|---|
| Service task | [Service task](02-lifecycles.md#service-task) · Assignment · Swap mirror (Support Resolution OS) | 2 to 7 |
| Restore task | [Restore task](02-lifecycles.md#restore-task) · Restore urgency · System check result · Customer check result (TAS) | 2 to 6 |
| Legacy service record | [Legacy service record](02-lifecycles.md) (legacy tickets service) | 1, 4, 7 |
| Chat session | [Chat session](02-lifecycles.md#chat-session) (booking service) | 1, 7 |
| IVR PIN | [IVR PIN](02-lifecycles.md#ivr-pin) (IVR service) | 2, 3 |
| Netbox swap | [Netbox swap](02-lifecycles.md#netbox-swap) · Swap check result (Asset Custody OS) | 6 |
| Netbox | [Netbox custody](02-lifecycles.md#netbox) (Asset Custody OS) | 6 |
| Connection | [Connection](02-lifecycles.md#connection) (Connection Lifecycle OS) | 2, 4, 6 |

## 7. What drives behaviour

1. **Three records, no reconciliation.** The legacy record, the service task and the restore task each move on their
   own events; a CSP's Resolve never reaches the legacy record, so the customer and the CSP see different ends. See
   [step 4](steps/04-resolve-and-close.md).
2. **Resolution is the CSP's word.** Resolve resolves whatever the connection check says, checks only two subtypes,
   and is allowed straight from a new task; every close is recorded as system verified (ISS-SERVICE-01,
   ISS-SERVICE-07). See [step 4](steps/04-resolve-and-close.md).
3. **The ladder may not run.** Every escalation timer sits on a scheduler that prod config turns off; only the
   TAT breach signal and TAS's card marks are certain. See [step 5](steps/05-escalation.md).
4. **When it runs, the ladder takes work away and gives it to nobody.** First response never reaches Support
   Resolution OS, so tier 0 fires on any unresolved task; auto-reassignment cancels the CSP's card and names no
   one; the platform executor has no surface, and with the code-default hand-off limit no hand-off reaches it. See [step 5](steps/05-escalation.md).
5. **Routing trusts the newest connection.** Intake takes the customer's latest connection in any state and treats
   access as enabled; only the chat's plan-expired gate filters. See [step 2](steps/02-service-task-created.md).
6. **Titles decide everything.** The Kapture or chat title sets class, subtype, deadline and executor; an unknown
   title is redirected and nobody is told. See [step 2](steps/02-service-task-created.md).
7. **Money flows only through quality.** No payout or charge per task. The turnaround flag and breach signal feed two
   of four quality metrics, and the customer's rating of the legacy record feeds a third; the verdict sets bonus
   eligibility. A CSP's Resolve produces no rating link, so only Kapture-resolved records are rated. Customer compensation follows the legacy record and is
   announced but not applied by the customer backend. See [step 4](steps/04-resolve-and-close.md),
   [step 7](steps/07-reopen-and-after.md).
8. **A swap is a resolution.** A committed swap resolves the task; it commits on a ping, on the CSP's
   self-attestation, or automatically at 20 minutes, and it moves custody of two Netboxes. See
   [step 6](steps/06-netbox-swap.md).
9. **Most routes take the caller's word.** Support Resolution OS, TAS, the CSP gateway's restore reads, the legacy
   system and the IVR service check little or no identity (ISS-SERVICE-02, ISS-SERVICE-08, ISS-SERVICE-09).
10. **Information gaps.** The customer is never told who is coming, when, or that the CSP resolved; the CSP is never
    told of an escalation, breach, reassignment or takeover, and sees a cancelled task as resolved; the
    Wiom CX team's Kapture view shows none of the CSP-side state. The apps also promise what no code does: a failed
    swap "escalated to the Wiom ops team" (ISS-SERVICE-46), "Customer says internet is working" on every Kapture
    closure, "The new NetBox is live" after an unchecked commit, ₹20 per resolved task to a Technician; and the swap
    screens stop checking after the first miss. [01-actions.md](01-actions.md) holds the detail.

## 8. Hand-offs with other workflows

Rows name the folder where one exists (netbox-recovery, recharge-to-isp-renewal, address-to-install), else the
inventory slug.

| Direction | Other workflow | What crosses | Record and owner | Step |
|---|---|---|---|---|
| Out | recharge-to-isp-renewal (folder; `renewal-recharge-habit`) | The chat's plan-expired gate sends a customer who raises a problem to recharge, with no record | Chat session | 1 |
| In | recharge-to-isp-renewal (folder; `renewal-recharge-habit`) | Recharge-done and recharge-expired problems arrive as subtypes. The recharge message in the snapshot closes only pickup and cash-collection records; the older message that would close service records has no sender in the snapshot | Legacy service record (legacy tickets service) | 2, 4, 7 |
| Out | `outage-flow` | Nothing today: no gate reads an outage, so each customer in an area outage raises a record; network-outage and telemetry subtypes, if a title carried them, go to the platform executor | Service task (Support Resolution OS) | 1, 2 |
| Shared | `shifting-flow` (no folder) | The same intake, service task lifecycle and restore task states; shifting ends unresolvable instead of going to the platform | Service task; restore task (TAS) | 2, 5 |
| Shared | `netbox-recovery` (folder) | A committed swap sends the old Netbox to hand-back; a deactivation start fails a live swap and starts a pickup; a connection ending makes open service tasks unresolvable; both use the legacy tickets service and Kapture | Netbox custody (Asset Custody OS); connection (Connection Lifecycle OS); legacy records | 4, 6 |
| Shared | `task-delegation`, `threshold-attention-ladder`, `attention-ack` | Naming a member; urgent and overdue marks; unread counts | Restore task (TAS) | 3 |
| Shared | `technician-work-delivery` | The Technician's feed and pushes for restore tasks | Restore task (TAS) | 3, 4 |
| Out | `quality-compliance-ladder`, `bonus-qualification-window`, `earnings-cycle-payout` | The quality and breach signals feed resolution timeliness; long-open runs on Quality OS's own 48-hour clock from classification; the customer rating feeds the rating metric; all part of the quality verdict that sets bonus eligibility | Resolution ledger (Quality OS); CSP entitlement (Compensation OS) | 4, 5 |
| In | address-to-install (folder; `install-task-lifecycle`) | After install, an internet problem in chat starts step 1's intake (address-to-install holds the chat's after-install view); installation defects exist as a class with a 24-hour deadline, but no title maps to it today | Chat session; Legacy service record (legacy tickets service) | 1, 2 |
| Shared | recharge-to-isp-renewal (folder; ISP renewal) | A connection PAUSED after a missed ISP renewal reads to the customer as supply down. Intake routes it to the same CSP as a restore task (access is read as enabled), beside the open ISP renewal task, and nothing links the two | Connection (Connection Lifecycle OS); customer access (Customer Access Entitlement OS); service task | 1, 2 |
| Out | `netbox-stock-order`, `carry-fee-accrual` | The new Netbox comes from the CSP's stock; its carry-fee state is left as it was | Netbox custody | 6 |
| In | `csp-exit-journey`, `platform-initiated-exit` | An exiting CSP gets no new restore task (TAS keeps the exit list in memory) | Restore task (TAS) | 2 |
| In | CSP reassignment (no slug) | Nothing today: no code sends the reallocation event, and TAS ignores it | Service task | 5 |

## 9. Unknowns, and where reality may differ

Two record services run side by side: the legacy tickets service (in the snapshot) and a newer record service (not in the
snapshot) that carries Kapture closures and title changes, and passes helpline half-records on to Kapture, where the
legacy tickets service's webhook picks them up like any other record. Which one each path really uses decides whether the CSP
side ever hears of a closure by the Wiom CX team.

| Unknown | What it would change | Who or what settles it |
|---|---|---|
| Is Support Resolution OS's task scheduler on in prod (Parameter Store can override prod config)? | Whether the escalation ladder and platform takeover happen at all | Parameter Store; the scheduler's schedule group |
| The live first-response window, hand-off window, hand-off limit, maximum escalations and de-duplication window | When tier 0 fires and whether takeover is reachable | Parameter Store |
| Who works a platform-executor task (owner ruling: UNKNOWN) | Whether takeover is a hand-off or a dead end | The owner |
| Is the newer record service live (System Terminology §9 lists the legacy tickets service's successor as active, from its commit history), and does it send every Kapture closure and title change? | Whether CSPs are sent to closed faults | Its code, routing and logs |
| Does anything tell the legacy record or the customer when a CSP resolves? | Whether the customer can rate or reopen after a CSP close | The newer record service's code |
| Can outside callers reach Support Resolution OS, TAS, the legacy tickets service and the IVR service? | How far every trust gap reaches | Network policy |

Step-level unknowns live in each step's §7: the ping route ([step 1](steps/01-problem-raised.md)); urgency timers
and IVR PINs ([step 3](steps/03-csp-works-task.md)); the connection check ([step 4](steps/04-resolve-and-close.md));
the swap flag ([step 6](steps/06-netbox-swap.md)); compensation ([step 7](steps/07-reopen-and-after.md)).
