# Step 2 · Pickup assignment

Workflow step 2 of 8 · Status: DRAFT · As of: 2026-10-07

## 1. Boundary

- **Entry:** TAS receives *Netbox entered recovery* from Asset Custody OS, naming the Netbox, the CSP, the last
  connection, the recovery start and the ₹200 value. It follows Netbox custody: DEPLOYED → CUSTOMER_RECOVERY_PENDING
  ([step 1](01-pickup-raised.md)) or a Wiom Ops user's Netbox custody: LOST, WRITTEN_OFF → CUSTOMER_RECOVERY_PENDING
  (Blocked pickup correction).
- **Opens:** Pickup task: (new) → PENDING_PICKUP for the CSP the signal names, with Pickup badge: NORMAL and no
  member named. Its deadline is the recovery start plus the pickup window (prod UNKNOWN).
- **Exit:** Pickup task: PENDING_PICKUP → IN_PROGRESS when the CSP or an Admin acknowledges. Step 3 follows.
- **Exits with no field work:** Pickup task: PENDING_PICKUP → CANCELLED (rescue, supersede or report unable),
  Pickup task: PENDING_PICKUP → FAILED (the timed loss), or Pickup task: PENDING_PICKUP → COMPLETED (a warehouse
  return or custody scan): see [step 3](03-field-recovery.md) and [step 8](08-after-recovery.md).
- **Who owns the truth here:** TAS (task state, deadline, named member, badge); Asset Custody OS (recovery start,
  ₹200 value, loss clock); Compensation OS (the payout the task shows); the CSP gateway (what each app may see);
  the Unified Attention Framework (the home-screen banners).

## 2. Flow

Diagram A: the task opens and the CSP acts.

```mermaid
sequenceDiagram
  participant ACO as Asset Custody OS
  participant TAS as TAS
  participant NS as CSP notification service
  actor CSP as CSP or Admin
  participant APP as CSP app
  participant GW as CSP gateway
  participant CO as Compensation OS
  actor MEM as Named member
  ACO->>TAS: Netbox entered recovery
  alt open task for the same Netbox and connection
    TAS->>TAS: drops the repeat
  else open task for the same Netbox on another connection
    TAS->>TAS: supersede, old Pickup task: PENDING_PICKUP → CANCELLED, then goes on
  end
  TAS->>TAS: looks up customer and place
  TAS->>TAS: Pickup task: (new) → PENDING_PICKUP, deadline is recovery start plus window
  TAS->>NS: pickup task created
  NS->>CSP: one push to Owner, Manager Plus and Manager users
  TAS->>TAS: asks for badge timers, skipped while its scheduler is off
  CSP->>APP: CSP app: open the pickup
  APP->>GW: task detail
  GW->>CO: payout amount
  GW-->>APP: customer, place, deadline, payout line, ₹200 warning
  alt take it
    APP->>TAS: CSP app: start
    TAS->>TAS: Pickup task: PENDING_PICKUP → IN_PROGRESS
  else name a member
    APP->>TAS: CSP app: name a member, acknowledging if still pending
    TAS->>NS: task assigned
    NS->>MEM: push to the named member only
  else report unable
    APP->>TAS: CSP app: report unable
    TAS->>TAS: Pickup task: PENDING_PICKUP, IN_PROGRESS → CANCELLED
    TAS->>ACO: task cancelled, CSP reported unable
    ACO->>ACO: Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST, step 6
  else let it sit
    Note over TAS: Deadline passes. Pickup badge stays NORMAL. Nothing escalates.
  end
```

Diagram B: the task ends with no field work, or a Wiom Ops user reopens a lost Netbox.

```mermaid
sequenceDiagram
  actor OPS as Wiom Ops user
  participant HUB as Wiom Hub
  participant ACO as Asset Custody OS
  participant CLO as Connection Lifecycle OS
  participant TAS as TAS
  actor CSP as CSP or Admin
  opt customer recharges or cancels
    ACO->>TAS: Netbox rescued
    TAS->>TAS: Pickup task: PENDING_PICKUP, IN_PROGRESS, VERIFICATION_PENDING → CANCELLED
    Note over CSP: No push. The pickup leaves the open list.
  end
  opt Blocked pickup correction
    OPS->>HUB: Wiom Hub: Blocked pickup correction
    HUB->>ACO: check eligibility
    ACO->>CLO: connection state
    ACO->>TAS: open task for this Netbox
    ACO-->>HUB: eligible or the reason not
    OPS->>HUB: confirm
    HUB->>ACO: confirm, with the user email as operator
    ACO->>ACO: Netbox custody: LOST, WRITTEN_OFF → CUSTOMER_RECOVERY_PENDING, fresh recovery start
    ACO->>TAS: Netbox entered recovery, as in diagram A
  end
```

