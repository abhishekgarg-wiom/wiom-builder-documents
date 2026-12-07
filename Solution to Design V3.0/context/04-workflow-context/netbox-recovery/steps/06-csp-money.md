# Step 6 · CSP payout and charges

Workflow step 6 of 8 · Status: DRAFT · As of: 2026-10-14

## 1. Boundary

- **Entry:** a custody outcome that carries money for the CSP.
  - Netbox custody: CUSTOMER_RECOVERY_PENDING → IDLE or → RETURNED, with a recovery method: a recovery payout
    decision.
  - Netbox custody: CUSTOMER_RECOVERY_PENDING → LOST with loss reason not recovered from customer: **Path B**, a
    flat charge.
  - Netbox custody to LOST for any other loss reason: **Path A**, an age-band price.
  - Netbox custody: LOST, WRITTEN_OFF → IDLE (found by its CSP) or LOST, WRITTEN_OFF → DEPLOYED (rescued or
    reinstalled): a reversal.
  - CSP exit: S3 → S4 or CSP exit: S4 → S5.
- **Exit:** Payment Settlement OS credits the payout, or Compensation OS decides ₹0. Each charge makes CSP due:
  (new) → PENDING or (new) → NOT_COLLECTABLE, which Payment Settlement OS then collects (SETTLED), reverses
  (REVERSED) or parks (MANUAL_REVIEW_REQUIRED).
- **What feeds it:** [step 3](03-field-recovery.md) (scan, report unable), [step 4](04-photo-review.md) (photo
  approval, which carries no money of its own), [step 5](05-pickup-called-off.md) (rescue and reinstall reversals),
  [step 8](08-after-recovery.md) (warehouse return, write-off, exit), and Wiom Ops's mark lost and Blocked pickup
  correction.
- **Who owns the truth here:** Asset Custody OS owns the recovery fact, its method and the loss reason.
  Compensation OS owns the payout and the loss price. Payment Settlement OS owns the wallet, the Security Deposit,
  dues, go-live dates and exit money.

## 2. Flow

**Payout and loss charges**

```mermaid
sequenceDiagram
  participant CSP as CSP
  participant OPS as Wiom Ops user
  participant ACO as Asset Custody OS
  participant COMP as Compensation OS
  participant PSO as Payment Settlement OS
  participant NS as CSP notification service
  alt Recovery confirmed
    ACO->>COMP: recovery confirmed, with CSP and method
    alt CSP pickup, self-drop or warehouse return
      alt Start time sent and confirmed after the cut-off
        COMP->>COMP: ₹0, late
      else Within the cut-off, or no start time sent
        COMP->>PSO: recovery payout
        PSO->>PSO: sweeps carry-fee overflow dues, credits the rest, then takes loss excess; Path A and Path B dues stay PENDING
        COMP->>NS: payout issued
        opt CSP pickup method
          NS->>CSP: payout push
        end
      end
    else Internal team or unknown method
      COMP->>COMP: ₹0, no ledger row
    end
  else Netbox lost
    opt Wiom Ops marks it lost
      OPS->>ACO: Wiom Hub: mark lost, after a Path A quote
    end
    ACO->>COMP: Netbox lost, with loss reason
    alt Not recovered from customer
      COMP->>PSO: Path B charge of ₹200
    else Any other reason, Netbox type known
      COMP->>PSO: Path A age-band price
    else Any other reason, Netbox type unknown
      COMP->>COMP: no charge
    end
    PSO->>PSO: CSP due: (new) → PENDING, dated to the first collection date after the cool-off
    Note over PSO: no go-live date leaves it undated, created before go-live makes it NOT_COLLECTABLE
    alt Path A due on a collection date
      PSO->>PSO: CSP due: PENDING → SETTLED from the wallet, the rest as loss excess
    else Path B due, deposit holds the whole ₹200
      PSO->>PSO: CSP due: PENDING → SETTLED from the Security Deposit
    else Path B due, deposit short
      PSO->>PSO: takes nothing, moves the date to the next collection date
    end
    opt Deposit below its minimum after the charge
      PSO->>NS: top-up needed
      NS->>CSP: top-up request
    end
    PSO->>NS: deductions this run
    NS->>CSP: one push per path, with amounts
  end
```

**Reversal and exit**

