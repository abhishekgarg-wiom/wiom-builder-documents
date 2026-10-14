# Recharge to ISP Renewal · Builder notes

**As of:** 2026-10-14. Detail that changes no design (copy, routing, field names, analytics), kept for the
implementation stage. Code locations are in `sources.md`.

## Wiring and routing

- The customer app hands the legacy payment service a queue address for the captured payment, from its per-build
  config; the customer backend's queue listener has its own setting (`code default` `customer-v3.fifo`). The customer
  backend also has a second intake on the message topic (`customer.payment.renewal`). Which of the two the legacy
  payment service, which is not in the repos read, sends to is UNKNOWN (core §9).
- The bridge service's queue is named for ISP renewals (`isp.renewal.request.queue`) but carries customer recharges.
- The payments service in the snapshot defines a `renewal-payment` intent that no caller uses; customer recharges
  still go through the legacy payment service.
- TAS registers its ISP renewal subscriptions under two prefixes; only the top-level registry block is registered at
  start-up. The routing registry stores one row per service and event type, so the second block could not coexist
  anyway.
- The Unified Attention Framework (UAF) subscribes to `SupplyRechargeNeeded` and `CustomerRechargeConfirmed` (PascalCase); the
  producers emit upper-snake names, so nothing arrives. Its seeded bell items would open `/earnings/recharge`.
- The CSP gateway serves the older ISP renewal path (`/es-recharge/**`) as public ("authorization deferred"); the
  newer `/v2/es-recharge/**` and `/api/es-recharge/**` paths pass through the gateway's token parse only. Every gateway
  ISP renewal controller checks just that a bearer header starts with "Bearer ".
- The CSP app's automation module still contains screens and view models for the older ISP integration service
  (`isp/api/v1|v2/*`: pending claims, ticket detail, process trigger). No navigation reaches them.
- The CSP app's drawer entry for the ISP renewal hub is commented out, and nothing navigates to the hub graph; its
  history screen has no backend read.
- Wiom Hub's ISP Recharge Proof and ISP Renewal Tracking pages are commented out in routes and menus; their API files
  remain.
- The customer backend's legacy ISP reminder (`renewal.capture.payment.success`) is bound in the installation
  service's config but only the version-two reminder queue is subscribed.
- `REMOTE_RECHARGE_DONE` (device queue) and `CALCULATE_AND_RELEASE_COMMISSION` (incentive queue) have no consumer in
  the snapshot.

## Customer app copy and behaviour

- Banner states: "Live / चालू है", "Net inactive / नेट रुका हुआ है", "Service suspended". The app's display enum
  (`ChatStickyState`) and status enum (`CustomerStatus` in the app model) are display only.
- Success screen: amount, "Plan: N days" (plan days without offer days), the device's date, transaction id, Wi-Fi name.
- Failed screen: "Payment failed! Any amount if debited will get refunded within 4-7 days".
- Pending screen: "Payment may take a few more minutes / we'll notify you once confirmed", 300-second timer, resumed on
  cold start.
- AutoPay screen display states (`AutoPayUiState`): active, cancel scheduled, revoked; stop reasons: did not
  understand autopay, insufficient balance, started by mistake, other.
