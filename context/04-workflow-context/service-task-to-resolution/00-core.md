# Service Task to Resolution · Core

**Status:** DRAFT · **As of:** 2026-10-14 · Read with `../USING-WORKFLOW-CONTEXT.md`.

## 1. Purpose and outcomes

A customer's internet problem, raised in the customer app's chat, by a helpline call or through the Wiom CX team,
becomes a service task for the connection's CSP; the CSP or a Technician works it, may swap the Netbox, and
resolves it, or the case escalates (and passes to the platform only with a hand-off limit of 2 or less). This folder covers the inventory slugs
`restore-flow`, `restore-escalation-ladder`, `netbox-swap`, `swap-self-attestation-escape` and the service part of
`technician-job-execution`. Outage detection is out, except where it touches one customer's request (§8). Staff can
also swap a customer's Netbox from Wiom Hub; that swap sits outside the service task and outside Netbox custody
([step 6](steps/06-netbox-swap.md)).

Three records hold one problem and nothing reconciles them: the **legacy service record** (legacy tickets service, mirrored
in Kapture: what the customer and the Wiom CX team see), the **service task** (Support Resolution OS: the case, its
deadline and its quality score) and the **restore task** (TAS: the card the CSP works).

**Working looks like:** the customer raises the problem once and is told who will come; the CSP gets one task,
fixes the fault and resolves it; the customer is told and can confirm or reopen; a stalled case reaches someone who
acts; the CSP is scored on real fixes.

**Failing looks like:** the case reaches nobody (refused or redirected at intake, held by an exiting CSP, or
orphaned by auto-reassignment; given to the platform only with a hand-off limit of 2 or less); the CSP resolves
without fixing and is scored on time; the customer never hears of the resolution, or is promised compensation that
never comes; the CSP is never told it was escalated or taken over.

## 2. Actors

What each actor can do, when, and what they are told: [01-actions.md](01-actions.md).

