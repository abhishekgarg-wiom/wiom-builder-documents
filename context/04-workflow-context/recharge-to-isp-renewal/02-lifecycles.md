# Recharge to ISP Renewal · Lifecycles

**Status:** DRAFT · **As of:** 2026-10-09 · Read with `../USING-WORKFLOW-CONTEXT.md`.

The back-end view: each entity this workflow moves or depends on, each stored status field on it, its states
(exactly as the code stores them) and its transitions. Actions are in [01-actions.md](01-actions.md); steps join the
two in time. Three records this workflow leans on have **no status field** and so no lifecycle: the customer's plan
rows (customer backend), the ISP renewal window (Renewal Validator) and the customer entitlement end (Customer
Access Entitlement OS). They appear in "Also moves" and under [Measures and clocks](#measures-and-clocks).

## Customer

### Customer status · customer backend

The customer's stored payment status. The day-15 lapse check, the app and Wiom Hub each compute their own status
from plan dates when they run (four different ways); this stored field is written
only by the reminder chain below and by the pickup. **No recharge writes PAID back**, so after any downgrade the
field stays behind the truth.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PAID | Plan paid. Written only when the record is first filled from the computed status | No | 2 |
| DUE_ON | Payment due; written by the day-26 reminder | No | 5 |
| OVERDUE | Past expiry with no bill paid; written by the day-28 event | No | 5 |
| OVERDUE_INTEREST | Overdue with interest; written by the day-7 lapse event | No | 5 |
| INTERNET_STOPPED | Defined; nothing writes it | No | none |
| DISCONNECTED | Written only by the day-23 lapse event, which nothing schedules | No | none |
| REMOVED | Netbox collected; archival follows | Yes | reached in other workflows (netbox-recovery) |

```mermaid
stateDiagram-v2
  PAID --> DUE_ON : day-26 reminder
  OVERDUE --> DUE_ON : day-26 reminder, next cycle
  OVERDUE_INTEREST --> DUE_ON : day-26 reminder, next cycle
  DUE_ON --> OVERDUE : day-28 event, no bill paid
  OVERDUE --> OVERDUE_INTEREST : day-7 lapse event
  PAID --> OVERDUE_INTEREST : day-7 lapse event, autopay customers
  OVERDUE_INTEREST --> DISCONNECTED : day-23 event, never scheduled
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| PAID, OVERDUE, OVERDUE_INTEREST → DUE_ON | Day-26 reminder (a timeline event) | customer backend | Scheduled by the day-24 event at expiry minus 48 hours, only for plans of 28 days or more without version-two autopay; a bill is generated. It overwrites whatever is stored | A due reminder; Timeline event: (new) → ACTIVE for the day-28 event | 5 |
| DUE_ON → OVERDUE | Day-28 event | customer backend | No bill paid (computed) | Timeline event: (new) → ACTIVE for the day-3 lapse event, which schedules day 7 | 5 |
| OVERDUE, PAID → OVERDUE_INTEREST | Day-7 lapse event | customer backend | The computed status is not paid. Reached from the day-3 event, or straight from the day-24 event for autopay customers | Timeline event: (new) → ACTIVE for the day-11 event, which re-arms the day-15 lapse check | 5 |
| OVERDUE_INTEREST → DISCONNECTED | Day-23 lapse event | customer backend | Nothing schedules the day-20 event that leads here | — | none |

**Not a transition:** a recharge or an autopay debit builds a PAID value and never saves it.

## Autopay mandate

### Autopay mandate · customer backend

The customer's autopay mandate with the payment gateway. A customer has at most one active mandate.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ACTIVE | Debits allowed | No | 3 |
| REVOKED | Stopped by the customer, by a queued cancel, by the gateway (revoked or paused) or by a pickup | No | 3 |
| PAUSED | Defined; nothing writes it (a gateway pause is stored as REVOKED) | No | none |
| EXPIRED | The gateway reports the mandate expired | No | 3 |

```mermaid
stateDiagram-v2
  [*] --> ACTIVE : payment with autopay opt-in
  REVOKED --> ACTIVE : payment with autopay opt-in
  EXPIRED --> ACTIVE : payment with autopay opt-in
  ACTIVE --> REVOKED : customer stops, queued cancel, gateway revoked or paused
  ACTIVE --> EXPIRED : gateway expired
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ACTIVE | A recharge payment message with the autopay opt-in on | customer backend | The current customer app always sends the opt-in off, so only an older client or another caller sets up a mandate (UNKNOWN which). An open mandate route also writes any value (ISS-RECHARGE-33) | The customer's offering and mandate are recorded; autopay opt-in messages | 3 |
| REVOKED, EXPIRED → ACTIVE | The same opt-in | customer backend | The same | As above | 3 |
| ACTIVE → REVOKED | Customer app: stop autopay; a recharge while a cancel is queued; the gateway reports revoked or paused; a pickup completes (netbox-recovery) | customer backend | Only from ACTIVE. The stop route revokes at once and asks the gateway; on a failure it still answers with a success code | The next autopay debit does not run | 3 |
| ACTIVE → EXPIRED | The gateway reports expired | customer backend | — | — | 3 |

## Timeline event

### Timeline event · customer backend

One scheduled message or check for a customer account, keyed by account and event name, with a fire time. An
outside executor (UNKNOWN) fires each one at its time through an internal route; firing does not change the status.
The executor skips an event only when its request carries INACTIVE.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ACTIVE | Scheduled to fire | No | 2, 5 |
| INACTIVE | Cancelled | No | 2, 3 |

```mermaid
stateDiagram-v2
  [*] --> ACTIVE : scheduled
  INACTIVE --> ACTIVE : rescheduled by name
  ACTIVE --> INACTIVE : every plan slice cancels the account's events
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ACTIVE | Every plan slice schedules the set from the new plan end; chain events schedule the next one | customer backend | The set and offsets are in [step 5](steps/05-expiry-grace-period-lapse.md) | — | 2, 5 |
| INACTIVE → ACTIVE | The same scheduling, by name | customer backend | Fixed-name events (expiry, day-15 lapse check, day-24) are moved to the new time | — | 2 |
| ACTIVE → INACTIVE | Every plan slice, before it reschedules | customer backend | All of the account's events except archival, autopay cancel and the plan-expiry event (that one is excluded by an exact name its dated copies never match, so it is cancelled too) | The recharge pushes the lapse clock out by the new plan | 2 |
| ACTIVE → INACTIVE | Customer app: restart autopay (removes the queued cancel); the PayG new-user invalidation route | customer backend | Restart has no route in the customer backend today | — | 3 |

## Recharge refund request

### Recharge refund request · customer backend

A Wiom Hub request to refund a recharge, with an amount worked out per day of the plan: the paid amount over the
plan's days, times the days chosen. The Wiom CX team raises and decides it. A text field; these are the values the
code writes.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Raised, waiting for approval; no money has moved | No | 2 |
| APPROVED | Approved; a refund message to the legacy payment service was attempted (saved even if the send failed) | Yes | 2 |
| REJECTED | Rejected | Yes | 2 |

```mermaid
stateDiagram-v2
  [*] --> PENDING : refund raised
  PENDING --> APPROVED : approve
  PENDING --> REJECTED : reject
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING | Wiom Hub: refund a recharge (by payment from Plan & Billing, or for the active plan from the customer search page) | customer backend | By payment: the payment's own plan rows, paid no more than six months ago, the dates inside that plan, and no PENDING or APPROVED request for the same payment. For the active plan: the same open-request check | — | 2 |
| PENDING → APPROVED | Wiom Hub: approve a refund request | customer backend | The approver can change the dates, which recomputes the amount | Recharge refund payout: (new) → INITIATED, written even when the refund message failed to send; one full or part refund message to the legacy payment service. Nothing read here changes the plan rows or tells the CSP platform, so the plan and the customer entitlement stand | 2 |
| PENDING → REJECTED | Wiom Hub: reject a refund request | customer backend | — | — | 2 |

### Recharge refund payout · customer backend

A second status field on the request: whether the money went back.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| INITIATED | Refund asked for, or meant to be (see the approval row) | No | 2 |
| SUCCESS | The legacy payment service marks the transaction refunded | Yes | 2 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → INITIATED | Recharge refund request: PENDING → APPROVED | customer backend | — | — | 2 |
| INITIATED → SUCCESS | Wiom Hub's refund request list, which asks the legacy payment service for each initiated row | customer backend | The payment record reads refunded | The bank reference is stored | 2 |

**Stays in step by:** the list read only (reading one request does not sync); nothing polls, so a request nobody lists stays INITIATED after the money moved.

## Reward

### Reward · customer offer service

An entitlement extension, given as extra internet days, that a customer earns on a recharge that carried an offer, or at
a booking (the Acquisition Offer). Redeeming a reward makes the customer backend create a free plan, which then runs the
same path as a paid recharge.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| CREDITED | Earned, not yet used | No | 2 |
| REDEEMED | Used; a free plan was asked for | Yes | 2 |
| EXPIRED | Past its expiry; nothing writes it (the expiry job is removed in code) | Yes | none |

```mermaid
stateDiagram-v2
  [*] --> CREDITED : recharge with an offer
  CREDITED --> REDEEMED : automatic, booking or customer redeem
  CREDITED --> EXPIRED : expiry job, removed in code
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → CREDITED | The customer backend's offer call after a recharge whose payment carried an offer reward | customer offer service | Recharge offer: LIVE and the time inside its start and end when the call arrives (after capture, not when the customer paid); one reward per recharge transaction. If not, the customer backend logs it and sends nothing | A win-back message with the added days | 2 |
| CREDITED → REDEEMED | At once for an automatic-redeem offer; Customer app: redeem a reward; the booking service after install for a booking offer | customer offer service | — | The customer backend creates a free plan stacked after the latest plan end, which publishes *recharge paid* like any recharge | 1, 2 |
| CREDITED → EXPIRED | The expiry job | customer offer service | Removed in code; the app hides past-dated rewards itself, but the route still accepts them | — | none |

## Recharge offer

### Recharge offer · customer offer service

A campaign that adds extra internet days to chosen plans, made and published in Wiom Hub's offer engine. Two offer types
share the field: recharge offers (this workflow) and booking offers (the Acquisition Offer, booking-fee-to-address). A
recharge offer reaches a customer only while it is LIVE **and** the time is inside its start and end, and only for
customers whose days since the plan end (negative while the plan still runs) fall inside its audience window. Nothing
refuses negative values, so a window can target customers who still have days; Wiom Hub describes the window as days
until the plan ends. Both tests are computed on each read and move no state.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| DRAFT | Being set up; content can change | No | 2 |
| PUBLISH_BLOCKED | A publish failed its guards (for a recharge offer: no audience window, or one that overlaps another live recharge offer's; an end not after the start; no reward rule, or one with no extra internet days or a wrong reward expiry); content can change | No | 2 |
| LIVE | Published. Shown to customers only between its start and end | No | 2 |
| ENDED | Ended by hand in Wiom Hub | Yes | 2 |

```mermaid
stateDiagram-v2
  [*] --> DRAFT : Wiom Hub create
  DRAFT --> LIVE : publish, guards pass
  DRAFT --> PUBLISH_BLOCKED : publish, guards fail
  PUBLISH_BLOCKED --> LIVE : publish, guards pass
  LIVE --> ENDED : Wiom Hub end
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → DRAFT | Wiom Hub: create and publish a recharge offer | customer offer service | — | — | 2 |
| DRAFT, PUBLISH_BLOCKED → LIVE | Wiom Hub: create and publish a recharge offer (publish) | customer offer service | Every publish guard passes | Customers in its audience see the offer picker and the offer bill ([01-actions.md](01-actions.md#customer)) | 2 |
| DRAFT → PUBLISH_BLOCKED | The same publish | customer offer service | A guard fails | — | 2 |
| LIVE → ENDED | Wiom Hub: end a recharge offer | customer offer service | Only from LIVE | A payment captured after this earns no Reward, even if the customer paid before (Reward: (new) → CREDITED needs LIVE) | 2 |

**Not a transition:** an offer whose end time has passed stays LIVE; nothing moves it to ENDED. The offer picker and
the reward check both test the time, so it simply stops applying, including to a payment the customer made before
the end that the customer backend reports after it.

## Customer security deposit order

### Customer security deposit order · customer profile service

The refund order for the customer security deposit (netbox-recovery owns it). This workflow only closes it: every
plan slice asks the customer profile service to close the account's open order.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| CREATED | Open, with amounts set | No | reached in other workflows |
| PROCESSING | Payout asked for | No | reached in other workflows |
| FAILED | Payout failed | No | reached in other workflows |
| SUCCESSFUL | Paid | No | reached in other workflows |
| CLOSED | Closed by a plan activation or a cancel; frees the customer for a new order | No | 2 |
| ROUTER_PICKED_BUT_NO_UPI | Released, but no UPI ID to pay to | No | reached in other workflows |

```mermaid
stateDiagram-v2
  CREATED --> CLOSED : plan activation
  PROCESSING --> CLOSED : plan activation
  FAILED --> CLOSED : plan activation
  SUCCESSFUL --> CLOSED : plan activation
  ROUTER_PICKED_BUT_NO_UPI --> CLOSED : plan activation
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| CREATED, PROCESSING, FAILED, SUCCESSFUL, ROUTER_PICKED_BUT_NO_UPI → CLOSED | Every plan slice the customer backend creates (a recharge, an autopay debit, the install's first plan, a reward plan, or a free outage-compensation plan staff give, [step 2](steps/02-customer-recharge.md)) | customer profile service | Keyed by the customer account; the customer backend swallows any error | A refund owed is no longer paid (netbox-recovery step 7) | 2 |

## Customer access record

### Customer access · Customer Access Entitlement OS

The customer's access state on one connection, with the customer entitlement end and an open supply obligation
beside it. No service in the repos read acts on it to cut or restore internet.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| CAEO_STATE_ENABLED | Access open: customer entitlement and supply both in place | No | 4, 5, 8 |
| CAEO_STATE_BLOCKED | Access blocked on the customer side: no customer entitlement, or it ran out | No | 1, 4, 5, 8 |
| CAEO_STATE_BLOCKED_BY_SUPPLY | Access blocked because the CSP's ISP plan for the connection lapsed (supply side) | No | 4, 8 |
| CLOSED | The connection ended. An end state, except that the bulk obligation route has no guard against it; it acts only when Connection Lifecycle OS says PAUSED, which a closed record meets only if the two disagree | Yes | reached in other workflows |

```mermaid
stateDiagram-v2
  [*] --> CAEO_STATE_BLOCKED : first activation
  CAEO_STATE_BLOCKED --> CAEO_STATE_ENABLED : recharge confirmed or activation with entitlement
  CAEO_STATE_BLOCKED_BY_SUPPLY --> CAEO_STATE_ENABLED : ISP renewal resumes, or recharge while active
  CAEO_STATE_BLOCKED_BY_SUPPLY --> CAEO_STATE_BLOCKED : resume after entitlement ended
  CAEO_STATE_ENABLED --> CAEO_STATE_BLOCKED_BY_SUPPLY : connection paused
  CAEO_STATE_BLOCKED --> CAEO_STATE_BLOCKED_BY_SUPPLY : connection paused, or recharge while paused
  CAEO_STATE_ENABLED --> CAEO_STATE_BLOCKED : entitlement expired, access cut-off delay over
  CLOSED --> CAEO_STATE_BLOCKED_BY_SUPPLY : bulk obligation route
  CAEO_STATE_ENABLED --> CLOSED : connection deactivated
  CAEO_STATE_BLOCKED --> CLOSED : connection deactivated
  CAEO_STATE_BLOCKED_BY_SUPPLY --> CLOSED : connection deactivated
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → CAEO_STATE_BLOCKED | Connection Lifecycle OS's *connection activated*, any source (Connection: PENDING_INSTALL → ACTIVE at install) | Customer Access Entitlement OS | No record for the connection yet. The record starts with no customer entitlement end | Connection copy: (new) → ACTIVE; a block-access signal nobody receives. A recharge confirmed that arrived earlier was dropped | 1 |
| CAEO_STATE_BLOCKED → CAEO_STATE_ENABLED | Customer Recharge Validator's *recharge confirmed* | Customer Access Entitlement OS | Connection Lifecycle OS, asked live, says ACTIVE (if it cannot be read, the handler fails and the recharge is rolled back); the recharge's end is not older than the stored one | Stores the new customer entitlement end; Supply obligation: OPEN → RESOLVED (supply restored); *customer entitlement refreshed* to the Renewal Validator | 4 |
| CAEO_STATE_BLOCKED → CAEO_STATE_ENABLED | Any *connection activated*, including a rescue landing ACTIVE | Customer Access Entitlement OS | Customer entitlement end in the future and no open obligation whose window has passed; otherwise it stays CAEO_STATE_BLOCKED | Supply obligation: OPEN → RESOLVED (supply restored) | 4, 8 |
| CAEO_STATE_BLOCKED_BY_SUPPLY → CAEO_STATE_ENABLED | *Connection activated* (Connection: PAUSED → ACTIVE after an ISP renewal, or a rescue landing ACTIVE) | Customer Access Entitlement OS | Customer entitlement end in the future. A rescue checks no customer entitlement | Connection copy: PAUSED → ACTIVE; Supply obligation: OPEN → RESOLVED (supply restored) | 8 |
| CAEO_STATE_BLOCKED_BY_SUPPLY → CAEO_STATE_ENABLED | *Recharge confirmed* | Customer Access Entitlement OS | Connection Lifecycle OS, asked live, says ACTIVE | Supply obligation: OPEN → RESOLVED (supply restored) | 4 |
| CAEO_STATE_BLOCKED_BY_SUPPLY → CAEO_STATE_BLOCKED | *Connection activated* | Customer Access Entitlement OS | Customer entitlement ended or never set | Supply obligation: OPEN → DISSOLVED (customer expired), although the CSP renewed | 8 |
| CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY | Connection Lifecycle OS's *connection paused* (Connection: ACTIVE → PAUSED, the ISP renewal window expired), or *rescue* landing PAUSED | Customer Access Entitlement OS | Not CLOSED | Records the earlier state and the supply loss start; Connection copy: ACTIVE, PENDING_DEACTIVATION → PAUSED; if the customer entitlement end is in the future, Supply obligation: (new) → OPEN (reactive), or an open one turns reactive | 8 |
| CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY | *Recharge confirmed* | Customer Access Entitlement OS | Connection Lifecycle OS, asked live, says PAUSED | Stores the new customer entitlement end; Supply obligation: (new) → OPEN (reactive), or the open one turns reactive | 4 |
| CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED, CLOSED → CAEO_STATE_BLOCKED_BY_SUPPLY | The internal bulk obligation route | Customer Access Entitlement OS | No guard against CLOSED, but Connection Lifecycle OS must say PAUSED, so a closed record moves only when the two disagree. Connection Lifecycle OS says PAUSED, customer entitlement in the future, no open obligation. Skips the state machine, writes no earlier state, sends no access change (ISS-RECHARGE-08) | Connection copy set to PAUSED; Supply obligation: (new) → OPEN (reactive) | 8 |
| CAEO_STATE_ENABLED → CAEO_STATE_BLOCKED | Customer Recharge Validator's *customer entitlement expired* | Customer Access Entitlement OS | Only from CAEO_STATE_ENABLED: an expiry on a blocked or blocked-by-supply record changes nothing, so a reactive obligation is never dissolved this way. The stored end plus the access cut-off delay has passed when the event arrives. If not, the handler returns and nothing re-sends it. The event comes only from the expiry poll, which nothing schedules | Supply obligation: OPEN → DISSOLVED (customer expired); a block-access signal nobody receives | 5 |
| CAEO_STATE_ENABLED → CAEO_STATE_BLOCKED | *Payment reversed* | Customer Access Entitlement OS | The stored payment reference matches. Nothing calls the reversal route | Clears the customer entitlement end | none |
| CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED, CAEO_STATE_BLOCKED_BY_SUPPLY → CLOSED | Connection Lifecycle OS's *connection deactivated* | Customer Access Entitlement OS | — | Connection copy: ACTIVE, PAUSED, PENDING_DEACTIVATION → DEACTIVATED. An open supply obligation is left OPEN | reached in other workflows |

**No state change, but this workflow depends on it:**
- *Recharge confirmed* while Customer access: CAEO_STATE_ENABLED stores the later customer entitlement end and sends
  *customer entitlement refreshed* to the Renewal Validator (step 4).
- *Recharge confirmed* while Connection copy: PENDING_DEACTIVATION stores the end and sends a *rescue intent* to
  Connection Lifecycle OS (netbox-recovery step 5).
- *Connection activated* with source ISP renewal on an ACTIVE connection resolves an open obligation (proactive ISP
  renewal confirmed); Customer access does not move (step 8).

### Connection copy · Customer Access Entitlement OS

Customer Access Entitlement OS's own copy of the Connection state. The proactive obligation reads it. A text field
with no check; these are the values the code writes.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ACTIVE | As Connection: ACTIVE | No | 1, 8 |
| PAUSED | As Connection: PAUSED | No | 8 |
| PENDING_DEACTIVATION | As Connection: PENDING_DEACTIVATION | No | 4, 5 |
| DEACTIVATED | As Connection: DEACTIVATED | Yes | reached in other workflows |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ACTIVE | First *connection activated* | Customer Access Entitlement OS | — | Customer access: (new) → CAEO_STATE_BLOCKED | 1 |
| PAUSED → ACTIVE | *Connection activated* (resume) or *rescue* landing ACTIVE | Customer Access Entitlement OS | — | Customer access as above | 8 |
| PENDING_DEACTIVATION → ACTIVE | *Rescue* landing ACTIVE | Customer Access Entitlement OS | — | Customer access as above | 4 |
| ACTIVE, PENDING_DEACTIVATION → PAUSED | *Connection paused*, or *rescue* landing PAUSED | Customer Access Entitlement OS | — | Customer access as above | 8 |
| ACTIVE, PAUSED → PENDING_DEACTIVATION | *Deactivation started* (the day-15 lapse check, netbox-recovery) | Customer Access Entitlement OS | — | Supply obligations stop opening for the connection | 5 |
| ACTIVE, PAUSED, PENDING_DEACTIVATION → DEACTIVATED | *Connection deactivated* | Customer Access Entitlement OS | — | Customer access: CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED, CAEO_STATE_BLOCKED_BY_SUPPLY → CLOSED | reached in other workflows |

**Stays in step by:** Connection Lifecycle OS's events only. The recharge handler asks Connection Lifecycle OS live
instead of reading this copy, but the rescue intent and the proactive obligation read the copy, so a missed event
makes them wrong.

## Supply obligation

### Supply obligation · Customer Access Entitlement OS

Customer Access Entitlement OS's record that the CSP must renew the ISP plan for a connection whose customer still
has days. At most one OPEN per connection. Its reason (proactive, reactive) is a condition, not a state; its
resolution reason travels only on the event.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| OPEN | An ISP renewal is needed | No | 6, 8 |
| RESOLVED | Supply restored, or the ISP renewal was confirmed | Yes | 8 |
| DISSOLVED | The customer entitlement ended, so no ISP renewal is owed | Yes | 5, 8 |

```mermaid
stateDiagram-v2
  [*] --> OPEN : window approaching, or connection paused
  OPEN --> RESOLVED : supply restored or ISP renewal confirmed
  OPEN --> DISSOLVED : customer expired
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → OPEN | The Renewal Validator's *ISP renewal window approaching* (reason proactive) | Customer Access Entitlement OS | Connection copy not PENDING_DEACTIVATION or DEACTIVATED; the customer entitlement end is after the window end; no OPEN obligation. Stores the window end | *ISP renewal needed* to TAS: ISP renewal task: (new) → ACTION_REQUIRED | 6 |
| (new) → OPEN | Customer access moves to CAEO_STATE_BLOCKED_BY_SUPPLY (connection paused, rescue landing paused, recharge while paused, bulk route) (reason reactive) | Customer Access Entitlement OS | Customer entitlement end in the future. If one is OPEN already, it turns reactive and *ISP renewal needed* is sent again | *ISP renewal needed* to TAS (a repeat is dropped there) | 8 |
| OPEN → RESOLVED | Customer access returns to CAEO_STATE_ENABLED (supply restored), or *connection activated* with source ISP renewal (proactive ISP renewal confirmed) | Customer Access Entitlement OS | — | *ISP renewal no longer needed* to TAS: ISP renewal task: ACTION_REQUIRED → RESOLVED | 8 |
| OPEN → DISSOLVED | Customer access: CAEO_STATE_ENABLED → CAEO_STATE_BLOCKED (entitlement expired) or CAEO_STATE_BLOCKED_BY_SUPPLY → CAEO_STATE_BLOCKED (customer expired) | Customer Access Entitlement OS | The first is a proactive obligation only. A reactive obligation sits beside CAEO_STATE_BLOCKED_BY_SUPPLY, which the expiry does not move, so it dissolves only when an ISP renewal resumes the connection after the customer's days have ended | *ISP renewal no longer needed* with reason customer expired: ISP renewal task: ACTION_REQUIRED → RESOLVED | 5, 8 |

Nothing moves an OPEN obligation when the connection ends, and nothing moves a reactive one when the customer lapses: the CSP keeps being asked. Wiom Hub's customer migration inserts access records and obligations outside these tables ([Connection](#connection)).

## Connection

### Connection · Connection Lifecycle OS

The connection, with its own copy of the ISP renewal window end (the latest end it has been told). A pause reason
(ISP renewal window expired, or rescue) is stored beside it; nothing reads it.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| REQUESTED | Booked, not yet allocated | No | reached in other workflows |
| PENDING_INSTALL | Allocated, not yet installed | No | 1 |
| ACTIVE | Serving the customer | No | 1, 7, 8 |
| PAUSED | Held because the ISP renewal window expired, or rescued with no window | No | 8 |
| PENDING_DEACTIVATION | A deactivation has started (the day-15 lapse check) | No | 4, 5 |
| DEACTIVATED | Ended | Yes | reached in other workflows |

```mermaid
stateDiagram-v2
  PENDING_INSTALL --> ACTIVE : task completion handshake
  ACTIVE --> PAUSED : ISP renewal window expired
  PAUSED --> ACTIVE : ISP renewal confirmed
  ACTIVE --> PENDING_DEACTIVATION : day-15 lapse check
  PAUSED --> PENDING_DEACTIVATION : day-15 lapse check
  PENDING_DEACTIVATION --> ACTIVE : rescue, window open
  PENDING_DEACTIVATION --> PAUSED : rescue, no window
  PAUSED --> PENDING_DEACTIVATION : pause exceeded, never sent
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| PENDING_INSTALL → ACTIVE | The install's task completion handshake, by happy code (address-to-install) | Connection Lifecycle OS | Install checks owned by address-to-install. No ISP renewal window is stored at install | *Connection activated* (first): Customer access: (new) → CAEO_STATE_BLOCKED | 1 |
| ACTIVE → PAUSED | The Renewal Validator's *ISP renewal window expired* | Connection Lifecycle OS | Source field reads the Renewal Validator (caller-supplied, ISS-RECHARGE-09); the stored window end is not later than the expiry (else discarded as stale); only from ACTIVE (other states: no change) | Pause reason ISP renewal window expired; pause count up; *connection paused*: Customer access: CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY; TAS logs it only | 8 |
| PAUSED → ACTIVE | *ISP renewal confirmed* (Renewal Validator, or TAS's older release route, ISS-RECHARGE-03) | Connection Lifecycle OS | Source field reads the Renewal Validator; a reference is present; only from PAUSED or ACTIVE (other states refuse) | Stores the later window end; *connection activated* (resume): Customer access: CAEO_STATE_BLOCKED_BY_SUPPLY → CAEO_STATE_ENABLED or CAEO_STATE_BLOCKED; Supply obligation: OPEN → RESOLVED or DISSOLVED | 8 |
| ACTIVE, PAUSED → PENDING_DEACTIVATION | The customer backend's deactivation request at the day-15 lapse check | Connection Lifecycle OS | Stored as a customer request from the customer app | Netbox recovery starts (netbox-recovery step 1); Connection copy: ACTIVE, PAUSED → PENDING_DEACTIVATION | 5 |
| PENDING_DEACTIVATION → ACTIVE | Customer Access Entitlement OS's *rescue intent* after a recharge | Connection Lifecycle OS | The rescue gate (netbox-recovery). ACTIVE when the Renewal Validator's window, or the stored copy, ends in the future | Netbox custody: CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED; *rescue* | 4 |
| PENDING_DEACTIVATION → PAUSED | The same rescue | Connection Lifecycle OS | No window in the future | Pause reason rescue; *rescue* landing PAUSED: Customer access: CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED → CAEO_STATE_BLOCKED_BY_SUPPLY and a reactive Supply obligation, which becomes an ISP renewal task | 4 |
| PAUSED → PENDING_DEACTIVATION | A pause-exceeded event | Connection Lifecycle OS | Nothing sends it; the pause timer is removed in code. A PAUSED connection stays PAUSED until an ISP renewal is confirmed, a rescue or a deactivation | — | none |

**Not a transition:** an *ISP renewal confirmed* on an ACTIVE connection changes no state. Connection Lifecycle OS
stores the later window end and sends *connection activated* with source ISP renewal, which resolves an open supply
obligation (step 8).

**Not a transition: Wiom Hub's customer migration.** TAS's migration job (started from Wiom Hub) inserts, per clean
record, the connection in Connection Lifecycle OS, the access record and any supply obligation in Customer Access
Entitlement OS, the Netbox custody row in Asset Custody OS and the ISP renewal task in TAS, each in the state the
job's data gives, skipping every state machine. It writes no ISP renewal window in the Renewal Validator (its bulk
window import has no caller), so a migrated connection has no window, and no sweep can warn or pause it, until its
first claim.

## Netbox

### Netbox custody · Asset Custody OS

Owned by netbox-recovery; this workflow only triggers the rescue, when a recharge reaches a connection pending
deactivation.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING_CSP_RECEIPT | Dispatched from the warehouse, not yet received by the CSP | No | reached in other workflows |
| CUSTODIED | Received by the CSP, never installed | No | reached in other workflows |
| DEPLOYED | Installed on a connection | No | 4 |
| IDLE | In the CSP's stock, not installed | No | reached in other workflows |
| CUSTOMER_RECOVERY_PENDING | Still at the customer's home after a deactivation started | No | 4 |
| RETRIEVAL_PENDING | Going back to the warehouse | No | reached in other workflows |
| RECOVERY_HOLD | A lost Netbox found late; nothing calls the move here | No | reached in other workflows |
| RETURNED | Back in the warehouse | Yes | reached in other workflows |
| DAMAGED | Classed damaged on return. Only a warehouse return moves it on, to RETURNED (netbox-recovery) | No | reached in other workflows |
| LOST | Declared lost | No | 4 |
| WRITTEN_OFF | Written off | No | 4 |
| WIOM_INVENTORY | Parked with Wiom between custody episodes | No | reached in other workflows |
| REASSIGNED | Passing from one CSP to another on a reallocation | No | reached in other workflows |

```mermaid
stateDiagram-v2
  CUSTOMER_RECOVERY_PENDING --> DEPLOYED : rescue after a recharge
  LOST --> DEPLOYED : rescue after a recharge
  WRITTEN_OFF --> DEPLOYED : rescue after a recharge
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED | Connection Lifecycle OS's *rescue* (Connection: PENDING_DEACTIVATION → ACTIVE or PAUSED) | Asset Custody OS | The Netbox's last connection and CSP both match (netbox-recovery step 5) | The open pickup task is cancelled; a loss reversal from LOST or WRITTEN_OFF | 4 |

## Install verification

### Install verification · recharge automation

The check that the CSP bought the first ISP plan for a new connection. address-to-install sends the request at the task
completion handshake; this workflow owns the Installation ISP renewal proof and its review by the Wiom Ops team. Its
outcome decides when the Renewal Validator opens the first ISP renewal window, and with it when Compensation OS credits
the Installation ISP Renewal Payout (earnings' work, no folder: this folder stops at the credit). The track (dominance
or flagged standard) and a payout amount for display are set when it is created: the pilot plan's rate from the Renewal
Validator (₹750 or ₹1,000) on the dominance track, else ₹300 (code default).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Waiting for the CSP's photo proof and a reviewer | No | 1 |
| VERIFIED | Proof accepted; the first window opens | Yes | 1 |
| RELEASED_UNVERIFIED | Released by the 48-hour timeout; the timeout is removed in code | Yes | none |
| SKIPPED | No proof needed for this CSP; the first window opens at once | Yes | 1 |

```mermaid
stateDiagram-v2
  [*] --> PENDING : task completion handshake, CSP on the verification list
  [*] --> SKIPPED : task completion handshake, CSP not on the list
  PENDING --> VERIFIED : reviewer or automatic approval
  PENDING --> RELEASED_UNVERIFIED : timeout, removed in code
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING | TAS's *install verification requested* at the install's task completion handshake (address-to-install) | recharge automation | Install verification on in TAS (on, code default) and the CSP on the verification list: the dominance track if it also opted in, else flagged standard. A CSP off the list and not opted in is also asked when "verify all opted-out CSPs" is on (off, code default). One record per install task | The install task card shows the proof request; Proof review waits for photos | 1 |
| (new) → SKIPPED | The same request | recharge automation | The CSP is off the verification list: not opted in (flagged standard, release path opt-out) or opted in (dominance track, release path opt-in) | *Install seed requested* with no window: the Renewal Validator opens the first window from now for the plan's days | 1 |
| PENDING → VERIFIED | Proof review: PENDING → ACCEPTED | recharge automation | — | *Install seed requested* with window start at activation and end at activation plus 89 days (dominance track) or 29 days (flagged standard), code default; the Renewal Validator opens the first window and confirms it, and Compensation OS credits the Installation ISP Renewal Payout (step 1; earnings) | 1 |
| PENDING → RELEASED_UNVERIFIED | The verification timeout | recharge automation | Removed in code: the route is commented out, the scheduler that would call it is never called, and the deadline field is always empty | — | none |

When install verification is off in TAS, TAS asks the Renewal Validator for the first window directly at the
task completion handshake and no Install verification record exists.

### Proof review · recharge automation

One review row per photo submission; the Wiom Ops team decides it. A second field on the row, the scrutiny depth, is
meant to split full and reduced reviews; nothing writes those two values, so every review reads as full scrutiny in
Wiom Hub (only an admin pass, an admin decision or an automatic approval writes the field).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Waiting for a reviewer (also after a pass to an admin) | No | 1 |
| ACCEPTED | Confirmed | Yes | 1 |
| REJECTED | Faulted; the CSP can resend | Yes | 1 |
| EXPIRED | Defined; nothing writes it | Yes | none |
| SUPERSEDED | Replaced by newer photos | Yes | 1 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING | CSP app: send ISP renewal proof | recharge automation | Install verification: PENDING (a VERIFIED one is refused as already paid); up to five stored photo links. The CSP gateway checks only that a bearer token is present (ISS-RECHARGE-63) | Photo reading: (new) → RUNNING | 1 |
| PENDING → SUPERSEDED | CSP app: send ISP renewal proof again | recharge automation | — | A new Proof review: (new) → PENDING | 1 |
| PENDING → ACCEPTED | Wiom Hub: confirm proof; or automatic approval | recharge automation | Install verification not already VERIFIED. Automatic approval needs a top-confidence reading (expiry, identifier match, length at least 89 or 29 days) and the CSP on the autonomous list, both off by code default. An admin approval route exists but no Wiom Hub page calls it. No route checks a permission (ISS-RECHARGE-63) | Install verification: PENDING → VERIFIED; TAS's install card shows the proof approved | 1 |
| PENDING → REJECTED | Wiom Hub: fault proof (with a reason) | recharge automation | Install verification not already VERIFIED | Install verification stays PENDING; TAS raises the install card so the CSP sees the reason and "Resend Photo" (no push) | 1 |

**Stays in step by:** the reviewer's action writes both records together. A pass to an admin (never offered by
Wiom Hub) would leave Proof review: PENDING with an admin marker that no Wiom Hub page acts on.

### Photo reading · recharge automation

A third status field on the review row: the automatic reading of the proof photos (expiry, length, the connection's
identifier), whose result can approve a proof by itself when automatic approval is on. It stays empty while the
reading's setting is off (off, code default).

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Defined; nothing writes it (an unread row is empty) | No | none |
| RUNNING | The reading is under way | No | 1 |
| COMPLETE | A result was stored, with a confidence tag | Yes | 1 |
| UNAVAILABLE | No photo could be read; the proof waits for the Wiom Ops team | Yes | 1 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → RUNNING | Proof review: (new) → PENDING (the reading starts after the proof is saved) | recharge automation | Reading on; Proof review still PENDING | — | 1 |
| (new) → UNAVAILABLE | The same | recharge automation | The review has no photo | — | 1 |
| RUNNING → COMPLETE | At least one photo was read | recharge automation | Also when the review was decided meanwhile (the result is kept, never used to approve) | If top confidence and the CSP is on the autonomous list: Proof review: PENDING → ACCEPTED | 1 |
| RUNNING → UNAVAILABLE | No photo could be read | recharge automation | Proof review still PENDING; else RUNNING → COMPLETE | — | 1 |

**Stays in step by:** written on the review row itself. Wiom Hub never receives the result: the confirm dialog always
says the reading is pending, so the Wiom Ops team decides without it.

## CSP dominance enrolment

### Dominance choice · Renewal Validator

Whether a CSP opted into the install pilot. It sets the first ISP renewal window's length (30, 90 or 120 days) and the
Installation ISP Renewal Payout rate, and puts the CSP on the dominance verification track.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| OPTED_IN | In the pilot, with a plan code | No | 1 |
| NOT_NOW | Declined; no code in the snapshot writes it | No | none |

```mermaid
stateDiagram-v2
  [*] --> OPTED_IN : Wiom Hub enrol or consent route
  NOT_NOW --> OPTED_IN : Wiom Hub enrol or consent route
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → OPTED_IN | Wiom Hub: enrol a CSP in dominance; the CSP gateway's consent route (no app calls it); a seeded list | Renewal Validator | Only opt-in is accepted | Every install seed the Renewal Validator processes afterwards takes the pilot plan code and rate, including installs whose proof was pending at enrolment ([01-actions.md](01-actions.md#wiom-ops-team)) | 1 |
| NOT_NOW → OPTED_IN | The same | Renewal Validator | — | As above | 1 |

## ISP renewal task

### ISP renewal task · TAS

The CSP's task to renew the ISP plan for one connection, one per supply obligation, shown in a batch per CSP.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| ACTION_REQUIRED | Open: the CSP should renew the ISP plan | No | 6, 7 |
| RESOLVED | Closed: supply restored, or the customer expired | Yes | 8 |
| CANCELLED | Closed by a deactivation, an exit or a reassignment; nothing delivers those events today | Yes | none |

```mermaid
stateDiagram-v2
  [*] --> ACTION_REQUIRED : ISP renewal needed
  ACTION_REQUIRED --> RESOLVED : ISP renewal no longer needed
  ACTION_REQUIRED --> CANCELLED : deactivation, exit, reassignment, not delivered
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → ACTION_REQUIRED | Customer Access Entitlement OS's *ISP renewal needed* (Supply obligation: (new) → OPEN) | TAS | No open task for the same obligation (TAS drops a repeat); the CSP is the one on the event. TAS's allocation cache and its exit or enforcement suppression are fed only by subscriptions nothing registers, so the cache is empty and no CSP is ever suppressed | ISP renewal payout claim: (new) → UNCLAIMED; ISP renewal task badge: (new) → NORMAL; a two-working-hour countdown; the claim window, fixed now ([Measures and clocks](#measures-and-clocks)); a new-task push to the Owner, Manager Plus and Manager | 6 |
| (new) → ACTION_REQUIRED | Wiom Hub's CSP customer migration (TAS's migration route) | TAS | Inserts tasks as given, in any state | — | 6 |
| ACTION_REQUIRED → RESOLVED | *ISP renewal no longer needed* (Supply obligation: OPEN → RESOLVED or DISSOLVED) | TAS | — | The reason is supply restored or customer expired; the CSP app drops the card | 8 |
| ACTION_REQUIRED → RESOLVED | *Connection activated* (fallback) | TAS | The handler exists, but nothing delivers the event to it | — | none |
| ACTION_REQUIRED → CANCELLED | *Deactivation started*, an exit stage, a reassignment | TAS | Handlers exist; the subscriptions sit in a config block no code registers | — | none |

### ISP renewal payout claim · TAS

A second status field on the task. Portal runs move it; a claim (manual or collect) moves it only through Compensation OS's credit, which TAS matches by connection, not by task. The CSP app's automation list and Wiom Hub's two ISP renewal views read it as the task's status.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| UNCLAIMED | No claim or run yet | No | 6, 7 |
| IN_PROGRESS | A portal run is under way | No | 7 |
| CLAIMED | Defined; nothing writes it | No | none |
| DISBURSED | A payout credit arrived for the task's connection; not necessarily for this task | No | 8 |
| FAILED | The portal run failed or needs action | No | 7 |
| SUCCESS | The portal run reported success (which includes the bypass that renewed nothing) | No | 7 |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → UNCLAIMED | ISP renewal task: (new) → ACTION_REQUIRED | TAS | — | — | 6 |
| UNCLAIMED, FAILED → IN_PROGRESS | CSP app: run automation on a connection (from UNCLAIMED); CSP app: fix it and run again or retry for a suspended customer (from FAILED) | TAS | Not CLAIMED, DISBURSED, IN_PROGRESS or SUCCESS; the task's own state is not checked, so a RESOLVED or CANCELLED task can run; reverts to the earlier value if Customer Access Entitlement OS cannot give the customer entitlement end. No check that the task is the caller's (ISS-RECHARGE-06) | Portal run: (new) → PROCESSING | 7 |
| IN_PROGRESS → SUCCESS | Recharge automation's result | TAS | Run success or processed. The result overwrites any value except SUCCESS | Nothing is confirmed | 7 |
| IN_PROGRESS → FAILED | The same | TAS | Any other run result | The CSP app shows a screen by reason; most reasons land on the technical-issue screen, from which the CSP cannot run again (01-actions.md, CSP owner) | 7 |
| UNCLAIMED, IN_PROGRESS, FAILED, SUCCESS → DISBURSED | Compensation OS's *payout credit issued*, sent for every *ISP renewal confirmed* it credits (a manual claim, a collect, the install's first window, TAS's older release route) | TAS | Credit type connection payout. TAS ignores the credit's task reference and CSP: it marks **every** ISP renewal task: ACTION_REQUIRED of the connection, or, when none is open, **every** ISP renewal task: RESOLVED of it, skipping those already DISBURSED (ISS-RECHARGE-67). Discarded when the connection has neither | A claimed task normally ends DISBURSED, unless the credit failed (a settled CSP) | 8 |

### ISP renewal task badge · TAS

A third status field: the attention badge. It changes only what the CSP app shows.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| NORMAL | No badge | No | 6 |
| URGENT | Deadline near | No | none |
| OVERDUE | Deadline passed | No | none |

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → NORMAL | ISP renewal task: (new) → ACTION_REQUIRED | TAS | — | — | 6 |
| NORMAL → URGENT | The urgent timer | TAS | Never scheduled: the code leaves it as a to-do at task creation | — | none |
| NORMAL, URGENT → OVERDUE | The overdue timer | TAS | As above | — | none |

**Stays in step by:** TAS writes all three fields on the same row. They disagree routinely: a task can read
ACTION_REQUIRED with ISP renewal payout claim: DISBURSED (the credit landed before the task resolved, or a new task opened before it landed), RESOLVED with SUCCESS (a run succeeded and was never collected), or RESOLVED with DISBURSED for a task nobody claimed (a later credit on the same connection).

## Portal run

### Portal run · recharge automation

One attempt by recharge automation to renew the ISP plan on the CSP's ISP portal, using the portal login the CSP
saved. Its sub-status (wallet balance too low, customer not found, customer inactive on the portal, plan choice needed, login
failed and about 25 more) is a reason, not a state. The status a reason lands in depends on the portal family: one
family records a low ISP wallet balance as SYSTEM_ACTION_REQUIRED, the others as PARTNER_ACTION_REQUIRED. TAS and the
CSP app read only the sub-status, so both show the CSP the low-balance screen.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PROCESSING | Running | No | 7 |
| SUCCESS | Reported as done: the ISP plan was renewed; or its portal expiry already reached the customer entitlement end (no ISP renewal needed); or, on a portal that matches no known family, nothing was renewed ("renewal skipped due to error") | Yes | 7 |
| FAILED | Failed | Yes | 7 |
| PARTNER_ACTION_REQUIRED | Meant for the CSP to act (balance, login, portal details) | Yes | 7 |
| SYSTEM_ACTION_REQUIRED | Meant for Wiom to act (page changed, browser or network error); one portal family also writes it for a low ISP wallet balance | Yes | 7 |
| IN_PROGRESS | Defined; no executor writes it | No | none |
| PROCESSED | Defined; no executor writes it | No | none |
| SYSTEM_RECOVERY | Defined; no executor writes it | No | none |
| UNKNOWN | Any unrecognised result | Yes | none |

```mermaid
stateDiagram-v2
  [*] --> PROCESSING : TAS starts a run
  PROCESSING --> SUCCESS : renewed
  PROCESSING --> FAILED : failed
  PROCESSING --> PARTNER_ACTION_REQUIRED : CSP must act
  PROCESSING --> SYSTEM_ACTION_REQUIRED : Wiom must act
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PROCESSING | TAS's run request (ISP renewal payout claim: UNCLAIMED, FAILED → IN_PROGRESS) | recharge automation | The portal login is found by the portal id alone (ISS-RECHARGE-06) | Links the connection to that portal if it has none yet | 7 |
| PROCESSING → SUCCESS | The portal script finishes, or every portal family fails or discovery throws | recharge automation | The last case is a bypass that renews nothing (ISS-RECHARGE-54) | Result to TAS: ISP renewal payout claim: IN_PROGRESS → SUCCESS | 7 |
| PROCESSING → FAILED | The same | recharge automation | — | ISP renewal payout claim: IN_PROGRESS → FAILED | 7 |
| PROCESSING → PARTNER_ACTION_REQUIRED | The same | recharge automation | — | ISP renewal payout claim: IN_PROGRESS → FAILED | 7 |
| PROCESSING → SYSTEM_ACTION_REQUIRED | The same | recharge automation | — | ISP renewal payout claim: IN_PROGRESS → FAILED | 7 |

## Legacy ISP renewal task

### Legacy ISP renewal task · customer backend

An older CSP task row the customer backend writes for every plan slice, beside TAS's ISP renewal task. Nothing in
the repos read shows it to a CSP or resolves it. Stored as numbers with names in code.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| TODO | Open; stored as 0 | No | 2 |
| IN_PROGRESS | Stored as 1; nothing in the customer backend writes it | No | none |
| RESOLVED | Closed; stored as 2 | Yes | 1 |

```mermaid
stateDiagram-v2
  [*] --> TODO : plan slice after the first
  [*] --> RESOLVED : first plan
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → TODO | Every plan slice of a later recharge | customer backend | Written whether or not the ISP plan needs renewing | A silent push to the CSP owner | 2 |
| (new) → RESOLVED | The install's first plan | customer backend | First recharge | — | 1 |

## Advance-month ISP renewal

### Advance-month ISP renewal · Compensation OS

For an install whose ISP renewal covers more than one 30-day month (a dominance plan: 90 or 120 days), one row per
later month. Each counts as one ISP renewal in the bonus of the cycle its month falls in, at the CSP's tier rate
(earnings); the install month never counts. The Installation ISP Renewal Payout itself is paid once.

| State | Meaning | End state? | Steps |
|---|---|---|---|
| PENDING | Waiting for its bonus cycle | No | 1 |
| PROCESSED | Paid at cycle close | Yes | reached in other workflows |
| FAILED | Gate failed or the CSP settled | Yes | reached in other workflows |

```mermaid
stateDiagram-v2
  [*] --> PENDING : install ISP renewal confirmed, coverage over 30 days
```

| From → To | Trigger | System | Condition | Also moves | Step |
|---|---|---|---|---|---|
| (new) → PENDING | The install's *ISP renewal confirmed* (its reference marks an install) | Compensation OS | Coverage longer than one 30-day month; one row per later month; runs apart from the Installation ISP Renewal Payout | — | 1 |

## Measures and clocks

**Records with no status field:**
- **Plan rows** (customer backend): one row per plan slice of up to 28 days, with start and end. The customer's
  plan end is the latest end of any row, queued plans included. A recharge starts at the current plan end, or now
  if it has passed. Plan validity is meant to start on first ping (Operational Terminology §6); in code the plan's
  days start at activation, and no first-ping logic exists.
- **ISP renewal window** (Renewal Validator): one row per confirmation per connection, with window start and end, the
  CSP named, a reference (install or task) and two flags (approaching sent, expired sent). Connection Lifecycle OS
  keeps the latest end.
- **Customer entitlement end** (Customer Access Entitlement OS): overwritten by each recharge confirmed, never
  stacked there; stacking happens in the customer backend.
- **ISP renewal payout entry** (Compensation OS): a base payout credit per *ISP renewal confirmed*, at the event's
  rate or the base rate. The credit is the full amount even when the CSP has a correction debt, which it reduces by the same amount (ISS-RECHARGE-48). The count of these in a bonus cycle drives the Bonus
  (earnings).

**Clocks:**

| Clock | Owner | Runs from | Moves | Value |
|---|---|---|---|---|
| Pre-expiry, expiry and post-expiry messages | customer backend (timeline events) | Plan end | Messages only | 2 and 1 days before (only for plans longer than 2 days, at 05:30 India time), 4 hours before, at the end, days 1, 2, 5 and 8 after (code default and a database setting). A 2-day plan's first warning is the one 4 hours before the end |
| Day-15 lapse check | customer backend | Plan end | Connection: ACTIVE, PAUSED → PENDING_DEACTIVATION, unless the computed status reads paid | Plan-end date plus 15 days (`code default`, written in the code); the day-11 lapse event re-arms it at plus 4 days. It reads neither the grace period days nor any zone, so a plan not set to 15 gets a pickup start that differs from the grace period end the customer backend computes (ISS-NBREC-110 (Medium), ISS-NBREC-260 (Medium); the owner's intent, a grace period that may differ by zone: [step 5](steps/05-expiry-grace-period-lapse.md)) |
| Autopay debit | customer backend | Plan end | A debit attempt 37 hours before the end (plans of 28 days or more only) | code default |
| Access cut-off delay | Customer Access Entitlement OS | Customer entitlement end | Customer access: CAEO_STATE_ENABLED → CAEO_STATE_BLOCKED, checked once when the expiry arrives | Meant as a day; its `code default` is 86400 with no unit, which the code reads as 86,400 milliseconds: 86 seconds |
| Window approaching | Renewal Validator | ISP renewal window end | Supply obligation: (new) → OPEN, if a sweep runs | 48 hours before the end, code default |
| Window expired | Renewal Validator | ISP renewal window end | Connection: ACTIVE → PAUSED, if a sweep runs | At the end |
| First window | Renewal Validator | The seed: activation after an accepted proof; otherwise when the Renewal Validator processes the seed | The first expiry | 30 days standard; 90 or 120 for the pilot; or activation plus 89 or 29 days after a proof review, code default |
| Claim window | TAS | Old window end (proactive) or task creation (reactive), fixed at creation | The window a claim sends back; a claim after its end writes a window already over | Plus 1 to plus 29 days, code default |
| Claim countdown | TAS | Task creation | Nothing; shown on the card | 2 working hours, code default |