```mermaid
sequenceDiagram
  participant CSP as CSP
  participant CSPA as CSP app
  participant ACO as Asset Custody OS
  participant PSO as Payment Settlement OS
  participant NS as CSP notification service
  participant EXIT as Exit OS
  alt Found again by its CSP
    CSP->>CSPA: CSP app: custody scan of a LOST Netbox
    CSPA->>ACO: custody confirmed
    ACO->>ACO: Netbox custody: LOST, WRITTEN_OFF → IDLE
    ACO->>PSO: custody reconfirmed
    PSO->>PSO: picks the newest PENDING or SETTLED due for the Netbox, any CSP or kind
    ACO->>NS: custody reconfirmed
    NS->>CSP: push by what was collected: recovered with no amount, or refund scheduled to the wallet or Security Deposit; none for a written-off Netbox
  else Rescued or reinstalled
    ACO->>PSO: loss reversal request
    PSO->>PSO: picks the newest loss due for this CSP and Netbox
  end
  alt Due MANUAL_REVIEW_REQUIRED
    PSO->>PSO: leaves it as it is
  else Nothing collected yet
    PSO->>PSO: CSP due: PENDING → REVERSED
  else Collected from the wallet or the deposit
    PSO->>PSO: refunds it to where it came from, CSP due: SETTLED → REVERSED
  else Collected from an unknown source
    PSO->>PSO: CSP due: SETTLED → MANUAL_REVIEW_REQUIRED, no refund
  end
  EXIT->>PSO: CSP exit: S3 → S4
  PSO->>PSO: wallet settling, pays out the balance, collection runs skip this CSP
  EXIT->>PSO: CSP exit: S4 → S5
  PSO->>PSO: releases the deposit balance without netting open dues, closes the wallet
  PSO->>EXIT: exit completed, with a status and residual Exit OS drops
  opt Path B due on a later collection date
    PSO->>NS: top-up needed, then breach after the Top Up Deadline
    NS->>CSP: top-up request and breach push, though the CSP has left
  end
```

Actions:

1. **Asset Custody OS** confirms the Netbox recovery and names a method.
2. **Compensation OS** pays for a CSP pickup, a self-drop or a warehouse return, at its set rate; it decides ₹0 for
   internal-team and unknown methods, and for a late confirmation on a route that carries the start time.
3. **Payment Settlement OS** first uses the credit to settle carry-fee overflow dues (carry-fee-accrual), credits the
   rest to the wallet, then takes any loss excess from it. A Path A or Path B due is never settled by a credit: it
   waits for a collection run, so a payout can land while a ₹200 Path B due stays PENDING.
4. **Compensation OS** prices a loss: ₹200 for Path B, an age-band price for Path A. **Payment Settlement OS** makes
   CSP due: (new) → PENDING and dates it to the first collection date after its cool-off.
5. On that date, **Payment Settlement OS** takes a Path A price from the wallet and books any rest as loss excess,
   which it takes from later credits. It then takes a whole Path B ₹200 from the Security Deposit, or takes nothing
   and moves the date on.
6. **Payment Settlement OS** reverses a due when Asset Custody OS reports the Netbox found, rescued or reinstalled.

