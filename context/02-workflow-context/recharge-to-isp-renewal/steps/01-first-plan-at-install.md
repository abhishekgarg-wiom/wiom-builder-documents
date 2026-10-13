# Step 1 · First plan and first ISP renewal at install

Workflow step 1 of 8 · Status: DRAFT · As of: 2026-10-08

## 1. Boundary

- **Entry:** an install task reaches its speed-test step (the customer's first plan) and then the customer's install
  Handshake (Connection: PENDING_INSTALL → ACTIVE, owned by booking-to-install).
- **What feeds it:** the booking (its booking group and plan), the CSP's dominance choice, and the verification list.
- **Exit, normal:** the customer has a first plan in the customer backend with extra internet days; the Renewal
  Validator has opened the first ISP renewal window and confirmed it, which credits the install payout. On the CSP
  platform the access record starts CAEO_STATE_BLOCKED with no customer entitlement end (see the next exit). The connection now runs on two
  clocks: the customer's plan end ([step 5](05-expiry-grace-lapse.md)) and the ISP renewal window end
  ([step 6](06-isp-renewal-task.md)).
- **Exit, waiting on proof:** for a CSP on the verification list, Install verification: PENDING until a Wiom Hub
  reviewer accepts the photos. Until then there is no ISP renewal window and no install payout.
- **Exit, Customer access starts blocked with no entitlement:** the first plan is activated at the speed-test step,
  so its confirmation arrives before the Handshake creates the access record. Customer Recharge Validator takes the
  connection in any state, and Customer Access Entitlement OS drops a confirmation with no record. The record is then
  created CAEO_STATE_BLOCKED with no customer entitlement end and stays so until the customer's first paid recharge,
  so no supply obligation can open for the first window (ISS-RECHARGE-12).
- **Who owns the truth here:** the booking service picks the first plan; the customer backend owns the plan rows; the
  Renewal Validator owns the ISP renewal window; recharge automation owns the install proof; Compensation OS owns
  the payout.

## 2. Flow

**The first plan**

```mermaid
sequenceDiagram
  participant T as Technician
  participant TA as Technician's app
  participant TAS as TAS
  participant BS as booking service
  participant CB as customer backend
  participant MO as message orchestrator
  participant BR as bridge service
  participant CRV as Customer Recharge Validator
  participant CAEO as Customer Access Entitlement OS
  participant CLO as Connection Lifecycle OS
  T->>TA: Technician's app: play the PayG brief
  Note over TA: "N days of net starting now"
  TAS->>BS: speed test done, create the account
  BS->>CB: activate the first plan, nothing to pay, first recharge, against the booking's payment for grouped bookings
  CB->>CB: plan rows from now, timeline events, Legacy ISP renewal task: (new) → RESOLVED
  CB->>BR: recharge paid, amount 0
  opt first plan of 30 days or less
    CB->>CB: legacy first-recharge release to the legacy incentive service
  end
  CB->>C: payment-success text for ₹0, per plan slice
  BS->>MO: Netbox configured message, free-plan days or first-recharge days by group
  BR->>CRV: payment confirmed
  CRV->>CAEO: recharge confirmed, connection in any state
  Note over CAEO: no access record yet, dropped
  Note over CLO: the customer's Handshake, Connection: PENDING_INSTALL → ACTIVE
  CLO->>CAEO: connection activated, first
  CAEO->>CAEO: Customer access: (new) → CAEO_STATE_BLOCKED, no customer entitlement
```

**The first ISP renewal window**

```mermaid
sequenceDiagram
  participant CSPA as CSP app
  participant TAS as TAS
  participant RA as recharge automation
  participant HUB as Wiom Hub
  participant RV as Renewal Validator
  participant CLO as Connection Lifecycle OS
  participant COMP as Compensation OS
  alt install verification on in TAS
    TAS->>RA: install verification requested, at the Handshake
    RA->>RV: dominance choice of the CSP
    alt CSP on the verification list
      RA->>RA: Install verification: (new) → PENDING
      CSPA->>RA: CSP app: send ISP renewal proof
      RA->>RA: Proof review: (new) → PENDING, automatic photo reading
      HUB->>RA: Wiom Hub: confirm proof
      RA->>RA: Proof review: PENDING → ACCEPTED, Install verification: PENDING → VERIFIED
      RA->>RV: install seed, window from activation to plus 89 or 29 days
    else CSP not on the list
      RA->>RA: Install verification: (new) → SKIPPED
      RA->>RV: install seed, no window
    end
  else install verification off
    TAS->>RV: install seed, direct
  end
  RV->>RV: first window, install plan code from the dominance choice
  RV->>CLO: ISP renewal confirmed, install reference
  Note over CLO: stores the window end on the ACTIVE connection
  RV->>COMP: ISP renewal confirmed, install reference
  COMP->>COMP: install payout credit, Prepaid month credit: (new) → PENDING for long windows
```

Actions:

1. **The Technician** plays the PayG brief and the ISP renewal brief on the Technician's app
   ([01-actions.md](../01-actions.md#technician)) and tells the customer about the extra internet days.
2. **TAS** asks the booking service to create the account when the speed-test step is submitted.
3. **The booking service** asks the customer backend for the first plan, picked by booking group (section 3), with
   nothing to pay and the first-recharge flag set; for grouped bookings it names the booking's payment as the
   transaction. It then sends the Netbox configured message with the plan's days, as free-plan days or as first-recharge
   days by booking group ([01-actions.md](../01-actions.md#customer)).
4. **The customer backend** makes the plan rows from now, schedules the timeline events, writes
   Legacy ISP renewal task: (new) → RESOLVED, and publishes *recharge paid* with amount 0. For a short first plan it
   also sends the legacy first-recharge release.
5. **Connection Lifecycle OS** makes Connection: PENDING_INSTALL → ACTIVE at the customer's Handshake, and Customer
   Access Entitlement OS makes Customer access: (new) → CAEO_STATE_BLOCKED.
6. **Customer Access Entitlement OS** drops the first plan's recharge confirmed, which arrives before the record
   exists, so the record stays CAEO_STATE_BLOCKED with no customer entitlement end until the customer's first paid
   recharge enables it ([step 4](04-recharge-validated.md)).
7. **TAS** asks recharge automation for install verification at the Handshake. Recharge automation reads the CSP's
   dominance choice and the verification list, and makes Install verification: (new) → PENDING or SKIPPED.
8. **The CSP** sends photo proof of the ISP renewal ([01-actions.md](../01-actions.md#csp-owner)); **a Wiom Hub
   user** confirms or faults it ([01-actions.md](../01-actions.md#proof-reviewer)).
9. **Recharge automation** asks the Renewal Validator to seed the first window once the proof is accepted, or at once
   when skipped.
10. **The Renewal Validator** opens the first window and sends *ISP renewal confirmed* with the install reference.
    **Connection Lifecycle OS** stores the window end; **Compensation OS** credits the install payout.

Business branches:

- **Proof faulted** → Proof review: PENDING → REJECTED; the CSP sees the reason and resends, which opens a new review.
- **Proof passed to an admin** → it waits with no Wiom Hub page to act on it.
- **Install verification off in TAS** → TAS seeds the Renewal Validator straight away; no proof is asked.
- **Dominance CSP** → the first window is the pilot plan's 90 or 120 days, each 30-day month after the first becomes
  a prepaid month credit, and the install payout is the pilot rate.

## 3. Rules, timers and money

- **First plan by booking group** (booking service):

  | Booking group | First plan |
  |---|---|
  | A free-plan booking group with no plan on the booking | the free 14-day plan |
  | The 2-day booking group with no plan on the booking | the 2-day plan (priced at the booking fee on the booking side only) |
  | Any other group | the plan on the booking |
  | No group | the first activation plan for the location, from the polygon service |

  The plan's length comes from the customer backend's plan catalogue, not the booking. For the free-plan groups and
  no group these are **extra internet days**; for every other group the first plan is the booking's plan, bought with
  the booking payment, and the messages call its days first-recharge days. The customer backend also sends its
  payment-success text for ₹0 on every first plan, so customers can read it as a paid recharge. The three tellers are in
  [01-actions.md](../01-actions.md#customer).
- **The plan's days start when the customer backend activates the plan**, at the speed-test step. No code reads a first
  ping.
- **First window length** (Renewal Validator): the plan catalogue's standard 30 days; 90 or 120 days for a CSP whose
  dominance choice carries a pilot plan; or, after an accepted proof, activation plus 89 days (dominance track) or 29
  days (flagged standard), code default. A list of pilot CSPs in the Renewal Validator's prod config is read by no code.
- **What the CSP must buy** (CSP app copy): a 1-month ISP renewal, or 3 months on the dominance track.
- **Install payout:** Compensation OS's base payout credit on the install's *ISP renewal confirmed*, at the pilot plan's
  rate when it overrides the standard one (₹750 for 90 days, ₹1,000 for 120 days), else the base rate (prod UNKNOWN).
  The credit is the full amount even for a CSP with a correction debt, which it clears by as much (ISS-RECHARGE-48). A
  CSP in a settled posture gets an error, not a credit. The amount the CSP's install card shows is set when the
  verification is created (the pilot rate or ₹300). For coverage beyond one 30-day month,
  Compensation OS adds one Prepaid month credit per later month, paid with the Bonus.
- **Legacy first-recharge release:** the customer backend's message to a legacy incentive service for a first plan of
  30 days or less, when its ISP coverage flag is set; its consumer is not in the repos read.
- **No timer** ends a proof review; the CSP app's "48 hours" has nothing behind it.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| First plan per booking group | booking service code | Engineering | Extra internet days per segment |
| Install verification switch | on, code default; prod UNKNOWN | Engineering, by config | Proof before the first window, or none |
| Verification list | Wiom Hub: enable a CSP for verification | Wiom Hub user | Which CSPs must send proof |
| Dominance choice and plan code | Wiom Hub: enrol a CSP in dominance | Wiom Hub user | First window 90 or 120 days; install payout rate |
| First window after proof | 89 or 29 days, code default | Engineering | First window end |
| Automatic approval | off, code default; prod UNKNOWN | Engineering, by config | Proofs accepted without a reviewer |
| Base payout rate | prod UNKNOWN | Engineering, by config | Standard install payout |

## 5. Upstream, downstream and interfaces

- **Fed by:** booking-to-install (the booking, the install task, the Handshake).
- **Why it exists** (`inferred`): to give the customer free days while the CSP proves it bought the ISP plan, and to
  start both clocks.
- **Feeds:** [step 4](04-recharge-validated.md) (the first recharge confirmed), [step 5](05-expiry-grace-lapse.md)
  (the plan end), [step 6](06-isp-renewal-task.md) (the first window's end); earnings (install payout, prepaid
  months).
- **Other workflows:** booking-to-install owns the install task and shows the proof state on its card; earnings pays
  the install payout into the wallet.
- **Precedents:** the install proof is the only place this workflow asks for evidence of an ISP renewal; the later
  ISP renewals in [step 7](07-csp-isp-renewal.md) ask for none.

## 6. Design hazards

- ISS-RECHARGE-12 · Customer access starts blocked with no entitlement, because the first plan's confirmation arrives
  before the record exists · must not rely on the first plan opening Customer access, or on CAEO_STATE_BLOCKED meaning
  the customer has no entitlement.
- ISS-RECHARGE-33 · the customer backend's first-plan and reward-plan routes check no caller · must not grant days
  through them from a new interface.
- ISS-RECHARGE-34 · a redelivered first-plan request makes a second plan and a second legacy release · must not replay
  activation.
- ISS-RECHARGE-48 · the install payout credits in full and forgives the CSP's correction debt · must not rely on
  corrections to recover a wrong install payout.
- ISS-RECHARGE-09 · the Renewal Validator's install seed route passes any token, so anyone inside the network can open a
  window and trigger an install payout · must not treat an install payout as proof of an install.

## 7. Unknowns

- Whether anything still calls the booking service's plan route directly; TAS's create-account message reaches the
  deprecated queue handler, which still queues the plan (booking owners).
- The live install verification switch, the base payout rate and whether automatic approval is on (Parameter Store).
- Whether the legacy first-recharge release still pays anyone (legacy incentive service).
- Which team reviews proofs, and how long proofs wait (Wiom Hub permissions; review data).
