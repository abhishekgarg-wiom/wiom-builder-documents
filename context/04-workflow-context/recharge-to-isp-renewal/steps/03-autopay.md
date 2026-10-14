# Step 3 · Autopay debit

Workflow step 3 of 8 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

- **Entry:** Autopay mandate: ACTIVE on a customer whose plan is 28 days or more and whose offering is the
  version-two one; the day-24 event fires.
- **What feeds it:** a mandate set up by an older client or another caller (the current app cannot set one up).
- **Exit, debited:** a new plan queued from the current end, as in [step 2](02-customer-recharge.md), and *recharge
  paid* to the CSP platform.
- **Exit, failed:** up to three attempts a day apart; then the lapse chain of [step 5](05-expiry-grace-period-lapse.md).
- **Exit, stopped:** Autopay mandate: ACTIVE → REVOKED or EXPIRED; the next cycle is manual.
- **Who owns the truth here:** the payment gateway owns the mandate; the customer backend owns its copy, the debit
  schedule and the plan.

## 2. Flow

```mermaid
sequenceDiagram
  participant C as Customer
  participant CA as customer app
  participant CB as customer backend
  participant PAY as legacy payment service
  participant GW as payment gateway
  participant BR as bridge service
  Note over CB: day-24 event, plan of 28 days or more, mandate active, version-two offering
  CB->>CB: schedule the autopay debit 37 hours before the end
  CB->>PAY: notify and debit, amount after autopay discount and best coupon
  PAY->>GW: debit the mandate
  GW-->>PAY: result
  PAY->>CB: autopay result
  alt debit succeeded
    alt bill already paid and the end more than 20 days away
      CB->>PAY: refund as a duplicate
    else
      CB->>CB: plan rows from the current end, end rounded to 11:30
      CB->>BR: recharge paid
    end
  else notification failed three times, or a debit already in progress
    Note over CB: nothing happens, nothing is sent
  else debit failed
    CB->>CB: retry after a day, up to three times, while still unpaid
    CB->>C: failure text and messages
  end
  opt customer stops autopay
    C->>CA: Customer app: stop autopay
    CA->>CB: stop, with a reason
    CB->>GW: revoke
    CB->>CB: Autopay mandate: ACTIVE → REVOKED
    Note over CA: "Auto-Pay has been stopped", even on a failure
  end
```

Actions:

1. **The customer backend** fires the day-24 event and, for an active mandate on the version-two offering, schedules
   the autopay debit 37 hours before the plan end, and the day-7 lapse event.
2. **The customer backend** works out the amount (plan price less the migration coupon, the autopay discount and the
   best coupon) and asks the legacy payment service to notify the customer and debit the mandate.
3. **The legacy payment service** reports the result back to the customer backend.
4. **The customer backend** makes the plan rows from the current end on success, then sends the success text and
   *recharge paid*; on failure it retries after a day, up to three times.
5. **The customer** can stop autopay ([01-actions.md](../01-actions.md#customer)); the gateway's own revoke, pause or
   expiry also stops it.

Business branches:

- **Plan shorter than 28 days** → no day-24 event, so no debit and no due chain: PayG customers recharge by hand.
- **Debit for a bill already paid far ahead** → refunded as a duplicate.
- **A recharge message whose source marks autopay** → the recharge path of [step 2](02-customer-recharge.md) refunds
  it. A source text containing "wg" is treated as an online payment and makes a plan.
- **Customer recharges by hand while a mandate is active** → nothing interlocks; both can land.
- **A cancel queued on the mandate when the customer recharges** → the recharge revokes the mandate.

## 3. Rules, timers and money

- **Debit time:** 37 hours before the plan end, then at the next autopay date less 31 hours; the customer backend
  sets the next autopay date to 12 hours before each new end.
- **Retries:** a notification failure after an hour, up to three; a debit failure after a day, up to three, while
  the computed status is not paid.
- **Silent stops:** after the third notification failure the customer backend only logs it: no debit, no message.
  The debit step also does nothing, and sends nothing, when an autopay payment from the last five days is still in
  progress, or when the mandate is no longer ACTIVE at debit time. The AutoPay screen keeps showing its date
  ([01-actions.md](../01-actions.md#customer)).
- **Plan ends** for autopay payments round to 11:30, which can shorten a plan by up to about 12 hours.
- **What an autopay plan skips** compared with a manual recharge: the legacy record close, the queued-cancel revoke and
  the offer call.
- **Money:** the customer's mandate pays Wiom, less an autopay discount; nothing moves for the CSP.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Who gets autopay | plans of 28 days or more on the version-two offering; code | Engineering | PayG plans are excluded |
| Debit lead time | 37 hours, code default | Engineering | How early the customer is charged |
| Retry count and gap | 3, a day apart, code default | Engineering | Recovery of failed debits |
| Autopay discount | per offering, customer backend data | Wiom Product team (UNKNOWN) | The customer's reason to keep autopay |
| Mandate setup in the app | always off in the current app; code | Engineering, by app release | Whether new customers can join autopay |

## 5. Upstream, downstream and interfaces

- **Fed by:** a mandate made outside the current app; [step 2](02-customer-recharge.md) (a payment with the opt-in).
- **Why it exists** (`inferred`): to keep monthly customers from lapsing.
- **Feeds:** [step 4](04-recharge-validated.md) through *recharge paid*; [step 5](05-expiry-grace-period-lapse.md) on failure.
- **Other workflows:** netbox-recovery revokes the mandate when the Netbox is collected; a daily job (on by code
  default; prod UNKNOWN) moves every customer whose mandate is expired or revoked, and none active, to the PayG plan
  setting on their Netbox, telling the customer nothing; so a gateway revoke silently turns the customer into a PayG
  customer.
- **Precedents:** the manual recharge path of [step 2](02-customer-recharge.md) does the side effects this path skips.

## 6. Design hazards

- ISS-RECHARGE-33 · an open route writes any mandate status · must not treat Autopay mandate as the gateway's truth.
- ISS-RECHARGE-34 · an autopay debit can also arrive as a recharge message and make a second plan · must not add a
  second autopay intake.

## 7. Unknowns

- Who still sets up mandates, and how many customers have one (mandate data).
- What source text the payment service puts on autopay debits, and whether it also sends *payment captured* for them.
- Whether the daily PayG migration job for expired autopay customers is on in prod (it is on by code default).