| Actor | Interfaces | What they gain or lose |
|---|---|---|
| [Customer](01-actions.md#customer) | Customer app chat and rating screen; helpline call; IVR call with an IVR PIN; messages | Internet back; an apology quoting extra internet hours for the service failure, which no code in the snapshot applies (the only compensation route in the code read is staff's bulk outage-compensation plan, in plan days: [step 7](steps/07-reopen-and-after.md)); loses time when the case reaches nobody |
| [CSP owner](01-actions.md#csp-owner) | CSP app (home feed card, restore drilldown, team sheet, Netbox swap screens, Help page, quality screen); pushes; calls | No payout or charge per task, except that a Wiom Hub swap made for the case can leave it paying carry fee for the Netbox at the home and facing a recall it cannot meet, when custody holds that Netbox IDLE and ever deployed, or CUSTODIED with the custodied carry-fee switch on (off by `code default`) ([step 6](steps/06-netbox-swap.md#3-rules-timers-and-money)); its quality verdict counts resolutions within turnaround time, long-open tasks (a connection deactivation's ends included, outside the excluded subtypes) and customer ratings, and sets its tier band: one failing metric loses the cycle's bonus once the verdict reaches Compensation OS. The quality screen shows the counts, never which tasks |
| [Admin](01-actions.md#admin) (manager, manager plus) | CSP app, as the owner | None of its own: acts for the owner |
| [Technician](01-actions.md#technician) | Technician App (feed, restore drilldown, swap screens); pushes; calls | Nothing recorded; a celebration screen on Resolve |
| [Wiom CX team](01-actions.md#wiom-cx-team) | Kapture; calls; Wiom Hub's customer detail page: network diagnostics, the customer's chat and the Netbox swap (which team uses them is UNKNOWN) | — |
| [Platform executor](01-actions.md#platform-executor) (team UNKNOWN) | None; no case reaches it on the main path | — |

## 3. Systems and interfaces

```mermaid
flowchart LR
  CUST([Customer]) --> CAPP[Customer app]
  CUST --> PHONE[Helpline and IVR calls]
  CSP([CSP owner or Admin]) --> CSPAPP[CSP app]
  TECH([Technician]) --> TAPP[Technician App]
  CX([Wiom CX team]) --> KAP[Kapture]
  CX --> HUB[Wiom Hub]
  HUB -- "chat messages, read only" --> MSG
  HUB -- "Netbox ping status" --> PING
  HUB -- "device data, speed test, Wi-Fi switches" --> RM
  HUB -- "Netbox swap, typed identifiers" --> INV[Inventory system]
  INV -- "change the Netbox" --> RM
  INV -- "device swapped" --> LIN[Legacy installation service]

  CAPP -- "chat text, create, same issue" --> BK[Booking service]
  BK -- "classify chat text" --> CLS[Chat intent classifier]
  BK -- "last ping of the Netbox" --> PING[Router outage detection]
  BK -- "fetch open or resolved record, create, reopen" --> LEG[Legacy tickets service]
  CAPP -- "close after rating, direct reopen" --> LEG
  CAPP -- "rating, masked number" --> CB[Customer backend]
  CB -- "masked number" --> IVR[IVR service]
  CAPP -- "self-help and reply messages" --> MSG[Message orchestrator]
  BK -- "gate messages" --> MSG
  KAP -- "create, resolve, reopen, retitle" --> LEG
  LEG -- "records and status" --> KAP
  KAP -. "closure, title change, UNKNOWN path" .-> NEW[Newer record service]
  PHONE -- "internet down, IVR PIN" --> IVR
  CPRV[Call provider] -. "internet-down conversion, by call id; caller UNKNOWN" .-> IVR
  IVR -- "half-record for Kapture, and its internet-down conversion; caller's latest record" --> NEW
  IVR -. "Netbox ping and Outage flag, serving service UNKNOWN" .-> PING
  NEW -. "half-record, UNKNOWN path" .-> KAP
  LEG -- "intake notice for new and reopened records" --> SR[Support Resolution OS]
  NEW -- "Kapture closure, title change" --> SR
  LEG -- "customer messages" --> MSG
  LEG -- "record resolved" --> CB
  LEG -- "IVR PIN fetch" --> IVR
  SR -- "latest connection" --> CLO[Connection Lifecycle OS]
  SR -- "task created, resolved, escalated, reassigned, takeover" --> TAS[TAS]
  TAS -- "system check, restore task completed" --> SR
  SR -- "connection check" --> CHK[Connection Validation Service]
  SR -- "quality signal, breach signal" --> QO[Quality OS]
  SR -- "swap request, status, retry, self-attest" --> AC[Asset Custody OS]
  AC -- "swap committed or failed" --> SR
  AC -- "replace the Netbox" --> RM[Netbox remote service]
  AC -- "liveness check" --> CHK
  AC -- "swap committed" --> QO
  CLO -- "connection deactivated" --> SR
  CLO -- "deactivation started" --> AC
  QO -. "cycle verdict and tier band, only with the emission switch on" .-> COMP[Compensation OS]
  GW -- "latest daily quality snapshot" --> QO
  CSPAPP --> GW[CSP gateway]
  TAPP --> GW
  GW -- "accept, name, take back, Resolve, reads" --> TAS
  GW -- "swap steps" --> SR
  CB -- "rating" --> GW
  GW -- "rating" --> QO
  TAS -- "restore events" --> NOT[CSP notification service]
  NOT -- "pushes" --> CSPAPP
  NOT -- "pushes" --> TAPP
  GW -- "IVR PIN, masked call" --> IVR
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
  S2 -->|unknown title| REF([Refused: no service task, nobody told])
  S2 -.->|blank title, or unknown title with shadow mode on| RED([Redirected, nobody works it])
  S2 -.->|system anomaly, no sender today| PLAT([Platform executor, no work surface])
  S2 -->|exiting CSP: no restore task| ORPH
  S2 --> S3[3 CSP works the task]
  S3 -.->|faulty Netbox, swap flag on| S6[6 Netbox swap]
  S3 -.->|staff swap in Wiom Hub, no flag| HUBSW([Netbox changed; custody and task unchanged])
  S6 -->|committed| S4[4 Resolve and close]
  S6 -->|failed or rejected| S3
  S3 --> S4
  S3 -.->|escalation timers fire| S5[5 Escalation and takeover]
  S5 -->|reassigned, card cancelled| ORPH([Nobody works it])
  S5 -.->|hand-off limit, only if set to 2 or less| PLAT
  ORPH -.->|Kapture closure or connection deactivated| S4
  PLAT -.->|Kapture closure or connection deactivated| S4
  S4 -->|connection deactivated| UNR([Unresolvable])
  S4 --> CLOSED([Service task closed, legacy record may stay open])
  CLOSED --> S7[7 Reopen, rating, after close]
  S7 -->|reopen| S2
  S7 --> RATED([Rated, legacy record closed])
```

## 5. Problem router

| If the problem is about… | Actor section | Lifecycle | Read steps |
|---|---|---|---|
| Marked resolved while the internet is still down, or closed with no visit, or resolution times too short to be real | [Customer](01-actions.md#customer), [CSP owner](01-actions.md#csp-owner) | Service task, System check result, Customer check result, Restore task | 4, 3, 7 |
| The CSP resolved, but the customer's record stays open and no rating comes | [Customer](01-actions.md#customer) | Legacy service record, Service task | 4, 7 |
| A task escalated, reassigned or taken over without the CSP knowing, or one that vanished or shows resolved though nothing was done | [CSP owner](01-actions.md#csp-owner) | Service task, Assignment, Restore task, Restore urgency | 5, 3 |
| Cases stuck with nobody working them: after auto-reassignment, a refused title, an exiting CSP, or a failed swap; or a platform task, reached only with a hand-off limit of 2 or less (the platform executor sees nothing, now or later) | [CSP owner](01-actions.md#csp-owner), [Platform executor](01-actions.md#platform-executor) | Service task, Assignment, Restore task | 5, 2, 6 |
| A Technician acting on a task named to someone else, or a task taken back from a Technician without a word | [Technician](01-actions.md#technician) | Restore task | 3, 4 |
| The Wiom CX team closed it in Kapture, but a Technician was still sent | [Wiom CX team](01-actions.md#wiom-cx-team) | Service task, Legacy service record | 4, 1 |
| A problem raised that never reached any CSP, duplicate records or tasks, a customer who keeps calling, or many records from one Outage (each its own card) | [Wiom CX team](01-actions.md#wiom-cx-team) | Legacy service record, Chat session, Service task | 2, 1 |
| The customer cannot reach whoever is coming, or numbers are exposed | [Customer](01-actions.md#customer) | IVR PIN, Restore task | 3, 1 |
| A Netbox swap: "escalated to Wiom ops" with nobody holding it, stuck or not verified, committed but not working, self-attested, the old Netbox's hand-back, or a swap done in Wiom Hub that custody and a later pickup never saw, and the carry fee or recall the CSP can then get for the Netbox at the home | [CSP owner](01-actions.md#csp-owner), [Technician](01-actions.md#technician), [Wiom CX team](01-actions.md#wiom-cx-team) | Netbox swap, Swap check result, Swap mirror, Netbox custody | 6, 5 |
| A CSP's quality verdict, tier band, breach count, customer rating or bonus moved by service tasks; a stalled task that counts against no one; a task ended by a deactivation that counts against the CSP; whether a correction can still reach a cycle's bonus; what the CSP sees of its quality | [CSP owner](01-actions.md#csp-owner) | Service task | 4, 5, 7 |
| The customer was promised extra hours that never came | [Customer](01-actions.md#customer) | Legacy service record | 7 |
| A reopen refused, a fresh task instead of the old one, or a "still facing the issue" tap that changed nothing | [Customer](01-actions.md#customer) | Chat session, Legacy service record, Service task | 7, 1 |
| A lapsed plan, an ended connection, a missed ISP renewal or an expired recharge still sends the CSP, with or without a "visit anyway" notice | [CSP owner](01-actions.md#csp-owner) | Connection, Chat session, Service task | 2, 1, 3 |
| What can the customer see of their own past problems? | [Customer](01-actions.md#customer) | Legacy service record | 1, 7 |
| What can the CSP or an Admin see of their own past restore work? | [CSP owner](01-actions.md#csp-owner) | Restore task | 3, 4 |
| What can a Technician see of their own past work? | [Technician](01-actions.md#technician) | Restore task | 3, 4 |
| What can the Wiom CX team see of past records and their outcome? | [Wiom CX team](01-actions.md#wiom-cx-team) | Legacy service record | 1, 4 |
| Where is a service task's history, and its restore task's? | [CSP owner](01-actions.md#csp-owner) | Service task, Restore task | 2, 5, 4 |
| Where is a legacy service record's history? | [Wiom CX team](01-actions.md#wiom-cx-team) | Legacy service record | 1, 7 |
| Where is a Netbox swap's history? | [CSP owner](01-actions.md#csp-owner) | Netbox swap | 6 |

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
3. **The ladder rides on schedulers with on-off settings.** Every escalation timer sits on Support Resolution OS's
   task scheduler (on by code default) and the TAT breach timer on its callback scheduler (off by code default);
   with a scheduler's setting off, the code arms none of its timers. TAS's card marks run on TAS's own restore
   scheduler (on by code default), not on the TAS scheduler other task families' badges need. See [step 5](steps/05-escalation.md).
4. **When it runs, the ladder takes work away and gives it to nobody.** First response never reaches Support
   Resolution OS, so tier 0 fires on any unresolved task; auto-reassignment cancels the CSP's card and names no
   one; the platform executor has no surface, and on the main path nothing reaches it: no sender produces the
   system-anomaly class, and no hand-off reaches the code-default hand-off limit. See [step 5](steps/05-escalation.md).
5. **Routing trusts the newest connection.** Intake takes the customer's latest connection in any state and treats
   access as enabled; only the chat's plan-expired gate filters. The blocked and blocked-by-supply branches are
   written behind that fixed state (the second sends the case to the platform executor), and Support Resolution OS
   only logs the access change it already receives. See [step 2](steps/02-service-task-created.md).
6. **Titles decide everything.** The Kapture or chat title sets class, subtype, deadline and executor. On the main
   path an unknown title gets no service task, and nothing tells anyone. See [step 2](steps/02-service-task-created.md).
7. **Money flows only through quality, but for one swap.** No payout or charge per task: Compensation OS reads no
   service-task, restore or swap event. The exception is a Wiom Hub swap's carry fee (item 8). The turnaround flag and breach signal feed two
   of four quality metrics, and the customer's rating of the legacy record feeds a third; the verdict sets the tier
   band, and one failing metric loses the cycle's bonus, provided Quality OS sends the verdict to Compensation OS (a
   remote flag, off by `code default`). A task counts in the first two only once a signal has made its
   row, so under the code default a task that stays open costs the CSP nothing, while one a connection deactivation
   ends unresolvable counts as a long-open breach whoever caused it, unless Quality OS excludes its subtype (ISS-SERVICE-66). A verdict and its bonus are final once a verdict day takes them. A CSP's Resolve produces no rating link, so only Kapture-resolved records
   are rated; the customer backend takes a rating's account from the request, counts every post and credits the
   customer's current CSP (ISS-SERVICE-61). Customer compensation follows the legacy record: the customer backend
   announces it, and no code in the snapshot applies the hours it quotes. The only route in the code read that gives a
   customer compensation is staff's bulk outage-compensation plan: free plan days, tied to no legacy record or service task. See
   [step 4](steps/04-resolve-and-close.md), [step 5](steps/05-escalation.md), [step 7](steps/07-reopen-and-after.md).
8. **Two swaps; only the app swap is a resolution.** A committed app swap resolves the task; it commits on a ping,
   on the CSP's self-attestation, or automatically at the exhaust cap, and it moves custody of two Netboxes. Its entry
   is a remote flag, off by `code default`, and the checks behind every commit run on Asset Custody OS's callback
   scheduler, also off by `code default`. Wiom Hub's swap needs only a staff permission, so on the main path it is the
   only swap; it resolves nothing and never reaches Asset Custody OS. Custody keeps the removed Netbox on the
   connection and the new one in the CSP's stock, so a later pickup names the removed Netbox (ISS-SERVICE-65). When
   custody holds the new Netbox IDLE and ever deployed, or CUSTODIED while the custodied carry-fee switch is on (off
   by `code default`), carry fee also charges the CSP daily for the Netbox at the home, and the carry-fee cap recall
   sends it to a hand-back the CSP cannot meet, and so to a Path A loss; a new Netbox never installed before costs
   the CSP nothing under the `code default`. See [step 6](steps/06-netbox-swap.md).
9. **Most routes take the caller's word.** Support Resolution OS, TAS, the CSP gateway's restore reads, the legacy
   system and the IVR service check little or no identity (ISS-SERVICE-02, ISS-SERVICE-08, ISS-SERVICE-09).
10. **Information gaps.** The customer is never told who is coming, when, or that the CSP resolved; the CSP is never
    told of an escalation, breach, reassignment or takeover, and sees a cancelled task as resolved; the
    Wiom CX team's Kapture view shows none of the CSP-side state. The Technician who visits is not shown the
    recharge-expired or kit lines the CSP sees. With the IVR connection flag off by `code default`, IVR PINs reach
    only CSPs in the test cohort, so calls on the main path go to real numbers. The apps also promise what no code does: a failed
    swap "escalated to the Wiom ops team" (ISS-SERVICE-46), "Customer says internet is working" on every Kapture
    closure, "The new NetBox is live" after an unchecked commit, ₹20 per resolved task to a Technician; and the swap
    screens stop checking after the first miss. [01-actions.md](01-actions.md) holds the detail.

## 8. Hand-offs with other workflows

Rows name the folder where one exists (netbox-recovery, recharge-to-isp-renewal, address-to-install), else the
inventory slug.

| Direction | Other workflow | What crosses | Record and owner | Step |
|---|---|---|---|---|
| Out | recharge-to-isp-renewal (folder; `renewal-recharge-habit`) | The chat's plan-expired gate sends a customer who raises a problem to recharge, with no record | Chat session | 1 |
| In | recharge-to-isp-renewal (folder; `renewal-recharge-habit`) | Recharge-done and recharge-expired problems arrive as subtypes; a recharge-expired task tells the CSP app, not the Technician App, to visit anyway. The recharge message in the snapshot closes only pickup and cash-collection records; the older message that would close service records has no sender in the snapshot | Legacy service record (legacy tickets service) | 2, 4, 7 |
| Out | `outage-flow` | Nothing from a service task: no gate reads an Outage, so each customer in one raises a record and each record becomes its own service task and card. Router outage detection's Outage check is per CSP, not per zone, and tells only the customers; the IVR service routes a caller whose Netbox does not ping under an Outage flag to its own call-flow stage, which still raises a record; TAS, the CSP gateway and the CSP app already handle an incident card, every service task stores its zone, and Quality OS declares a service-task volume flag, but nothing feeds any of them ([step 2](steps/02-service-task-created.md#5-upstream-downstream-and-interfaces)); the network-outage and telemetry subtypes, which would go to the platform executor, have no sender. Separately, staff can give listed customers a bulk outage-compensation plan (free plan days, defined in netbox-recovery's terminology), tied to no record or task | Service task (Support Resolution OS); plan (customer backend) | 1, 2, 7 |
| Shared | `shifting-flow` (no folder) | The same intake, service task lifecycle and restore task states; shifting ends unresolvable instead of going to the platform | Service task; restore task (TAS) | 2, 5 |
| Shared | `netbox-recovery` (folder) | A committed app swap sends the old Netbox to hand-back; a deactivation start fails a live swap and starts a pickup; a Wiom Hub swap leaves custody, and so a later pickup, on the removed Netbox, and, for a new Netbox IDLE and ever deployed, carry fee and the cap recall on the Netbox at the home; a connection deactivated makes open service tasks unresolvable; both use the legacy tickets service and Kapture | Netbox custody (Asset Custody OS); inventory system's device records and swap audit; connection (Connection Lifecycle OS); legacy records | 4, 6 |
| Shared | `task-delegation`, `threshold-attention-ladder`, `attention-ack` | Naming a member; urgent and overdue marks; unread counts | Restore task (TAS) | 3 |
| Shared | `technician-work-delivery` | The Technician's feed and pushes for restore tasks | Restore task (TAS) | 3, 4 |
| Out | `quality-compliance-ladder`, `bonus-qualification-window`, `earnings-cycle-payout` | The quality and breach signals create the rows resolution timeliness and long-open count (an open task only once breached; a deactivation's unresolvable end, as a long-open breach, unless Quality OS excludes its subtype; an unresolved close never, since Quality OS excludes its three subtypes by `code default`); long-open runs on Quality OS's own 48-hour clock from classification; the customer rating feeds the rating metric, credited to the customer's current CSP; all part of the quality verdict, which sets the tier band Compensation OS pays the bonus on. Quality OS takes the verdict on its configured verdict days from that day's snapshot of the rows as they stand, so a row rewritten before then counts in that cycle. Each verdict is taken once and never re-taken, and Compensation OS keeps one Bonus per CSP per earning period, so a later change reaches only later verdicts, while the row stays inside the metric's lookback (measured from each snapshot, not the cycle). Quality OS sends the verdict to Compensation OS only while its cycle-closed emission switch is on (remote flag, off by `code default`) | Resolution score row (Quality OS); CSP entitlement (Compensation OS) | 4, 5, 7 |
| In | address-to-install (folder; `install-task-lifecycle`) | After install, an internet problem in chat starts step 1's intake (address-to-install holds the chat's after-install view); installation defects exist as a class with a 24-hour deadline, but no title maps to it today | Chat session; Legacy service record (legacy tickets service) | 1, 2 |
| Shared | recharge-to-isp-renewal (folder; ISP renewal) | A connection PAUSED after a missed ISP renewal reads to the customer as supply down. Intake routes it to the same CSP as a restore task (access is read as enabled), beside the open ISP renewal task, and nothing links the two | Connection (Connection Lifecycle OS); customer access (Customer Access Entitlement OS); service task | 1, 2 |
| Out | `netbox-stock-order`, `carry-fee-accrual` | The new Netbox comes from the CSP's stock; after an app swap its carry-fee state is left as it was; after a Wiom Hub swap it stays stock in custody, so carry fee charges it and the cap recall takes it when it is IDLE and ever deployed, or CUSTODIED with the custodied carry-fee switch on (off by `code default`) | Netbox custody; carry fee (Asset Custody OS); carry-fee debit (Compensation OS) | 6 |
| In | `csp-exit-journey`, `platform-initiated-exit` | An exiting CSP gets no new restore task (TAS keeps the exit list in memory), while Support Resolution OS still assigns the service task to it, so nobody works the case | Restore task (TAS); service task (Support Resolution OS) | 2, 5 |
| In | CSP reassignment (no slug) | Nothing today: no code sends the reallocation event, and TAS ignores it | Service task | 5 |

## 9. Unknowns, and where reality may differ

Two record services run side by side: the legacy tickets service (in the snapshot) and a newer record service (not in the
snapshot; System Terminology §9 lists it as the legacy tickets service's active successor) that carries Kapture
closures and title changes, and passes helpline half-records on to Kapture, where the legacy tickets service's webhook
picks them up like any other record. What the newer record service sends decides whether the CSP side ever hears of a
closure by the Wiom CX team.

| Unknown | What it would change | Who or what settles it |
|---|---|---|
| Who works a platform-executor task (owner ruling: UNKNOWN) | Whether takeover is a hand-off or a dead end | The owner |
| What the newer record service sends: every Kapture closure and title change, and anything back to the legacy record when a CSP resolves | Whether CSPs are sent to closed faults, and whether the customer can rate or reopen after a CSP close | That service's code |
| Which team uses Wiom Hub's Network Diagnostics and Customer Chat tabs | Whether a remote check or fix before a CSP visit, and a view of what the chat told the customer, already sit with the team that handles internet problems | The owner |
| What the chat's message workflows hold: which messages carry the reopen and rating buttons, and what the "still facing the issue" workflow offers | Whether the customer can reach a reopen or a rating at all from a given message | The message orchestrator's workflow data |

Step-level unknowns live in each step's §7: the ping route ([step 1](steps/01-problem-raised.md)); IVR PIN
allocation and repointing ([step 3](steps/03-csp-works-task.md)); the connection check ([step 4](steps/04-resolve-and-close.md));
the Netbox remote service after a failed swap ([step 6](steps/06-netbox-swap.md)); compensation buckets ([step 7](steps/07-reopen-and-after.md)).
