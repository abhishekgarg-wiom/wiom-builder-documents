# Recharge to ISP Renewal · Core

**Status:** DRAFT · **As of:** 2026-10-08 · Read with `../USING-WORKFLOW-CONTEXT.md`.

## 1. Purpose and outcomes

This workflow keeps a connection paid for on both sides. The **customer** pays Wiom by **recharge** for PayG plans
of a few days at a time; the **CSP** pays its upstream ISP for the connection's **ISP plan** by **ISP renewal** and
earns an **ISP renewal payout** from Wiom. The two are different events with different payers, payees and lengths,
and the code runs them on two separate clocks: the customer's plan end (customer backend) and the ISP renewal window
end (Renewal Validator). They meet in one place: Customer Access Entitlement OS, which asks the CSP for an ISP renewal
only while the customer still has days.

It starts with the first plan the install creates (extra internet days, and the CSP's proof of the first ISP renewal),
runs through every recharge, and ends each cycle when the Renewal Validator confirms the CSP's ISP renewal or the
window runs out. A lapse hands off to netbox-recovery; the payouts hand off to earnings.

**Working looks like:** the customer recharges before the plan ends and keeps service throughout; TAS asks the CSP to
renew the ISP plan two days before the window ends; the CSP renews it and claims once; Compensation OS pays what the
app promised; a customer who stops paying stops costing the CSP an ISP renewal; every record agrees.

**Failing looks like:** the app tells a paying customer the payment failed, or the customer pays twice; a paid
recharge never reaches the CSP platform; TAS never asks the CSP, asks it for a customer who left, or Compensation OS
pays it for an ISP renewal nobody did; Connection Lifecycle OS pauses a connection while its customer pays; one CSP
claims, or spends from, another CSP's connection.

## 2. Actors

What each actor can do, when, and what they are told: [01-actions.md](01-actions.md).

| Actor | Interfaces | What they gain or lose |
|---|---|---|
| [Customer](01-actions.md#customer) | Customer app (chat banner, plans, bill, payment, My Rewards, AutoPay, history); chat messages and pushes | Days of internet per recharge; extra internet days at install; rewards; an autopay discount. Loses the Netbox and any deposit refund after the day-15 lapse check |
| [CSP owner](01-actions.md#csp-owner) | CSP app (install proof, home feed card, ISP renewal list or automation screens, Connections); pushes | + install payout; + ISP renewal payout per confirmed ISP renewal, which also counts towards the Bonus; − the ISP plan's cost on its own ISP portal |
| [Admin](01-actions.md#admin) (Manager Plus, Manager) | CSP app; pushes | None of its own: acts for the owner |
| [Technician](01-actions.md#technician) | Technician's app, during the install | Nothing in this workflow; tells the customer about the extra internet days |
| [Proof reviewer](01-actions.md#proof-reviewer) (Wiom Hub user, team UNKNOWN) | Wiom Hub ISP Verification (review queue, enable CSPs, dominance opt-in) | — |
| [Customer records user](01-actions.md#customer-records-user) (Wiom Hub user, team UNKNOWN) | Wiom Hub customer detail (plan and billing, network diagnostics, chat, coupons), a CSP's pending ISP renewal tab, Refund Requests, CSP Customer Migration | — |

## 3. Systems and interfaces

```mermaid
flowchart LR
  CUST([Customer]) --> CAPP[Customer app]
  CSP([CSP or Admin]) --> CSPAPP[CSP app]
  TECH([Technician]) --> TAPP[Technician's app]
  HUBU([Wiom Hub users]) --> HUB[Wiom Hub]

  CAPP -- "transaction: plan, coupon, offer" --> PAY[Legacy payment service]
  PAY -- "payment captured, autopay result" --> CB[Customer backend]
  CB -- "autopay debit, refund" --> PAY
  CAPP -- "status, mandate stop, history" --> CB
  CAPP -- "plan list" --> CPS[Customer profile service]
  CAPP -- "offers, rewards" --> OFF[Customer offer service]
  CB -- "offer reward on a recharge" --> OFF
  OFF -- "reward plan" --> CB
  CB -- "close deposit order" --> CPS
  CB -- "reminder workflows" --> MO[Message orchestrator]
  MO -- "chat messages, pushes" --> CAPP
  EXEC[Timeline executor, UNKNOWN] -. "fire timeline events" .-> CB
  TAS[TAS] -- "create account at the speed test" --> BS[Booking service]
  BS -- "first plan" --> CB
  CB -- "close cash and pickup records, as retained" --> LEG[Legacy system]
  CB -- "lapse deactivation request" --> CLO[Connection Lifecycle OS]
  CB -- "recharge paid" --> BR[Bridge service]
  CB -- "recharge paid" --> INV[Inventory system]
  BR -- "payment confirmed" --> CRV[Customer Recharge Validator]
  POLL[Expiry poll caller, UNKNOWN] -. "expiry poll" .-> CRV
  GW -. "sweep triggers, no token" .-> RV
  GW -. "expiry poll trigger, no token" .-> CRV
  CRV -- "recharge confirmed, entitlement expired" --> CAEO[Customer Access Entitlement OS]
  CLO -- "activated, paused, rescued, deactivated" --> CAEO
  CAEO -- "rescue intent" --> CLO
  CLO -- "rescued" --> ACO[Asset Custody OS]
  CAEO -- "entitlement refreshed" --> RV[Renewal Validator]
  SWEEP[Sweep caller, UNKNOWN] -. "window sweeps" .-> RV
  RV -- "window approaching" --> CAEO
  RV -- "ISP renewal confirmed, window expired" --> CLO
  CAEO -- "supply renewal needed or resolved" --> TAS
  TAS -- "task created" --> NOT[CSP notification service]
  NOT -- "push" --> CSPAPP
  CSPAPP --> GW[CSP gateway]
  TAPP --> GW
  GW -- "tasks, amount, automation run" --> TAS
  GW -- "ISP renewal claims" --> RV
  GW -- "portal login, install proof" --> RA[Recharge automation]
  TAS -- "install verification, portal run" --> RA
  RA -- "renew the ISP plan" --> ISPP[ISP portal]
  RA -- "run result" --> TAS
  RA -- "install seed" --> RV
  HUB -- "proof verdicts, verification list" --> RA
  HUB -- "dominance enrolment" --> RV
  HUB -- "refund, plan setting" --> CB
  RV -- "ISP renewal confirmed" --> COMP[Compensation OS]
  COMP -- "payout credit issued" --> TAS
  COMP -- "payout push" --> NOT
```

## 4. Journey

```mermaid
flowchart TD
  START([Install: speed test, then the customer's Handshake]) --> S1[1 First plan and first ISP renewal]
  S1 -->|proof waits for a reviewer| WAIT([No window, no install payout yet])
  S1 -->|first plan| S4[4 Recharge reaches the CSP platform]
  S1 -->|first window| S6[6 ISP renewal window approaches, task raised]
  S5[5 Expiry, grace and lapse] --> S2[2 Customer recharges]
  S5 --> S3[3 Autopay debit]
  S2 --> S4
  S3 --> S4
  S3 -->|debit fails| S5
  S4 -->|new plan end| S5
  S4 -->|pending deactivation| RESCUE([netbox-recovery: rescue])
  S4 -->|connection paused| S6
  S4 -.->|dropped or wrong connection| LOSTR([Plan on the customer side only])
  S5 -->|day-15 lapse check| LAPSE([netbox-recovery: pickup])
  S5 -->|entitlement expired| DISS([Task resolved, customer expired])
  S6 --> S7[7 CSP renews the ISP plan and claims]
  S6 -.->|no sweep, or no customer days| NOTASK([No task])
  S7 -->|claim accepted| S8[8 ISP renewal confirmed or window runs out]
  S7 -.->|refused or never claimed| S8
  S8 -->|confirmed| PAID([ISP renewal payout, earnings])
  S8 -->|next window| S6
  S8 -->|missed, customer has days| S7
  S8 -->|customer expired| DISS
  S8 -->|missed, customer has no days| PAUSED([Connection paused, waits for a recharge])
  PAUSED -.-> S2
```

## 5. Problem router

| If the problem is about… | Actor section | Lifecycle | Read steps |
|---|---|---|---|
| The customer paid but the app said failed, or the customer paid twice | [Customer](01-actions.md#customer) | Timeline event | 2, 4 |
| The customer paid, yet the banner still says net inactive | [Customer](01-actions.md#customer) | Customer access | 2, 5, 4 |
| The customer recharged but has no service | [Customer](01-actions.md#customer) | Customer access, Connection | 4, 8 |
| The plan's dates or days differ from what the bill, the Technician or the success screen said; a new customer thinks the free days were a paid recharge | [Technician](01-actions.md#technician) | Reward | 1, 2 |
| Reminders went out at the wrong time, or a lapse fired early | [Customer](01-actions.md#customer) | Timeline event, Customer status | 5 |
| Autopay was stopped but still debits, or restart fails | [Customer](01-actions.md#customer) | Autopay mandate | 3 |
| A recharge after the pickup started did not stop it, or the deposit refund vanished | [Customer](01-actions.md#customer) | Connection, Netbox custody, Customer security deposit order | 4, 2 |
| The CSP got no ISP renewal task though the window is ending | [CSP owner](01-actions.md#csp-owner) | Supply obligation, ISP renewal task | 6, 4, 1 |
| The CSP is asked to renew for a customer who stopped paying | [CSP owner](01-actions.md#csp-owner) | Customer access, Supply obligation | 5, 8, 6 |
| Open ISP renewal cards for connections that ended | [CSP owner](01-actions.md#csp-owner) | ISP renewal task | 6, 8 |
| "Could not release commission" on a claim | [CSP owner](01-actions.md#csp-owner) | ISP renewal task, Connection | 7 |
| Automation renewed on the portal but the connection still paused, or no payout | [CSP owner](01-actions.md#csp-owner) | Portal run, ISP renewal payout claim | 7, 8 |
| The CSP was told ₹300 but the wallet shows something else | [CSP owner](01-actions.md#csp-owner) | ISP renewal payout claim | 7, 8 |
| Payouts for ISP renewals nobody did, or for another CSP's connection | [Admin](01-actions.md#admin) | Connection, ISP renewal task | 7, 8 |
| One CSP's automation spent another CSP's ISP wallet | [CSP owner](01-actions.md#csp-owner) | Portal run | 7 |
| Install proof stuck "being verified" | [Proof reviewer](01-actions.md#proof-reviewer) | Install verification, Proof review | 1 |
| No install payout, or no ISP renewal window after install | [Proof reviewer](01-actions.md#proof-reviewer) | Install verification, Dominance choice | 1, 8 |
| A refunded recharge kept its days, or the refund never landed | [Customer records user](01-actions.md#customer-records-user) | Recharge refund request, Recharge refund payout | 2, 4 |
| A refund or CSP deduction dispute: did the customer have service, did the CSP renew | [Customer records user](01-actions.md#customer-records-user) | ISP renewal task, Connection | 8, 7, 2 |
| A Manager cannot see which ISP renewals were paid | [Admin](01-actions.md#admin) | ISP renewal payout claim | 8, 7 |
| Two ISP renewal task lists disagree | [Customer records user](01-actions.md#customer-records-user) | Legacy ISP renewal task, ISP renewal task | 2, 6 |

## 6. Entities and their states

States, transitions and measures: [02-lifecycles.md](02-lifecycles.md).

| Entity | Status fields (owning system) | Steps |
|---|---|---|
| Customer | [Customer status](02-lifecycles.md#customer) (customer backend) | 2, 5 |
| Autopay mandate | [Autopay mandate](02-lifecycles.md#autopay-mandate) (customer backend) | 3 |
| Timeline event | [Timeline event](02-lifecycles.md#timeline-event) (customer backend) | 2, 3, 5 |
| Recharge refund request | [Recharge refund request](02-lifecycles.md#recharge-refund-request) · Recharge refund payout (customer backend) | 2 |
| Reward | [Reward](02-lifecycles.md#reward) (customer offer service) | 1, 2 |
| Customer security deposit order | [Customer security deposit order](02-lifecycles.md#customer-security-deposit-order) (customer profile service) | 2 |
| Customer access record | [Customer access](02-lifecycles.md#customer-access-record) · Connection copy (Customer Access Entitlement OS) | 1, 4, 5, 8 |
| Supply obligation | [Supply obligation](02-lifecycles.md#supply-obligation) (Customer Access Entitlement OS) | 5, 6, 8 |
| Connection | [Connection](02-lifecycles.md#connection) (Connection Lifecycle OS) | 1, 4, 5, 8 |
| Netbox | [Netbox custody](02-lifecycles.md#netbox) (Asset Custody OS) | 4 |
| Install verification | [Install verification](02-lifecycles.md#install-verification) · Proof review (recharge automation) | 1 |
| CSP dominance enrolment | [Dominance choice](02-lifecycles.md#csp-dominance-enrolment) (Renewal Validator) | 1 |
| ISP renewal task | [ISP renewal task](02-lifecycles.md#isp-renewal-task) · ISP renewal payout claim · ISP renewal task badge (TAS) | 6, 7, 8 |
| Portal run | [Portal run](02-lifecycles.md#portal-run) (recharge automation) | 7 |
| Legacy ISP renewal task | [Legacy ISP renewal task](02-lifecycles.md#legacy-isp-renewal-task) (customer backend) | 1, 2 |
| Prepaid month credit | [Prepaid month credit](02-lifecycles.md#prepaid-month-credit) (Compensation OS) | 1 |

Plan rows, the ISP renewal window and the customer entitlement end have no status field; see
[Measures and clocks](02-lifecycles.md#measures-and-clocks).

## 7. What drives behaviour

1. **Two clocks, joined in one place.** The customer's plan end drives reminders and the day-15 lapse check; the ISP
   renewal window end drives the CSP's work. Customer Access Entitlement OS asks for an ISP renewal only while the
   customer entitlement outlasts the window. See [step 6](steps/06-isp-renewal-task.md).
2. **Clocks may not tick.** The window sweeps' scheduler is removed in code, the expiry poll has no caller, the grace
   check runs once, the timeline executor is outside the repos, and TAS's ISP renewal timers are never set. Without
   outside callers (UNKNOWN), no proactive task, no pause and no block happens; the CSP gateway exposes the sweeps and
   the expiry poll with no token, a possible caller path. See [step 5](steps/05-expiry-grace-lapse.md).
3. **One message joins the customer side to the CSP platform, and nothing reconciles them.** A recharge can be
   dropped, applied to the wrong connection or arrive before the access record (every install's first plan,
   ISS-RECHARGE-12); the customer backend still has the plan. See [step 4](steps/04-recharge-validated.md).
4. **The ISP renewal claim rests on the caller's word.** No proof, no ownership check, and the claim sets its own
   window; an older route pays on every call (ISS-RECHARGE-01, ISS-RECHARGE-02, ISS-RECHARGE-03, ISS-RECHARGE-07). See
   [step 7](steps/07-csp-isp-renewal.md).
5. **The install proof is the only evidence step.** It gates the first window and the install payout, and has no
   timer. See [step 1](steps/01-first-plan-at-install.md).
6. **Money.** The customer pays Wiom through the legacy payment service. The CSP earns the install payout (the base
   rate, prod UNKNOWN; ₹750 or ₹1,000 in the pilot) and an ISP renewal payout per confirmation at the base rate; the
   CSP app shows ₹300 whatever Compensation OS pays, and each confirmation counts towards the Bonus. Every credit is
   paid in full and clears any correction debt by as much (ISS-RECHARGE-48). The CSP pays its ISP from its own portal
   wallet. See [step 8](steps/08-isp-renewal-outcome.md).
7. **Nothing read switches internet.** The customer backend writes plan ends; Customer Access Entitlement OS's block
   and enable signals have no subscriber; a paused connection has no known effect on service. See
   [step 5](steps/05-expiry-grace-lapse.md).
8. **Information gaps.** Nothing tells the customer about the CSP's ISP renewal; the app shows no expiry date or
   countdown and can say "success" or "failed" against the truth. Nothing tells the CSP that a customer recharged;
   the CSP app shows ₹300, a countdown that moves nothing, and cards for ended connections. [01-actions.md](01-actions.md) holds the detail.
9. **Four status computations.** The customer backend's wallet-policy, active-plan, customer-state and app status
   each answer "paid?" differently; the stored Customer status lags. See [step 5](steps/05-expiry-grace-lapse.md).
10. **Two flows and two task systems.** A per-CSP setting written outside the code picks manual claims or portal
    automation; automation success confirms nothing until the CSP collects. TAS's ISP renewal task runs beside a
    legacy task row nothing reads. See [step 7](steps/07-csp-isp-renewal.md).

## 8. Hand-offs with other workflows

netbox-recovery, booking-to-install and service-task-to-resolution have folders; the others have none yet.

| Direction | Other workflow | What crosses | Record and owner | Step |
|---|---|---|---|---|
| In | booking-to-install (`install-task-lifecycle`, `install-execution-wizard`) | The first plan request at the speed test; the Handshake that activates the connection; the install verification request; the proof state on the install card | Plan rows (customer backend); Connection (Connection Lifecycle OS); Install verification (recharge automation) | 1 |
| In | `customer-acquisition-booking` | The booking group and plan that pick the first plan | Booking (booking service) | 1 |
| Out | netbox-recovery (`netbox-recovery`) | The day-15 lapse check starts a pickup; a recharge rescues it; every plan closes the deposit order; a recharge closes the legacy pickup records | Connection; Netbox custody; Customer security deposit order; legacy pickup record | 2, 4, 5 |
| Out | `installation-payout-credit`, `bonus-qualification-window`, `earnings-cycle-payout`, `csp-wallet-withdrawal` | The install payout, each ISP renewal payout credit, prepaid month credits, and their count towards the Bonus | Payout entries and Prepaid month credit (Compensation OS); wallet (Payment Settlement OS) | 1, 8 |
| Shared | service-task-to-resolution (`restore-flow`) | A connection paused for a missed ISP renewal looks like a supply fault to a customer who calls | Connection; Customer access | 8 |
| In | service-task-to-resolution (`restore-flow`) | The chat's plan-expired gate sends a customer who raises a problem to recharge; a recharge-expired service task is closed directly and kept out of CSP scoring | Service task (Support Resolution OS) | 2, 5 |
| In | netbox-recovery (`netbox-recovery`) | A rescue that lands PAUSED moves Customer access to CAEO_STATE_BLOCKED_BY_SUPPLY and opens a reactive supply obligation, which is ISP renewal work for the CSP | Customer access; Supply obligation (Customer Access Entitlement OS) | 4, 6 |
| In | `csp-exit-journey`, `platform-initiated-exit`, `enforcement-standing-ladder` | Nothing: exit and enforcement are meant to stop new ISP renewal tasks, but their subscriptions are never registered, so exiting and suspended CSPs still get tasks; open ones stay | ISP renewal task (TAS) | 6 |
| Shared | `threshold-attention-ladder`, `bell-inbox`, `attention-ack` | The badge ladder never moves for this family; bell items never arrive; card acknowledgements | ISP renewal task badge (TAS) | 6 |
| Shared | `pathshala-agreement-onboarding`; PayG plan migration (no slug) | PayG consent; migration coupons and the free-trial carousel; migrated customers' messages | Plan rows and coupons (customer backend) | 2 |
| Shared | Wiom Net (no slug) | The day-18 coupon event on long plans | Coupon (customer backend) | 2 |
| In | CSP customer migration (no slug) | ISP renewal tasks inserted by Wiom Hub | ISP renewal task (TAS) | 6 |

## 9. Unknowns, and where reality may differ

Systems run side by side: the legacy payment service (not in the repos read) takes customer payments while a newer
payments service with a recharge intent has no caller; TAS's ISP renewal task runs beside the customer backend's legacy
task row; the customer backend's ISP coverage flag guesses ISP renewal needs that nothing on the CSP platform reads.

| Unknown | What it would change | Who or what settles it |
|---|---|---|
| Who fires the customer backend's timeline events, and how late | Every reminder and the day-15 lapse check | Infrastructure owners; executor logs |
| Who calls the window sweeps and the expiry poll in prod, directly or through the CSP gateway's open trigger routes | Whether proactive tasks, pauses and blocks happen at all | Infrastructure owners; Renewal Validator and Customer Recharge Validator logs |
| What stops or restores a customer's internet | Whether lapses and pauses matter to the customer. Daily data use per connection is already visible in Wiom Hub's network diagnostics, so whether service continued can be checked per case | Network and session service owners; the data-usage aggregator |
| Which queue and topic carry captured payments, and whether both do | Double plans | Legacy payment service owners |
| The base payout rate, grace window, install verification switch and automatic approval in prod | Payouts, blocks, who must send proof | Parameter Store |
| Which CSPs are on the automation flow, and who sets it | Who can use portal automation | CSP gateway data |
| Whether the legacy first-recharge release and TAS's older release route still pay | Legacy money paths | Legacy incentive and ISP integration service owners |
| What a Wiom Hub refund does to the plan and the customer entitlement | Whether refunded days stay | Customer backend and payment logs |
| Which teams use the proof review and refund pages | Who owns the queues | Wiom Hub permissions |
| The message texts for reminders, success and offers | What the customer is told | Message templates |