Actions:

1. TAS checks for an open task on the Netbox, looks up the customer, and makes Pickup task: (new) →
   PENDING_PICKUP for the signal's CSP.
2. The CSP notification service pushes the new task to the CSP's Owner, Manager Plus and Manager users.
3. The CSP or an Admin takes CSP app: open the pickup; the CSP gateway adds the payout amount from Compensation OS.
4. The CSP or an Admin takes CSP app: start, and TAS makes Pickup task: PENDING_PICKUP → IN_PROGRESS (step 3).
5. Or the CSP or an Admin takes CSP app: name a member: the app acknowledges first, then TAS records the member,
   and the CSP notification service pushes to that member alone.

What each actor sees and can do: [01-actions.md](../01-actions.md#csp-owner).

Business branches:

- **Supersede:** a new recovery start for a Netbox whose open task names an older connection; the rule sits on
  Pickup task: (new) → PENDING_PICKUP in [02-lifecycles.md](../02-lifecycles.md#pickup-task).
- **Name a member:** the task goes to IN_PROGRESS with the member named; the member works it in step 3.
- **Report unable:** Pickup task: PENDING_PICKUP, IN_PROGRESS → CANCELLED and Netbox custody:
  CUSTOMER_RECOVERY_PENDING → LOST at once. The charge follows in [step 6](06-csp-money.md).
- **Let it sit:** nothing happens at the deadline. The task stays open until a rescue, a warehouse return, a
  custody scan or the timed loss. A Wiom Ops mark lost does not close it, if prod settings let Wiom Ops mark a
  Netbox in CUSTOMER_RECOVERY_PENDING lost (Wiom Hub offers no button for it): TAS ignores that loss reason, and a
  later scan completes the task with no payout behind it.
- **Rescue:** the customer recharges or cancels; TAS cancels the task as rescued. Rules: [step 5](05-pickup-called-off.md).
- **Blocked pickup correction:** a Wiom Ops user reopens a LOST or WRITTEN_OFF Netbox whose connection is still
  PENDING_DEACTIVATION; Asset Custody OS sends a fresh *Netbox entered recovery* and a new task opens.
- **CSP exits with tasks open:** TAS keeps the tasks with the exiting CSP; no code moves them to another CSP.

## 3. Rules, timers and money

- **One open task per Netbox:** a database rule in TAS backs it; the transition conditions are in
  [02-lifecycles.md](../02-lifecycles.md#pickup-task).
- **The task's CSP:** TAS sets it once, from the signal, and nothing moves it. TAS has a cancel path for an exit,
  but no Asset Custody OS code sends the reason it waits for.
- **Who may act:** TAS checks only that the CSP id the CSP gateway passes matches the task. The CSP gateway takes
  that id from the request path before the token. TAS's named-permission check is removed in code. Its only
  member-aware check, for photo sends, has no caller; acknowledge, name, report unable and confirm have none.
- **Technician scope:** the CSP gateway shows a Technician only tasks named to them, on reads only; the command
  routes check no member (see "Who may act").
- **Acknowledgement:** no service listens for its event.
- **Two clocks:** the deadline runs from the recovery start; the badge timers run from task creation. Badges send
  no push. With TAS's scheduler off in prod config, no badge timer arms.
- **Home screen:** the CSP gateway shows the CSP's pickups as one Netbox pickup group, with a line that counts a
  pickup overdue once its badge reads OVERDUE or its deadline has passed. The Unified Attention Framework builds
  the home-screen banners from that same feed on every load: its overdue banner counts a pickup only by the badge,
  from one overdue item, and its unseen-updates banner adds the group's unseen count once the total passes 10
  (code default). With the badge stuck at NORMAL, pickups past their deadline show as overdue in the group but
  never raise the overdue banner. A dismissed banner stays hidden until the set it counted changes.
- **Timed loss:** Asset Custody OS owns it, at the loss deadline. See [step 6](06-csp-money.md).
- **Blocked pickup:** its conditions and knock-ons sit on Netbox custody: LOST, WRITTEN_OFF →
  CUSTOMER_RECOVERY_PENDING. The loss sweep is global: any other Netbox's timer, or an outside caller, sweeps every
  Netbox in CUSTOMER_RECOVERY_PENDING by recovery start, so the reopened Netbox can turn LOST again and take a
  second Path B charge.
- **Money:** none moves here. TAS copies the ₹200 value as Asset Custody OS sent it (prod config); Compensation OS
  sets the payout the task shows.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Pickup window | Prod UNKNOWN; no config fallback (an unused field holds 7 days) | TAS prod config | The deadline, and when the payout line disappears |
| Badge thresholds (urgent, overdue) | Prod UNKNOWN; no config fallback (unused fields hold 120 h and 168 h) | TAS prod config | When badges would turn, if timers armed |
| TAS scheduler | Off in prod config; Parameter Store may override (UNKNOWN) | Deployment config | Whether badge timers arm |
| Task banners | On in prod config; unseen threshold 10 (code default, editable while running) | Unified Attention Framework config | Whether pickups count in the home-screen overdue and unseen-updates banners |
| New-pickup push recipients | Owner, Manager Plus, Manager (code default) | CSP notification service config | Who hears of a new pickup |
| Member push | Named member only (code default) | CSP notification service release | Who hears of a naming |
| Who may act | CSP id match only (code default) | TAS and CSP gateway release | Which callers can act on a pickup |
| Payout line cut-off | The pickup deadline (code default) | CSP gateway release | When the CSP stops seeing the payout |
| Blocked pickup check window | Prod UNKNOWN; no config fallback | Asset Custody config | When Asset Custody OS rechecks a correction |

## 5. Upstream, downstream and interfaces

- **Fed by:** step 1, and the Blocked pickup correction in Wiom Hub.
- **Why it exists:** it puts one accountable CSP on a Netbox still at a home (`inferred`).
- **Depends on it:** step 3 (a task in IN_PROGRESS, its member); step 4 (the task photos attach to); step 5 (the
  task a rescue cancels); step 6 (the payout shown, the ₹200 value); step 8 (the task a warehouse return
  completes).
- **Who listens to pickup events:** only Asset Custody OS and the CSP notification service. Lateness touches no
  quality or allocation record (`inferred`).
- **Workflows touched:** `task-delegation` (shared member roster and member push);
  `threshold-attention-ladder` (badges, display only, and the Unified Attention Framework's banners built on them); CSP exit (no task move); Netbox ordering (Outstanding
  Netbox Count).
- **Precedents:** TAS's install-day reminder runs as a daily job outside the per-task scheduler flag and sends one
  summary push per CSP. Support Resolution OS hands a stalled task to the platform. The restore task lets a CSP
  escalate and pushes its deadline; a pickup's only hand-back is report unable.

## 6. Design hazards

- ISS-NBREC-18 · acknowledge, name and report unable trust the path CSP id, as in [step 3](03-field-recovery.md) ·
  must not scope a pickup action by it.
- ISS-NBREC-19 · TAS's and Asset Custody OS's named-permission checks pass any token whose payload parses · must
  not count a named permission as access control; check new capabilities at the CSP gateway.
- ISS-NBREC-63 · any member of the CSP can acknowledge, report unable or confirm on a pickup named to someone else
  · must not rely on naming a member to limit who acts; a new action needs a member check bound to the token.
- ISS-NBREC-11 · the Blocked pickup correction reopens a lost Netbox without reversing its loss charge, as in
  [step 6](06-csp-money.md) · must not build on the reopen.
- ISS-NBREC-59 · Wiom Hub calls the Blocked pickup check and confirm on Asset Custody OS directly, on routes that
  check no caller, and the operator is whatever the body says · must not trust the recorded operator, or add Wiom
  Ops actions there without an identity check.

## 7. Unknowns

- Is TAS's scheduler on in prod, through Parameter Store, and do pickup timers reach TAS? Settles whether badges
  ever turn. (Parameter Store; scheduler logs.)
- The prod pickup window and badge thresholds. Settle the deadline the CSP sees. (Parameter Store.)
- Do CleverTap campaigns change who hears of a new pickup, or add a deadline? (CleverTap configuration.)
- On a CSP exit, should open pickups move to a successor CSP? No code path exists; the owner decides.
- Do prod mark-lost states include CUSTOMER_RECOVERY_PENDING? Settles whether a Wiom Ops loss can leave a pickup
  open. (Asset Custody OS prod settings.)
