# Recharge to ISP Renewal · Core

**Status:** DRAFT · **As of:** 2026-10-09 · Read with `../USING-WORKFLOW-CONTEXT.md`.

## 1. Purpose and outcomes

This workflow keeps a connection paid for on both sides. The **customer** pays Wiom by **recharge** for PayG plans
of a few days at a time; the **CSP** pays its upstream ISP for the connection's **ISP plan** by **ISP renewal** and
earns an **ISP renewal payout** from Wiom. The two are different events with different payers, payees and lengths,
and the code runs them on two separate clocks: the customer's plan end (customer backend) and the ISP renewal window
end (Renewal Validator). They meet in one place: Customer Access Entitlement OS, which asks the CSP for an ISP renewal
only while the customer still has days.

It starts with the first plan the install creates and the CSP's proof of the first ISP renewal, which address-to-install
hands over during the install and the Wiom Ops team reviews. It runs through every recharge (payment, autopay,
validation, the grace period, lapse, plan refunds and refund disputes) and ends each cycle when the Renewal Validator
confirms the CSP's ISP renewal or the window runs out. A lapse hands off to netbox-recovery. Payouts hand off to
earnings at the credit: the Installation ISP Renewal Payout's verification and release, and every payout after it is
credited, are earnings' work.

**Working looks like:** the customer recharges before the plan ends and keeps service throughout; TAS asks the CSP to
renew the ISP plan two days before the window ends; the CSP renews it and claims once; Compensation OS pays what the
app promised; a customer who stops paying stops costing the CSP an ISP renewal; a refund the Wiom CX team approves
reaches the customer; every record agrees.

**Failing looks like:** the app tells a paying customer the payment failed, or the customer pays twice; a paid
recharge never reaches the CSP platform; TAS never asks the CSP, asks it for a customer who left, or Compensation OS
pays it for an ISP renewal nobody did; Connection Lifecycle OS pauses a connection while its customer pays; one CSP
claims, or spends from, another CSP's connection; a proof waits for review with no end.

## 2. Actors

What each actor can do, when, and what they are told: [01-actions.md](01-actions.md).