- The night-recharge sheet ("Your net will start after X AM…") is unreachable.
- My Rewards tabs: new (credited, not past date), used, expired; unknown statuses hidden.
- `ActivePlanInfo.ispExpiryTime` (the customer backend's ISP coverage end) is parsed and unused; a commented-out
  `isISPRechargeExpired()` check sits in the bill view model.

## CSP app copy and behaviour

- Education: "All 50 Mbps customers · Update to the 100 Mbps plan · Earn ₹300 on each recharge"; card banner "Update
  to 100 Mbps - 30 days plan and earn Rs.300".
- Confirm: "Did you recharge {count} connections? This action cannot be undone." Calculated: "₹ {amount} commission
  will be transferred in some time." on a dialog that cannot be dismissed; its only button ("Recharge Now" or "Check
  Other Tasks") sends the claim. The "Recharge Successful · You earned ₹{amount}" labels are unused: on success the app
  shows nothing, reloads the list after two seconds and goes home when nothing is pending. Failure: "Something went
  wrong · Could not release commission. Please try again."
- Automation success: "Recharges: {count}", "Total share: ₹{amount}", "Collect your share"; collect leads to "₹X" and
  "₹Y total earnings till today" (the app session's sum). Technical-issue screen promises the recharge will be done and
  earnings credited once resolved; nothing retries.
- Automation errors: insufficient wallet balance, customer not found, customer inactive on the portal, plan selection required,
  system issue, unknown. Low balance sheet: "{count} customer recharges are stuck on this ISP".
- Installation ISP renewal proof copy: "₹{amount} ready to claim", "Add photo of 3-month ISP renewal" (dominance) or
  "1-month" (standard), "Proof is being verified · Result within 48 hours", fault reasons with detail (unreadable photo,
  field missing, wrong page, wrong connection, duration short, already claimed), "₹{amount} has been added to your
  wallet".
- Display enums `RechargeStatus`, `RechargeUiState`, `RechargeDialogState`, `RechargeProgressState` are display only.
- `ReleaseCommissionResult.isSuccess` is always true; any 200 shows success.
- The app polls TAS 24 times at 5-second intervals after an automation run.

## Wiom Hub

- ISP Verification permission groups: review (list, detail, confirm, fault), enabled CSPs (list, update, add),
  dominance (plans, check enrolment, enrol).
- Review queue tabs map to review states: needs review and admin review → PENDING; waiting on the CSP → REJECTED; done →
  ACCEPTED; "auto released" → EXPIRED (never written).
- The plan-and-billing page reads the connection's ISP renewal tasks through TAS's internal query route.

## Backend details

- The Renewal Validator's processed-events table has a status column (PROCESSED, DUPLICATE, SUPERSEDED, FAILED,
  REPLAY_SKIPPED); it is an idempotency log, not a business lifecycle. Customer Recharge Validator's has PROCESSED,
  DUPLICATE, FAILED (only PROCESSED written).
- The Renewal Validator's bulk window import route writes windows with no event.
- The Renewal Validator's `/recharge/expired` route discards whatever it receives.
- `recharge_period_days` on a claimed window is always 30, the period setting's `code default`, whatever the window.
- TAS sets `speed_limit` 100 on every new ISP renewal task.
- Customer Access Entitlement OS's `prior_access_state`, `supply_disruption_start` and cumulative counters are written
  on supply moves; no reader matters to this workflow.
- Connection Lifecycle OS's pause count, pause clock start and pause reason have no reader.
- The customer backend's `isCommissionEligible` is true on every plan row and never set false.
- Booking writes `NETBOX_CONFIGURED` after the first plan; proactive recharge-nudge scheduling there is removed in code.
- The customer backend's computed status thresholds: wallet policy (paid until 2 days before the latest end, overdue
  with interest from about day 6, disconnected about day 22); active-plan view (due within 10 days before, overdue to
  day 6, overdue with interest to day 21); customer state (the plan's grace period days, else 15).
- Customer Access Entitlement OS's access cut-off delay: the base config's fallback is `${GRACE_WINDOW:86400}`, bound to
  a `Duration` with no unit, so 86,400 milliseconds (86 seconds, the folder's `code default`); the field's source
  literal is `Duration.ZERO`. The guard adds the delay's whole seconds to the customer entitlement end. Its extension
  threshold (`${EXTENSION_THRESHOLD:3600}`, read as 3,600 milliseconds, 3.6 seconds; source literal 30 minutes) is
  marked dormant in code and nothing reads it.
- Customer Recharge Validator's expiry check interval (`${CRV_EXPIRY_CHECK_INTERVAL:60000}`, 60 seconds; literal 60
  seconds) has no reader: nothing schedules the expiry poll.
- Customer backend config commits default credentials (booking service key, CSP lifecycle token, a third-party token,
  an analytics passcode); see ISS-RECHARGE-33.

## Failure handling moved out of the steps (fix pass 1)

- Bridge service: a client error from Customer Recharge Validator drops the recharge; a server error gets the stream's
  default retries, then the message is lost; no dead-letter queue (ISS-RECHARGE-21).
- Customer Access Entitlement OS: when Connection Lifecycle OS cannot be read during a recharge on a blocked record,
  the handler throws "no CSP id" and rolls the whole recharge back; after the outbox's retries it is lost.
- Portal run system errors (page changed, browser, network) alert nobody in the code read.
- First plan never made at install (user lookup failure, plan not found, a grouped booking with no plan id): the
  booking still reads configured and the customer starts with no customer entitlement (ISS-RECHARGE-37).

## Gateway routes for the sweeps and the expiry poll

- The CSP gateway's controllers for the two window sweeps and the expiry poll check nothing and call the validators
  with the gateway's own service token. Their comments say a user token is required, but the gateway's token check is
  a filter for its declarative routes only, and its web filter lets a request with no bearer header through.
- The gateway's `public-endpoints.yml` is never loaded; the list it reads is in its `application.yml` and has no ISP
  renewal paths. The ISP renewal controllers are open to any validly signed token because the token check does not run
  for controllers, not because of that file.

## Least-sure facts

- Whether a stored Customer status overwrite from any value is intended as a transition (the writer overwrites
  whatever is there; the "next cycle" rows in the lifecycle are inferred from that).
- Answered (owner, 2026-10-13): the install's first ISP renewal payout is the Installation ISP Renewal Payout, a kind of
  ISP renewal payout. Compensation OS credits it at the pilot rate or its base rate (earnings).
- The late-claim re-pause chain (ISS-RECHARGE-51) is inferred from the code paths and needs the sweeps to run.

## Revise pass (2026-10-09 scope, written 2026-10-10)

- **Scope:** the install verification's money and the Installation ISP Renewal Payout's release are earnings' (no
  folder); this folder keeps the proof and its review by the Wiom Ops team, because the first ISP renewal window waits
  on it. The Install verification lifecycle stays because the first window depends on its outcome.