What the CSP sees of each money event: [01-actions.md](../01-actions.md#csp-owner).

Business branches:

- **Internal-team or unknown recovery method** → Compensation OS decides ₹0 and writes no ledger row.
- **Late confirmation on the custody-scan or warehouse route** → ₹0. The main pickup route sends no start time, so
  the cut-off never applies there.
- **Warehouse return of a Netbox in CUSTOMER_RECOVERY_PENDING** → pays the recovery payout like a CSP return
  ([step 8](08-after-recovery.md)).
- **Wiom Ops marks a Netbox lost** → Path A at the quoted price, from the states the mark-lost setting allows.
- **Deposit short for Path B** → the due rolls to the next collection date, and the CSP gets a top-up request.
- **No go-live date for the CSP** → the due stays PENDING with no date; a due created before go-live is
  NOT_COLLECTABLE.
- **Found again by its CSP** → the scan route reverses. **Rescued or reinstalled** → the request route reverses
  ([step 5](05-pickup-called-off.md)).
- **Blocked pickup correction** → Wiom Ops sends a LOST or WRITTEN_OFF Netbox back to CUSTOMER_RECOVERY_PENDING with
  no reversal of the first charge.
- **CSP exits** → at CSP exit: S4 the wallet pays out and collection pauses; at CSP exit: S5 Payment Settlement OS
  releases the deposit and closes the wallet, and collection runs take the CSP up again.

## 3. Rules, timers and money

- **Payout gates.** Method first: CSP pickup, self-drop and warehouse return pay; internal-team and unknown methods
  pay ₹0. The 30-day cut-off (code default) applies only when the confirmation carries the recovery start time.
  Asset Custody OS clears that time before sending on the main pickup route; the custody-scan and warehouse routes
  keep it. No readable sender uses the self-drop method: TAS always sends CSP pickup, so that method arrives only
  where a caller names it on Asset Custody OS's recovery routes. CSP app: accept a self-drop sends no confirmation
  and pays ₹0 ([step 3](03-field-recovery.md)).
- **One payout per spell.** Each route out of CUSTOMER_RECOVERY_PENDING moves the Netbox in one step, so a Netbox
  pays once per spell; a Netbox that re-enters recovery can earn again.
- **No exit check on payouts.** The recovery payout skips the exited-CSP check that the connection credit runs.
- **Path A price.** Full cost × age-band rate, with a ₹300 floor (code default). An unknown Netbox
  type gets no charge; an unknown commission date prices at the first band.
- **Path B price.** ₹200 flat (code default), whatever the Netbox's age.
- **Collection.** Payment Settlement OS collects a loss due only in a run on a collection date, once the due's own
  date has come, and only for a CSP with a go-live date. It settles Path A dues before Path B dues. Path A never
  touches the deposit; Path B never touches the wallet and is all or nothing.
- **Go-live.** Each run re-dates open dues once Wiom Ops sets the date.
- **Top-up.** When a Path B charge would leave the deposit under its minimum, Payment Settlement OS asks the CSP to
  top up and sets a Top Up Deadline 14 days out (code default).
- **Two reversal routes.** Their lookups and outcomes sit on CSP due: PENDING, SETTLED → REVERSED in
  [02-lifecycles.md](../02-lifecycles.md#csp-due).
- **Dispute and review.** Neither route touches a due in MANUAL_REVIEW_REQUIRED. No CSP-platform code writes
  DISPUTED_PENDING_REVIEW or moves a due out of MANUAL_REVIEW_REQUIRED.
- **Write-off.** A WRITTEN_OFF Netbox has no due, so a reversal for it moves no money.
- **Exit.** At CSP exit: S4 Payment Settlement OS moves the wallet to settling and pays out its balance. Collection
  runs skip a CSP only while its wallet is settling. At CSP exit: S5 Payment Settlement OS releases the deposit's
  ledger balance without netting open dues and closes the wallet. From then on, each run takes the exited CSP up
  again whenever it has an open due. Compensation OS moves the CSP's compensation posture to exit-settled at S5,
  which stops connection credits and carry-fee charges, but not the recovery payout or loss pricing.
- **After exit.** Compensation OS still prices a later loss with no exit check. A Path A due collected after S5
  finds the wallet paid out at S4; what the wallet can't cover goes to loss excess, which Payment Settlement OS takes
  from later credits. A Path B due, open at exit or priced after it, finds an empty deposit. On each collection date the due
  rolls on and Payment Settlement OS sends a top-up request. Once the Top Up Deadline passes with the deposit still
  short, the next run sends a minimum-breach notice and clears the deadline, so the cycle starts again. The CSP
  notification service pushes both to the owner and Manager Plus. So Wiom keeps asking a CSP that has left to top
  up for a Netbox it can no longer collect (ISS-NBREC-270 (Medium)).
- **Exit financial status.** Payment Settlement OS's own status and residual for the exit, and what Exit OS
  records instead (WRITTEN_OFF for every exit that completes today): the Exit financial status lifecycle in
  [02-lifecycles.md](../02-lifecycles.md#csp-exit).
- **Carry fee.** A recovered Netbox in IDLE can start carry fee: [step 8](08-after-recovery.md).

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Recovery payout amount | set at deployment, no code default (only the local-run settings file sets ₹50) | Engineering | Payout, and the reward line the CSP sees |
| Payout cut-off | 30 days, code default | Engineering | A late confirmation on routes carrying the start time pays ₹0 |
| Path B charge | ₹200, code default | Engineering | Amount charged |
| Path B amount shown | The non-recovery value, an Asset Custody OS deploy setting with no code default, held apart from the ₹200 charge | Engineering | Amount the warning shows the CSP |
| Path A rates and full costs | set at deployment, no code default | Engineering | Path A amount |
| Path A floor | ₹300, code default | Engineering | Lowest Path A amount |
| Cool-offs and collection dates | set at deployment, no code default | Engineering | When dues collect |
| Deposit minimum | ₹20,000, code default | Engineering | When a Path B charge asks for a top-up |
| CSP go-live date | per CSP, set by direct database update | Wiom Ops team | Whether dues get a date or are NOT_COLLECTABLE |
| Collection-run and loss-sweep schedulers | each service's scheduler flag, on by code default: Payment Settlement OS schedules its collection run at start-up, and Asset Custody OS arms a loss timer per Netbox that runs the global loss sweep. The CSP gateway also routes the loss sweep for an outside caller, as it does the hand-back sweep | Engineering | Whether dues collect and timed Path B starts |
| Tax register flags | two remote flags, off by code default | Wiom Ops team, after the Wiom Finance team confirms | A tax entry per credit |
| States Wiom Ops can mark lost | set at deployment, no code default | Engineering | Whether Wiom Ops can mark a Netbox in CUSTOMER_RECOVERY_PENDING lost at the Path A price, leaving its pickup task open ([step 2](02-pickup-assignment.md)) |

## 5. Upstream, downstream and interfaces

- **Fed by:** [step 3](03-field-recovery.md) (scan, report unable), [step 4](04-photo-review.md) (approval),
  [step 5](05-pickup-called-off.md) (rescue and reinstall reversals), [step 8](08-after-recovery.md) (warehouse
  return, write-off, exit), and Blocked pickup correction.
- **Why it exists** (`inferred`): to reward bringing the Netbox back, and to make leaving it cost the CSP.
- **Depends on it:** the Security Deposit (Netbox ordering room and top-ups), the wallet, exit settlement and tax
  registers.
- **Other workflows:** `device-loss-liability`, `carry-fee-accrual`, `exit-settlement` and `sd-top-up` share the
  dues, deposit and wallet records.
- **Precedents:** `installation-payout-credit` refuses a credit to a CSP whose exit has settled; that exit guard is
  the one the recovery payout lacks. Fraud and Fundamental Principles Violation holds already cover the recovery
  payout, because they act on the whole wallet it lands in: a frozen payout posture holds the wallet, and a
  Fundamental Principles Violation hold reserves against its balance. The Wiom Finance team's adjustment batch
  corrects money by hand, outside this workflow.
  - **Telling the CSP before collection:** the CSP app's missing-Netbox and pickup charge lists already show, per
    path and per Netbox, the dues that collect on the next collection date, with the amount and the date, and the
    dues already collected ([01-actions.md](../01-actions.md#csp-owner)). They lack the cause, the pickup and a
    per-row date, though each CSP due stores its loss detection time. A design that explains charges
    before collection can extend these rows rather than build a new notice.

## 6. Design hazards

- ISS-NBREC-11 · a Blocked pickup correction reopens a lost Netbox with no reversal, so the CSP can pay twice ·
  must not build on the reopen; any path out of LOST must request its reversal.
- ISS-NBREC-13 · a third-party return pays the holder ([step 8](08-after-recovery.md)) · must not read the payout
  as a CSP recovery.
- ISS-NBREC-16 · the scan route refunds the newest due for the Netbox, any CSP or kind, and can refund twice ·
  must not extend the scan route; refund lookups must filter CSP and kind.
- ISS-NBREC-18 · another CSP's false report unable charges the victim ₹200 ([step 3](03-field-recovery.md)) · must
  not treat a charge as the holder's act.
- ISS-NBREC-20 · Compensation OS pays the CSP and method the confirmation names ([step 3](03-field-recovery.md)) ·
  must not treat either as checked.
- ISS-NBREC-47 · Compensation OS skips the 30-day cut-off on the main pickup route · must not rely on the cut-off
  as a cap on late payouts.
- ISS-NBREC-52 · CSP exit: S5 releases the deposit with a Netbox charge still open ([step 8](08-after-recovery.md))
  · must not add a charge assuming exit collects it.
- ISS-NBREC-55 · carry fee can land on a non-holder ([step 8](08-after-recovery.md)) · must not price "Wiom collects
  it" on that route.
- ISS-NBREC-59 · mark lost and approvals move money under any name ([step 4](04-photo-review.md)) · must not trust
  the recorded actor.
- ISS-NBREC-60 · the custody scan pays the caller, not the checked holder ([step 3](03-field-recovery.md)) · must
  not move money there without a holder check.
- ISS-NBREC-61 · the self-revert (Netbox custody: LOST → IDLE through the CSP gateway's revert route) takes a
  caller-named CSP and leaves the current holder's charge in place · must not rely on a caller-named CSP as proof
  of custody; reverse under the holder.
- ISS-NBREC-79 · a returned Netbox can still time out and be charged ([step 8](08-after-recovery.md)) · must not
  charge on timeout alone.

## 7. Unknowns

- How many CSPs lack a go-live date (production data).
- How exit money reaches a bank account (exit settlement owners).
- Policy not set in code (Wiom Finance team and the CSP platform owner): whether a third-party return should clear
  a charge; whether Path B should fall back to the wallet; whether exit should net open dues; whether a second
  payout after re-entry is meant.