| Actor | Interfaces | What they gain or lose |
|---|---|---|
| [Customer](01-actions.md#customer) | Customer app (chat banner, plans, bill, payment screens, My Rewards, My Coupons, AutoPay, payment history); chat messages and pushes | Days of internet per recharge; the Acquisition Offer's extra internet days at install (groups I, I1, I3); an offer's extra internet days (an entitlement extension); an autopay discount. Loses the Netbox and any deposit refund after the day-15 lapse check |
| [CSP owner](01-actions.md#csp-owner) | CSP app (install card proof, home feed card, ISP renewal list or automation screens, Connections, wallet); pushes | + ISP renewal payout per confirmed ISP renewal, which also counts towards the Bonus; + the Installation ISP Renewal Payout once the proof is accepted (earnings); − the ISP plan's cost on its own ISP portal |
| [Admin](01-actions.md#admin) (Manager Plus, Manager) | CSP app; pushes | None of its own: acts for the owner |
| [Technician](01-actions.md#technician) | Technician App, during the install | Nothing in this workflow; tells the customer about the first plan's days |
| [Wiom Ops team](01-actions.md#wiom-ops-team) | Wiom Hub ISP Verification: review queue, Enable CSPs, Dominance Opt-In | Decides the ISP renewal proof, which opens the first window; sets which CSPs send proof and which get the pilot plan |
| [Wiom CX team](01-actions.md#wiom-cx-team) | Wiom Hub customer detail (plan and billing, network diagnostics, chat), Refund Requests | Raises and decides plan refunds; settles refund disputes |
| [Other Wiom staff (team UNKNOWN)](01-actions.md#other-wiom-staff-team-unknown) | Wiom Hub coupons and plan setting, a CSP's pending ISP renewal tab, offer engine, CSP Customer Migration | Sets the levers: recharge offers, coupons, migrations |

## 3. Systems and interfaces

```mermaid
flowchart LR
  CUST([Customer]) --> CAPP[Customer app]
  CSP([CSP or Admin]) --> CSPAPP[CSP app]
  TECH([Technician]) --> TAPP[Technician App]
  HUBU([Wiom Ops team, Wiom CX team, other Wiom staff]) --> HUB[Wiom Hub]

  CAPP -- "transaction: plan, coupon, offer" --> PAY[Legacy payment service]
  CAPP -- "payment checks" --> PAY
  PAY -- "payment captured, autopay result" --> CB[Customer backend]
  CB -- "autopay debit, refund message" --> PAY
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
  CB -- "close cash and pickup records, as retained" --> LEG[Legacy tickets service]
  CB -- "lapse deactivation request" --> CLO[Connection Lifecycle OS]
  CB -- "recharge paid" --> BR[Bridge service]
  CB -- "recharge paid" --> INV[Inventory system]
  BR -- "payment confirmed" --> CRV[Customer Recharge Validator]
  POLL[Expiry poll caller, none in the code read] -. "expiry poll" .-> CRV
  CRV -- "recharge confirmed, entitlement expired" --> CAEO[Customer Access Entitlement OS]
  CLO -- "activated, paused, rescue, deactivated" --> CAEO
  CAEO -- "rescue intent" --> CLO
  CLO -- "rescue" --> ACO[Asset Custody OS]
  CAEO -- "entitlement refreshed" --> RV[Renewal Validator]
  SWEEP[Sweep caller, none in the code read] -. "window sweeps" .-> RV
  RV -- "window approaching" --> CAEO
  RV -- "ISP renewal confirmed, window expired" --> CLO
  CAEO -- "ISP renewal needed, or no longer needed" --> TAS
  TAS -- "task created" --> NOT[CSP notification service]
  NOT -- "push" --> CSPAPP
  CSPAPP --> GW[CSP gateway]
  TAPP --> GW
  GW -. "sweep triggers, no token" .-> RV
  GW -. "expiry poll trigger, no token" .-> CRV
  GW -- "tasks, amount, automation run" --> TAS
  GW -- "ISP renewal claims" --> RV
  GW -- "portal login, proof photos, proof status" --> RA[Recharge automation]
  TAS -- "install verification request, portal run" --> RA
  RA -- "proof status, run result" --> TAS
  RA -- "renew the ISP plan" --> ISPP[ISP portal]
  RA -- "install seed" --> RV
  HUB -- "proof verdicts, verification list" --> RA
  HUB -- "dominance enrolment" --> RV
  HUB -- "refunds, plan setting, coupons" --> CB
  HUB -- "recharge offers" --> OFF
  HUB -- "migration tasks" --> TAS
  RV -- "ISP renewal confirmed" --> COMP[Compensation OS]
  COMP -- "payout credit issued" --> TAS
  COMP -- "payout push" --> NOT
```

## 4. Journey

```mermaid
flowchart TD
  START([address-to-install: speed test, then the task completion handshake, happy code]) --> S1[1 First plan and the ISP renewal proof]
  S1 -->|proof waits for the Wiom Ops team| WAIT([No window yet])
  S1 -->|first plan| S4[4 Recharge reaches the CSP platform]
  S1 -->|first window| S6[6 ISP renewal window approaches, task raised]
  S1 -->|Installation ISP Renewal Payout credited| EARN([earnings])
  S5[5 Expiry, grace period and lapse] --> S2[2 Customer recharges]
  S5 --> S3[3 Autopay debit]
  S2 --> S4
  S3 --> S4
  S2 -->|plan refund| REF([Refund raised and decided, plan stays])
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
| The customer paid, yet the banner still says net inactive, or the recharge has no service | [Customer](01-actions.md#customer) | Customer access, Connection | 2, 4, 8 |
| The customer cannot tell how many days are left, or the first plan's extra internet days ran out with no warning (the customer's own history) | [Customer](01-actions.md#customer) | Timeline event | 1, 5, 2 |
| The plan's days differ from what the bill, the Technician or the success screen said; the offer's extra internet days never came | [Technician](01-actions.md#technician) | Reward, Recharge offer | 1, 2 |
| Reminders went out at the wrong time, or a lapse fired early | [Customer](01-actions.md#customer) | Timeline event, Customer status | 5 |
| Autopay was stopped but still debits, or restart fails | [Customer](01-actions.md#customer) | Autopay mandate | 3 |
| A recharge after the pickup started did not stop it, or the deposit refund vanished | [Customer](01-actions.md#customer) | Connection, Netbox custody, Customer security deposit order | 4, 2 |
| The CSP got no ISP renewal task though the window is ending, or is asked for a customer who stopped paying | [CSP owner](01-actions.md#csp-owner) | Supply obligation, ISP renewal task | 6, 5, 8 |
| Open ISP renewal cards for connections that ended | [CSP owner](01-actions.md#csp-owner) | ISP renewal task | 6, 8 |
| "Could not release commission", or automation renewed on the portal but the connection still paused or nothing was paid | [CSP owner](01-actions.md#csp-owner) | ISP renewal payout claim, Portal run, Connection | 7, 8 |
| The CSP was told ₹300 but the wallet shows something else, or a CSP or Admin cannot see which ISP renewals they did | [Admin](01-actions.md#admin) | ISP renewal payout claim | 8, 7 |
| Payouts for ISP renewals nobody did, for another CSP's connection, or from another CSP's ISP wallet | [CSP owner](01-actions.md#csp-owner) | Connection, ISP renewal task, Portal run | 7, 8 |
| A proof stuck "being verified", no first window after install, or a reviewer's past decisions | [Wiom Ops team](01-actions.md#wiom-ops-team) | Proof review, Install verification | 1 |
| A refunded recharge kept its days, the refund never landed, or the refund amount differs from the preview | [Wiom CX team](01-actions.md#wiom-cx-team) | Recharge refund request, Recharge refund payout | 2 |
| A refund or CSP deduction dispute: did the customer have service, did the CSP renew, in what order (the connection's history) | [Wiom CX team](01-actions.md#wiom-cx-team) | ISP renewal task, Connection | 8, 7, 2 |
| A recharge offer reached the wrong customers | [Other Wiom staff (team UNKNOWN)](01-actions.md#other-wiom-staff-team-unknown) | Recharge offer | 2 |
| Which CSPs must send proof | [Wiom Ops team](01-actions.md#wiom-ops-team) | Install verification | 1 |
| A CSP's dominance enrolment, its first window length or pilot rate | [Wiom Ops team](01-actions.md#wiom-ops-team) | Dominance choice, Advance-month ISP renewal | 1 |
| A Wiom Hub user's own past changes (offers, coupons, migrations) | [Other Wiom staff (team UNKNOWN)](01-actions.md#other-wiom-staff-team-unknown) | Recharge offer, ISP renewal task | 2, 6 |
| An ISP renewal card's urgency never changes, or Customer Access Entitlement OS's copy of the connection disagrees with the connection | [CSP owner](01-actions.md#csp-owner) | ISP renewal task badge, Connection copy | 6, 4 |
| A proof approved by the photo reading, or the reading missing from the review | [Wiom Ops team](01-actions.md#wiom-ops-team) | Photo reading, Proof review | 1 |
| Two ISP renewal task lists disagree | [Other Wiom staff (team UNKNOWN)](01-actions.md#other-wiom-staff-team-unknown) | Legacy ISP renewal task, ISP renewal task | 2, 6 |

## 6. Entities and their states

States, transitions and measures: [02-lifecycles.md](02-lifecycles.md).

| Entity | Status fields (owning system) | Steps |
|---|---|---|
| Customer | [Customer status](02-lifecycles.md#customer) (customer backend) | 2, 5 |
| Autopay mandate | [Autopay mandate](02-lifecycles.md#autopay-mandate) (customer backend) | 3 |
| Timeline event | [Timeline event](02-lifecycles.md#timeline-event) (customer backend) | 2, 3, 5 |
| Recharge refund request | [Recharge refund request](02-lifecycles.md#recharge-refund-request) · Recharge refund payout (customer backend) | 2 |
| Reward | [Reward](02-lifecycles.md#reward) (customer offer service) | 1, 2 |
| Recharge offer | [Recharge offer](02-lifecycles.md#recharge-offer) (customer offer service) | 2 |
| Customer security deposit order | [Customer security deposit order](02-lifecycles.md#customer-security-deposit-order) (customer profile service) | 2 |
| Customer access record | [Customer access](02-lifecycles.md#customer-access-record) · Connection copy (Customer Access Entitlement OS) | 1, 4, 5, 8 |
| Supply obligation | [Supply obligation](02-lifecycles.md#supply-obligation) (Customer Access Entitlement OS) | 5, 6, 8 |
| Connection | [Connection](02-lifecycles.md#connection) (Connection Lifecycle OS) | 1, 4, 5, 8 |
| Netbox | [Netbox custody](02-lifecycles.md#netbox) (Asset Custody OS) | 4 |
| Install verification | [Install verification](02-lifecycles.md#install-verification) · Proof review · Photo reading (recharge automation) | 1 |
| CSP dominance enrolment | [Dominance choice](02-lifecycles.md#csp-dominance-enrolment) (Renewal Validator) | 1 |
| ISP renewal task | [ISP renewal task](02-lifecycles.md#isp-renewal-task) · ISP renewal payout claim · ISP renewal task badge (TAS) | 6, 7, 8 |
| Portal run | [Portal run](02-lifecycles.md#portal-run) (recharge automation) | 7 |
| Legacy ISP renewal task | [Legacy ISP renewal task](02-lifecycles.md#legacy-isp-renewal-task) (customer backend) | 1, 2 |
| Advance-month ISP renewal | [Advance-month ISP renewal](02-lifecycles.md#advance-month-isp-renewal) (Compensation OS) | 1 |

Plan rows, the ISP renewal window and the customer entitlement end have no status field; see
[Measures and clocks](02-lifecycles.md#measures-and-clocks).

## 7. What drives behaviour

1. **Two clocks, joined in one place.** The customer's plan end drives reminders and the day-15 lapse check; the ISP
   renewal window end drives the CSP's work. Customer Access Entitlement OS asks for an ISP renewal only while the
   customer entitlement outlasts the window. See [step 6](steps/06-isp-renewal-task.md).
2. **Clocks may not tick.** The window sweeps' scheduler is removed in code, the expiry poll has no caller, the access
   cut-off delay is checked once, the timeline executor is outside the repos, and TAS's ISP renewal timers are never set. Nothing
   in the code read calls the sweeps or the poll, so the code alone opens no proactive task, pauses nothing and blocks
   nobody; the CSP gateway exposes the sweeps and the expiry poll with no token, a possible caller path. See [step 5](steps/05-expiry-grace-period-lapse.md).
3. **One message joins the customer side to the CSP platform, and nothing reconciles them.** A recharge can be
   dropped, applied to the wrong connection or arrive before the access record (every install's first plan,
   ISS-RECHARGE-12); the customer backend still has the plan. See [step 4](steps/04-recharge-validated.md).
4. **The ISP renewal claim rests on the caller's word.** No proof, no ownership check, and the claim sets its own
   window; an older route pays on every call (ISS-RECHARGE-01, ISS-RECHARGE-02, ISS-RECHARGE-03, ISS-RECHARGE-07). See
   [step 7](steps/07-csp-isp-renewal.md).
5. **The Installation ISP renewal proof is the only evidence step, and it has no end and no real gate.** It gates the
   first window; no timer ends it, both apps promise 48 hours, and its review routes check no caller (ISS-RECHARGE-63).
   See [step 1](steps/01-first-plan-at-install.md).
6. **Money.** The customer pays Wiom through the legacy payment service; a plan refund goes back through it after the
   Wiom CX team approves. The CSP earns an ISP renewal payout per confirmation at Compensation OS's base rate (no code
   default), while the CSP app shows TAS's fixed amount; each confirmation counts towards the Bonus, and the install's
   first confirmation also credits the Installation ISP Renewal Payout (earnings). Every credit is paid in full and
   clears any correction debt by as much (ISS-RECHARGE-48). The CSP pays its ISP from its own portal wallet. See
   [step 8](steps/08-isp-renewal-outcome.md).
7. **Nothing read switches internet.** The customer backend writes plan ends; Customer Access Entitlement OS's block
   and enable signals reach no service; a paused connection has no known effect on service. See
   [step 5](steps/05-expiry-grace-period-lapse.md).
8. **Information gaps.** Nothing tells the customer about the CSP's ISP renewal, how many days are left, or that an
   offer's extra internet days were refused; the app can say "success" or "failed" against the truth. Nothing tells the
   CSP that a customer recharged; the CSP app shows a fixed amount, a countdown that moves nothing, cards for ended
   connections, and a promise that Wiom will finish failed portal runs. [01-actions.md](01-actions.md) holds the detail.
9. **Four status computations.** The customer backend's wallet-policy, active-plan, customer-state and app status
   each answer "paid?" differently; the stored Customer status lags. See [step 5](steps/05-expiry-grace-period-lapse.md).
10. **Two flows and two task systems.** A per-CSP setting picks manual claims or portal automation; its default is
    manual and no code writes it. Automation success confirms nothing until the CSP collects. TAS's ISP renewal task
    runs beside a legacy task row nothing reads. See [step 7](steps/07-csp-isp-renewal.md).

## 8. Hand-offs with other workflows

netbox-recovery, service-task-to-resolution, booking-fee-to-address and address-to-install (the last two replace
booking-to-install) have folders; earnings and the others have none yet.

| Direction | Other workflow | What crosses | Record and owner | Step |
|---|---|---|---|---|
| In | address-to-install (`install-task-lifecycle`, `install-execution-wizard`) | The create plan call at the speed test; the task completion handshake (happy code) that activates the connection; the install verification request; the install card that shows the proof state; the first recharge chosen and paid during the install on the pay-at-install booking groups (J4N, J4R, J5N, J5R), whose refund address-to-install owns (owner ruling, 2026-10-10); plan refunds after that are this workflow's | Plan rows (customer backend); Connection (Connection Lifecycle OS); Install verification (recharge automation) | 1 |
| In | booking-fee-to-address (`customer-acquisition-booking`) | The booking group and plan that pick the first plan; a booking offer's reward, redeemed after install; the booking's payment transaction, which grouped bookings' first plan carries, so a plan refund here can refund money a booking cancel there already refunded (ISS-RECHARGE-69, ISS-BOOKING-22) | Booking (booking service); Reward (customer offer service); Recharge refund request (customer backend) | 1, 2 |
| Out | earnings (no folder; `installation-payout-credit`, `bonus-qualification-window`, `earnings-cycle-payout`, `csp-wallet-withdrawal`) | The Installation ISP Renewal Payout's verification and release; each ISP renewal payout credit; Advance-month ISP renewals; their count towards the Bonus | Payout entries and Advance-month ISP renewal (Compensation OS); wallet (Payment Settlement OS) | 1, 8 |
| Out | netbox-recovery (`netbox-recovery`) | The day-15 lapse check starts a pickup; a recharge rescues it; every plan closes the deposit order; a recharge closes the legacy pickup records | Connection; Netbox custody; Customer security deposit order; legacy pickup record | 2, 4, 5 |
| In | netbox-recovery (`netbox-recovery`) | A rescue that lands PAUSED moves Customer access to CAEO_STATE_BLOCKED_BY_SUPPLY and opens a reactive supply obligation, which is ISP renewal work for the CSP | Customer access; Supply obligation (Customer Access Entitlement OS) | 4, 6 |
| Shared | service-task-to-resolution (`restore-flow`) | After install, internet problems go there and plan and recharge questions come here; a connection paused for a missed ISP renewal looks like a supply fault to a customer who calls | Connection; Customer access | 8 |
| In | service-task-to-resolution (`restore-flow`) | The chat's plan-expired gate sends a customer who raises a problem to recharge and records nothing | Chat session | 2, 5 |
| Out | service-task-to-resolution (`restore-flow`) | A recharge-expired problem becomes a service task subtype there, set from the reported problem type; Support Resolution OS checks no plan. Support Resolution OS can close the task directly and keep it out of CSP scoring, but no live app sends that close. On such a restore task the CSP gateway sends a notice the CSP app shows in the briefing, "Customer's recharge has expired — visit anyway", keyed by the task's problem type, not the plan's state (the Technician App has no such notice). Nothing comes back here | Service task (Support Resolution OS); restore task (TAS) | 5 |
| In | `csp-exit-journey`, `platform-initiated-exit`, `enforcement-standing-ladder` | Nothing: exit and enforcement are meant to stop new ISP renewal tasks, but their subscriptions are never registered, so exiting and suspended CSPs still get tasks; open ones stay | ISP renewal task (TAS) | 6 |
| Shared | `threshold-attention-ladder`, `bell-inbox`, `attention-ack` | The badge ladder never moves for this family; bell items never arrive; card acknowledgements | ISP renewal task badge (TAS) | 6 |
| Shared | `pathshala-agreement-onboarding`; PayG plan migration (no slug) | PayG consent; migration coupons and the free-trial carousel; migrated customers' messages | Plan rows and coupons (customer backend) | 2 |
| Shared | Wiom Net (no slug) | The day-18 coupon event on long plans | Coupon (customer backend) | 2 |
| In | CSP customer migration (no slug) | ISP renewal tasks inserted by Wiom Hub | ISP renewal task (TAS) | 6 |

## 9. Unknowns, and where reality may differ

Systems run side by side: the legacy payment service (not in the repos read) takes customer payments and refunds while
a newer payments service with a recharge intent has no caller; TAS's ISP renewal task runs beside the customer
backend's legacy task row; the customer backend's ISP coverage flag guesses ISP renewal needs that nothing on the CSP
platform reads.

| Unknown | What it would change | Who or what settles it |
|---|---|---|
| Who fires the customer backend's timeline events, and how late | Every reminder and the day-15 lapse check | Infrastructure owners; executor logs |
| What stops or restores a customer's internet | Whether lapses and pauses matter to the customer. Daily data use per connection is already visible in Wiom Hub's network diagnostics, so whether service continued can be checked per case | Network and session service owners; the data-usage aggregator |
| Whether the legacy payment service, which is not in the repos read, sends a captured payment to the customer backend's queue, its message topic or both | Double plans (ISS-RECHARGE-34) | Legacy payment service owners |
| What the legacy payment service does with a refund message, and with a payment the app called failed | Whether refunds and "refunded within 4-7 days" happen | Legacy payment service owners |
| Which CSPs are on the automation flow, and who sets it outside the code | Who can use portal automation | CSP gateway data |
| Whether the legacy first-recharge release and TAS's older release route still pay | Legacy money paths | Legacy incentive service and legacy ISP integration service owners |
| Who holds the Wiom Hub permissions for coupons, the plan setting, offers and migration | Who owns those levers | Wiom Hub permissions |
| The message texts for reminders, success and offers | What the customer is told | Message templates |
