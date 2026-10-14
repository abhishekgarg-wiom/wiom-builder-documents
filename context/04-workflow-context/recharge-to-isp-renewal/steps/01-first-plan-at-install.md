# Step 1 · First plan and the ISP renewal proof at install

Workflow step 1 of 8 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

- **Entry:** address-to-install hands this workflow two things during the install: at the speed-test step, the request
  for the customer's first plan; at the task completion handshake (happy code; Connection: PENDING_INSTALL → ACTIVE),
  the install verification request for the CSP's first ISP renewal.
- **What feeds it:** the booking (its booking group and plan, from the booking folders), the CSP's dominance choice
  and the verification list.
- **Exit, normal:** the customer has a first plan in the customer backend; the Renewal Validator has opened the first
  ISP renewal window and confirmed it. That confirmation also makes Compensation OS credit the Installation ISP Renewal
  Payout, whose verification and release are earnings' work (no folder). The connection now runs on two clocks: the
  customer's plan end ([step 5](05-expiry-grace-period-lapse.md)) and the ISP renewal window end
  ([step 6](06-isp-renewal-task.md)).
- **Exit, waiting on proof:** for a CSP on the verification list, Install verification: PENDING until the Wiom Ops
  team accepts the photos. Until then there is no ISP renewal window, so no ISP renewal clock runs.
- **Exit, Customer access starts blocked with no entitlement:** the first plan is activated at the speed-test step, so
  its confirmation reaches Customer Access Entitlement OS before the task completion handshake creates the access
  record, and is dropped. The record is then created CAEO_STATE_BLOCKED with no customer entitlement end and stays so
  until the customer's first paid recharge, so no supply obligation can open for the first window (ISS-RECHARGE-12).
- **Who owns the truth here:** the booking service picks the first plan; the customer backend owns the plan rows; the
  Renewal Validator owns the ISP renewal window; recharge automation owns the proof and its review; Compensation OS
  owns the payout.

## 2. Flow

**The first plan**

```mermaid
sequenceDiagram
  participant T as Technician
  participant TA as Technician App
  participant TAS as TAS
  participant BS as booking service
  participant CB as customer backend
  participant MO as message orchestrator
  participant BR as bridge service
  participant CRV as Customer Recharge Validator
  participant CAEO as Customer Access Entitlement OS
  participant CLO as Connection Lifecycle OS
  T->>TA: Technician App: play the PayG brief
  Note over TA: "N days of net starting now"
  TAS->>BS: speed test done, create the account
  BS->>CB: activate the first plan, nothing to pay, first recharge, the booking's payment named for grouped bookings
  CB->>CB: plan rows from now, timeline events, Legacy ISP renewal task: (new) → RESOLVED
  CB->>BR: recharge paid, amount 0
  opt first plan of 30 days or less, ISP coverage flag set
    CB->>CB: legacy first-recharge release to the legacy incentive service
  end
  Note over CB: payment-success text for ₹0, per plan slice
  BS->>MO: Netbox configured message: the Acquisition Offer's extra internet days (I, I1, I3), extra internet days (no group) or first-recharge days
  BR->>CRV: payment confirmed
  CRV->>CAEO: recharge confirmed, the customer's newest connection
  Note over CAEO: no access record yet, dropped
  Note over CLO: task completion handshake (happy code), Connection: PENDING_INSTALL → ACTIVE
  CLO->>CAEO: connection activated, first
  CAEO->>CAEO: Customer access: (new) → CAEO_STATE_BLOCKED, no customer entitlement
```

**The ISP renewal proof and the first window**

```mermaid
sequenceDiagram
  participant CSPA as CSP app
  participant TAS as TAS
  participant RA as recharge automation
  participant OPS as Wiom Ops team
  participant RV as Renewal Validator
  participant CLO as Connection Lifecycle OS
  participant COMP as Compensation OS
  alt install verification on in TAS
    TAS->>RA: install verification requested, at the task completion handshake
    RA->>RV: dominance choice of the CSP
    alt CSP on the verification list
      RA->>RA: Install verification: (new) → PENDING
      RA->>TAS: verification status, pending
      Note over CSPA: install card: "₹X ready to claim · Add photo of 3-month (or 1-month) ISP renewal"
      CSPA->>RA: CSP app: send ISP renewal proof
      RA->>RA: Proof review: (new) → PENDING, automatic photo reading
      Note over CSPA: "Proof is being verified · Result within 48 hours"
      alt accepted
        OPS->>RA: Wiom Hub: confirm proof
        RA->>RA: Proof review: PENDING → ACCEPTED, Install verification: PENDING → VERIFIED
        RA->>RV: install seed, window from activation to plus 89 or 29 days
      else faulted
        OPS->>RA: Wiom Hub: fault proof, with a reason
        RA->>RA: Proof review: PENDING → REJECTED
        RA->>TAS: verification status, faulted
        Note over CSPA: reason and "Resend Photo", at the next feed refresh
      end
    else CSP off the list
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
  Note over COMP: Installation ISP Renewal Payout credit and, for long windows, Advance-month ISP renewal: (new) → PENDING (earnings)
```

