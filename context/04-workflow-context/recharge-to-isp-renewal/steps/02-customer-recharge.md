# Step 2 · The customer recharges in the app

Workflow step 2 of 8 · Status: DRAFT · As of: 2026-10-09

## 1. Boundary

- **Entry:** a customer with a plan, before or after its end, opens plans from the chat banner, a chat message or a
  push link. Also entered by a reward redeemed into a free plan.
- **What feeds it:** the reminders of [step 5](05-expiry-grace-period-lapse.md); plan recommendations; recharge offers
  (Recharge offer: LIVE, inside its time and audience window); coupons.
- **Exit, normal:** the customer backend has new plan rows queued after the current plan end (or from now after a
  lapse), the timeline events moved to the new end, and *recharge paid* sent to the CSP platform
  ([step 4](04-recharge-validated.md)).
- **Exit, payment not captured:** no plan; the app shows failed or pending.
- **Exit, captured but lost:** the customer backend fails while making the plan and acknowledges the message anyway;
  nobody is told.
- **Who owns the truth here:** the legacy payment service (not in the repos read) owns the payment; the customer
  backend owns the plan rows and refund requests; the customer offer service owns offers and rewards.

## 2. Flow

```mermaid
sequenceDiagram
  participant C as Customer
  participant CA as customer app
  participant CPS as customer profile service
  participant OFF as customer offer service
  participant PAY as legacy payment service
  participant CB as customer backend
  participant LEG as legacy tickets service
  participant MO as message orchestrator
  participant BR as bridge service
  C->>CA: Customer app: open plans
  CA->>CPS: plan recommendation
  CA->>OFF: live recharge offer
  C->>CA: Customer app: pick a plan and see the bill
  C->>CA: Customer app: pay online or by scan-to-pay code
  CA->>PAY: create transaction, plan, coupon, offer, autopay opt-in off
  alt payment kit says charged
    Note over CA: success after three seconds, no server check
  else otherwise
    CA->>PAY: payment status, every few seconds
    Note over CA: success, or pending then failed, or failed
  end
  PAY->>CB: payment captured
  CB->>CB: plan starts at the current plan end, or now after a lapse
  CB->>OFF: offer reward, when one rode on the payment
  OFF->>OFF: Reward: (new) → CREDITED
  CB->>CB: one plan row per 28-day slice, Timeline event: ACTIVE → INACTIVE then (new) → ACTIVE
  CB->>CPS: close the deposit order
  CB->>CB: Legacy ISP renewal task: (new) → TODO, payment-success text per slice
  CB->>MO: payment-success message with the new plan end
  CB->>LEG: close cash-collection and pickup records for the Netbox, pickups as retained
  CB->>BR: recharge paid
  Note over BR: continues in step 4
```

Actions:

1. **The customer** opens plans and picks one ([01-actions.md](../01-actions.md#customer)). The plan list comes from
   the customer profile service's plan recommendation; a live recharge offer adds extra internet days to some plans.
2. **The customer** pays online through the payment kit or with a scan-to-pay code. **The customer app** creates the
   transaction at the legacy payment service, with the plan, any coupon, any offer reward and the message key that
   routes the captured payment to the customer backend.
3. **The legacy payment service** sends *payment captured* to the customer backend's queue.
4. **The customer backend** works out the start (the current plan end, or now), applies the wallet discount and any
   migration coupon, and calls the customer offer service when an offer rode on the payment.
5. **The customer backend** writes one plan row per slice, moves every timeline event to the new end, asks the customer
   profile service to close the account's deposit order, writes a legacy ISP renewal task for the CSP, and sends the
   payment-success text.
6. **The customer backend** also triggers a payment-success chat message carrying the new plan end and length, after
   plan processing returns whether or not a plan was made.
7. **The customer backend** asks the legacy tickets service to close the Netbox's open cash-collection and pickup
   records (pickups with resolution retained, which releases no refund), and publishes *recharge paid* once for the
   payment.

Business branches:

- **Recharge before the end** → the new plan queues behind the current one; the customer sees no change of status.
- **Recharge after the end** → the plan starts now; the banner may still say net inactive until chat reloads.
- **Recharge after the day-15 lapse check** → the CSP platform rescues the connection ([step 4](04-recharge-validated.md));
  the deposit order closes, so a refund owed is lost (netbox-recovery step 7).
- **App shows failed, payment lands later** → a retry makes a second transaction and a second plan.
- **Reward redeemed** → Reward: CREDITED → REDEEMED and the customer offer service asks the customer backend for a free
  plan, which runs actions 4, 5 and 7 (the payment-success text, not the chat message). On a lapsed account the
  customer backend reads it as a first recharge.
- **Free outage-compensation plan** → staff send the customer backend a list of customers with a number of days, on a
  route checked only by a shared password (team and screen UNKNOWN). For each, the customer backend makes a plan with
  nothing to pay through the same plan activation as a paid recharge (action 5 and *recharge paid*). So the deposit
  order closes, the timeline moves to the new end, and the CSP platform can rescue a lapsed connection. The route also
  asks the legacy tickets service to close the Netbox's cash-collection and pickup records, as a paid recharge does.
  netbox-recovery terminology calls it the bulk outage-compensation plan; which folder is its home is an open owner
  question.
- **Older app versions** (no plan details on the payment) → the customer backend records analytics only and makes no
  plan; its own comment says the payment side does.
- **Offer ended before the payment lands** → the offer bill promised extra internet days; the customer offer service
  refuses the reward because the offer is no longer live at capture, and nothing tells the customer.
- **Plan refund** (plans bought after install; the pay-at-install groups' (J4N, J4R, J5N, J5R) install-day first-plan
  payment is refunded in `address-to-install`) → the Wiom CX team raises Recharge refund request: (new) → PENDING (by
  payment from Plan & Billing, or for the active plan from customer search), then approves or rejects it in the Refund
  Requests queue. For grouped bookings the first plan carries the booking's payment transaction, so its refund draws on
  the booking payment, which a booking cancel may already have refunded (ISS-RECHARGE-69); approval sends one refund
  message to the legacy payment service ([01-actions.md](../01-actions.md#wiom-cx-team)). Approval changes no plan row
  and tells the CSP platform nothing, so refunded days stay on both sides. A refund dispute is settled on Plan &
  Billing, the chat and network diagnostics; none of them shows whether the CSP renewed the ISP plan.

## 3. Rules, timers and money

- **Start of the new plan:** the latest end of any plan row, if still ahead; otherwise now. The app shows its own
  dates by the same rule. Its advance-pay flag (sent true only for plans of 28 days or more bought more than 2 days
  before the end) does not move the start: the customer backend uses it only to fill the wallet-policy pending amount
  when nothing else is due.
- **Slices:** plans of 28 days or more are cut into 28-day slices; each slice repeats the side effects (text,
  analytics, legacy ISP reminder).
- **Coupons:** plans under 28 days take only percentage coupons; plan-specific coupons apply to their plans; the app
  suggests the biggest; a coupon and an offer cannot combine.
- **The customer backend's ISP coverage flag:** on each payment it marks the plan as needing an ISP renewal for 30
  days from the start, unless an earlier payment already covers it. Nothing on the CSP platform reads this flag; the
  CSP's real ISP renewal work comes from [step 6](06-isp-renewal-task.md).
- **Recharge offers:** a live offer adds extra internet days to chosen plans as a Reward (an entitlement extension),
  credited after capture only if the offer is still live then. It reaches customers whose days since the plan end fall
  inside its audience window ([02-lifecycles.md](../02-lifecycles.md#recharge-offer)); negative values reach customers
  who still have days; two live recharge offers cannot share audience days. Automatic rewards turn into a free plan at
  once; manual ones wait in My Rewards.
- **Refunds:** amount = paid amount ÷ the plan's days × the days refunded; dates anywhere inside the plan, past
  days included, up to the whole plan (no check against today); payments no older
  than six months; one open request per payment. The refund status moves to success only when someone lists the
  queue.
- **Money:** the customer pays Wiom through the legacy payment service. No CSP money moves on a customer recharge in the
  code read, except the legacy first-recharge release on a first plan of 30 days or less. A reward plan costs the
  customer nothing. A plan refund returns money to the customer and changes nothing for the CSP.
- **No duplicate check:** a payment message delivered twice makes two plans.

## 4. Levers

| Setting or rule | Value and source | Who can change it | Effect |
|---|---|---|---|
| Plan list | the plan recommendation, by segment; customer profile service | Wiom Product team (UNKNOWN who edits it) | Which plans and prices the customer sees |
| Recharge offers | Recharge offer: LIVE, its time window, audience window and reward rules; customer offer service | Other Wiom staff (team UNKNOWN), in Wiom Hub, offer engine | Extra internet days on chosen plans, and for whom |
| Refund rules | six months, per-day amount, one open request; customer backend code | Engineering | Which recharges the Wiom CX team can refund |
| Coupons | the customer backend's coupon rules | Engineering | Discounts per plan length |
| Start rule | current plan end or now; customer backend code | Engineering | Whether early recharges stack |
| Slice length | 28 days, code default | Engineering | Repeated side effects; legacy ISP renewal tasks per slice |
| Pre-expiry and post-expiry message days | a database setting, defaults in code | Wiom Product team (UNKNOWN) | When reminders go out |

## 5. Upstream, downstream and interfaces

- **Fed by:** [step 5](05-expiry-grace-period-lapse.md) (reminders and the banner), [step 1](01-first-plan-at-install.md)
  (the plan that is ending).
- **Why it exists** (`inferred`): PayG pays for short plans one at a time.
- **Feeds:** [step 4](04-recharge-validated.md) (*recharge paid*); [step 5](05-expiry-grace-period-lapse.md) (new lapse
  clock); netbox-recovery (records closed, deposit order closed, rescue).
- **Other workflows:** netbox-recovery reads the closed deposit order and the closed pickup records; the inventory
  system also reads *recharge paid*.
- **Precedents:** autopay ([step 3](03-autopay.md)) makes plans through a separate path that skips the record closes
  and the offer call.

## 6. Design hazards

- ISS-RECHARGE-33 · the customer backend checks no caller on plan routes · must not build a new way to grant plans on
  top of them.
- ISS-RECHARGE-34 · one payment can make two plans · must not add consumers of *payment captured* or replay it.
- ISS-RECHARGE-69 · a refund of a grouped booking's first plan refunds the booking payment, which a booking cancel can
  also refund (booking-fee-to-address's ISS-BOOKING-22) · must not refund a transaction the plan does not own.
- ISS-RECHARGE-35 · a reward plan on a lapsed account counts as a first recharge and sends the legacy release · must not
  drive money from the first-recharge flag.

## 7. Unknowns

- Which queue the legacy payment service delivers to, and whether the message topic path also carries the
  same payment (legacy payment service owners).
- Whether the legacy payment service dedupes a retry after a "failed" screen (payment logs).
- The wording of the success, reminder and offer messages (message templates, not readable); the success message is
  handed the new plan end.
- What the legacy payment service does with a refund message, and whether it refunds a "failed" payment by itself
  as the app promises (legacy payment service owners).