- **Customer app payment screens:** the kit screen is only a spinner; a 30-second safety net clears the kit payload;
  scan-to-pay offers a WhatsApp share to a friend ("I'll return the amount to you later via cash or UPI"); the
  WhatsApp waiting screen checks once per tap. The success screen's date is the phone's.
- **Customer app chat:** the chat buttons' action names (`openPlanPage`, `plansPage`, `seeRechargeOptions`,
  `viewRewardsPage`, `paymentHistoryPage`, `myCouponsPage`); a deep link is accepted only for plan page, return box
  and add UPI ID.
- **Wiom Hub refunds:** refund scenarios offered: shifting beyond 200 m, poor CSP service, never activated, later
  activated, CSP unable to provide service, permanent technical issue, others. The refund request list pages at 50.
  The full-refund message key is used only when every day of the plan is refunded.
- **Wiom Hub offer engine:** the budget is checked only on the page, not by the customer offer service; reward
  expiry 1–90 days for manual rewards.
- **Wiom Hub network diagnostics** calls the data-usage aggregator with a fixed bearer value written in the page's
  code; a lead for the aggregator's owners, not this workflow's defect.
- **Proof capture (CSP app):** the gallery check allows JPEG or PNG, at most four photos and 10 MB together; the
  camera path skips that check; photos upload one by one with a 120-second limit each; the app marks the proof under
  review itself after a successful send.
- **Proof review (recharge automation):** the queue's server tabs (needs review, waiting on the CSP, done) and the
  decided list have no Wiom Hub caller; the photo reading's verdict values and confidence tags are advisory.
- **CSP app earnings chip** calls ISP renewal payouts "Recharges" and says "You earn {rate} on each customer
  recharge"; the rate is the cycle's average (total over count).
- **Unreachable screens:** the CSP app's older automation progress screen and standalone error screen, its ISP
  renewal hub, manage and history screens, and its install wizard's ISP renewal brief; the customer app's variant F
  plan screen and night sheet.
- **Install card copy keys** for the proof states are in the CSP app's home labels (`proof.*`); the feed card uses
  the gateway's label keys for claim, under review, rejected and credited.