Actions:

1. **The Technician** plays the PayG brief and the ISP renewal brief on the Technician App
   ([01-actions.md](../01-actions.md#technician)) and tells the customer about the first plan's days.
2. **TAS** asks the booking service to create the account when the speed-test step is submitted.
3. **The booking service** asks the customer backend for the first plan, picked by booking group (section 3), with
   nothing to pay and the first-recharge flag set; for grouped bookings it names the booking's payment as the
   transaction. It then sends the Netbox configured message with the plan's days
   ([01-actions.md](../01-actions.md#customer)).
4. **The customer backend** makes the plan rows from now, schedules the timeline events, writes
   Legacy ISP renewal task: (new) → RESOLVED, sends the ₹0 payment-success text and publishes *recharge paid* with
   amount 0. For a short first plan it also sends the legacy first-recharge release.
5. **Connection Lifecycle OS** makes Connection: PENDING_INSTALL → ACTIVE at the task completion handshake, and Customer
   Access Entitlement OS makes Customer access: (new) → CAEO_STATE_BLOCKED; the earlier recharge confirmed was
   already dropped.
6. **TAS** asks recharge automation for install verification at the task completion handshake. Recharge automation reads
   the CSP's dominance choice and the verification list and makes Install verification: (new) → PENDING or SKIPPED.
7. **The CSP** sends photo proof of the ISP renewal ([01-actions.md](../01-actions.md#csp-owner)); **the Wiom Ops
   team** confirms or faults it ([01-actions.md](../01-actions.md#wiom-ops-team)).
8. **Recharge automation** asks the Renewal Validator to seed the first window once the proof is accepted, or at once
   when skipped.
9. **The Renewal Validator** opens the first window and sends *ISP renewal confirmed* with the install reference.
   **Connection Lifecycle OS** stores the window end; **Compensation OS** credits the Installation ISP Renewal Payout
   (earnings).

Business branches:

- **Proof faulted** → Proof review: PENDING → REJECTED; the CSP sees the reason on the install card and resends, which
  opens a new review. The verification stays PENDING with no limit.
- **Proof never sent, or never reviewed** → Install verification: PENDING with no end; no window, no ISP renewal task,
  no Installation ISP Renewal Payout.
- **Install verification off in TAS** → TAS seeds the Renewal Validator straight away; no proof is asked.
- **CSP off the verification list** → Install verification: (new) → SKIPPED; the first window opens at once from
  the seed's processing time.
- **Dominance CSP** → the first window is the pilot plan's 90 or 120 days (or activation plus 89 days after a proof),
  each 30-day month after the first becomes a Advance-month ISP renewal, and the Installation ISP Renewal Payout is the pilot
  rate.
- **Pay-at-install booking groups (J4N, J4R, J5N, J5R)** → the customer chooses the first recharge in the app and pays
  it during the install (address-to-install); that plan becomes the booking's plan, which the create plan call then
  activates.

## 3. Rules, timers and money

- **First plan by booking group** (booking service):

  | Booking group | First plan |
  |---|---|
  | I, I1 or I3 with no plan on the booking | the free 14-day plan (the Acquisition Offer) |
  | E with no plan on the booking | the 2-day plan (priced at the booking fee on the booking side only) |
  | Any other group | the plan on the booking |
  | No group | the first activation plan for the location, from the polygon service |

  The plan's length comes from the customer backend's plan catalogue, not the booking. For I, I1 and I3 these days are
  the **Acquisition Offer**, an entitlement extension given as extra internet days. With no group, the booking service
  announces the plan's days as extra internet days only after install, in the Netbox configured message; no booking
  screen in the app read makes a booking with no group, so the code read commits these days at no booking. For every other group the plan is the booking's plan, recorded against the booking's
  payment transaction with nothing paid, and the messages call its days first-recharge days. Which payment covered it is
  the booking folders' fact: in J2 and J3 the booking payment is the first plan's price, booking fee 0 (owner ruling
  OQ-R4); in the other zero-deposit groups the whole booking payment is the booking fee and the first plan is separate. The customer backend sends its payment-success text for ₹0 on every first
  plan.
- **Plan validity is meant to start on first ping** (Operational Terminology §6); this is not built. In code the plan's
  days start when the customer backend activates the plan, at the speed-test step, before the task completion
  handshake; no code reads a first ping.
- **First window length** (Renewal Validator): the plan catalogue's standard 30 days; 90 or 120 days for a CSP whose
  dominance choice carries a pilot plan; or, after an accepted proof, activation plus 89 days (dominance track) or 29
  days (flagged standard), code default. No code reads the Renewal Validator's pilot-enrolment setting.
- **What the CSP must buy** (CSP app copy): a 1-month ISP renewal, or 3 months on the dominance track.
- **Proof rules:** up to four photos from the CSP app (the server takes five); the Wiom Ops team confirms or faults
  with a reason (unreadable photo, missing field, wrong page, wrong connection, too short, already claimed, other).
  Automatic approval of a top-confidence reading is off by code default. **No timer** ends a review;
  the CSP app's "48 hours" and Wiom Hub's "releases unverified" have nothing behind them (the deadline field is always
  empty).
- **Money:** the first plan costs the customer nothing at this step. The Installation ISP Renewal Payout is Compensation
  OS's credit on the install's *ISP renewal confirmed* (earnings: its rate, release and verification are outside this
  folder). The amount the install card shows was set when the verification was made (the pilot rate or ₹300, or ₹750
  when none). **Legacy first-recharge release:** the customer backend's message to the legacy incentive service for a
  first plan of 30 days or less, when the customer backend has set its ISP coverage flag; nothing in the repos read
  receives it.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| First plan per booking group | booking service code | Engineering | The Acquisition Offer's extra internet days (I, I1, I3) and the first plan of every other group |
| Install verification switch | on, code default | Engineering, by config | Proof before the first window, or none |
| Verification list | Wiom Hub: enable a CSP for verification | Wiom Ops team | Which CSPs must send proof |
| Verify all opted-out CSPs | off, code default | Engineering, by config | Proof from CSPs off the list too |
| Dominance choice and plan code | Wiom Hub: enrol a CSP in dominance | Wiom Ops team | First window 90 or 120 days; Installation ISP Renewal Payout rate |
| First window after proof | 89 or 29 days, code default | Engineering | First window end |
| Automatic approval | off, code default | Engineering, by config | Proofs accepted without the Wiom Ops team |

## 5. Upstream, downstream and interfaces

- **Fed by:** address-to-install (the install task, the speed test, the task completion handshake and the verification
  request); the booking folders (the booking group and plan).
- **Why it exists** (`inferred`): to give the customer a first plan while the CSP proves it bought the ISP plan, and
  to start both clocks.
- **Feeds:** [step 4](04-recharge-validated.md) (the first recharge confirmed), [step 5](05-expiry-grace-period-lapse.md) (the
  plan end), [step 6](06-isp-renewal-task.md) (the first window's end); earnings (Installation ISP Renewal Payout,
  Advance-month ISP renewals).
- **Other workflows:** address-to-install owns the install task and its card; earnings verifies and releases the
  Installation ISP Renewal Payout.
- **Precedents:** the Installation ISP renewal proof is the only place this workflow asks for evidence of an ISP
  renewal; the later ISP renewals in [step 7](07-csp-isp-renewal.md) ask for none. Its photo reading already checks
  expiry, length and the connection's identifier.

## 6. Design hazards

- ISS-RECHARGE-12 · Customer access starts blocked with no entitlement, because the first plan's confirmation arrives
  before the record exists · must not rely on the first plan opening Customer access, or on CAEO_STATE_BLOCKED meaning
  the customer has no entitlement.
- ISS-RECHARGE-63 · anyone who reaches recharge automation can accept a proof or switch a CSP off the verification
  list, and the recorded reviewer comes from an unsigned token · must not treat a VERIFIED install or a recorded
  reviewer as a checked proof.
- ISS-RECHARGE-33 · the customer backend's first-plan and reward-plan routes check no caller · must not grant days
  through them from a new interface.
- ISS-RECHARGE-34 · a redelivered first-plan request makes a second plan and a second legacy release · must not replay
  activation.
- ISS-RECHARGE-48 · every payout credit, the Installation ISP Renewal Payout included, pays in full and forgives the
  CSP's correction debt · must not rely on corrections to recover a wrong payout.
- ISS-RECHARGE-09 · the Renewal Validator's install seed route passes any token, so anyone inside the network can open a
  window and trigger an Installation ISP Renewal Payout · must not treat an Installation ISP Renewal Payout as proof of
  an install.

## 7. Unknowns

- Whether anything still calls the booking service's plan route directly; TAS's create-account message reaches the
  deprecated queue handler, which still queues the plan (booking owners).
- Whether the legacy first-recharge release still pays anyone (legacy incentive service).
- How long proofs wait for the Wiom Ops team (review data).
