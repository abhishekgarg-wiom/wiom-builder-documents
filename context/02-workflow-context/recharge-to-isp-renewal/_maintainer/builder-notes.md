# Recharge to ISP Renewal · Builder notes

**As of:** 2026-10-08. Detail that changes no design (copy, routing, field names, analytics), kept for the
implementation stage. Code locations are in `sources.md`.

## Wiring and routing

- The customer app hands the legacy payment service a queue address for the captured payment (`customer.fifo` in one
  region); the customer backend's listener default is a different queue name and region, with the prod value in a
  secrets store. A second intake on the message topic (`customer.payment.renewal`) is also live in prod config. Which
  carries prod traffic is UNKNOWN (core §9).
- The bridge service's queue is named for ISP renewals (`isp.renewal.request.queue`) but carries customer recharges.
- The payments service in the snapshot defines a `renewal-payment` intent that no caller uses; customer recharges
  still go through the legacy payment service.
- TAS registers its ISP renewal subscriptions under two prefixes; only the top-level registry block is registered at
  start-up. The routing registry stores one row per service and event type, so the second block could not coexist
  anyway.
- The attention framework subscribes to `SupplyRechargeNeeded` and `CustomerRechargeConfirmed` (PascalCase); the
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
- Automation errors: insufficient wallet balance, customer not found, subscriber inactive, plan selection required,
  system issue, unknown. Low balance sheet: "{count} customer recharges are stuck on this ISP".
- Install proof copy: "₹{amount} ready to claim", "Add photo of 3-month ISP renewal" (dominance) or "1-month"
  (standard), "Proof is being verified · Result within 48 hours", fault reasons with detail (unreadable photo, field
  missing, wrong page, wrong connection, duration short, already claimed), "₹{amount} has been added to your wallet".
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
- `recharge_period_days` on a claimed window is always the configured 30, whatever the window.
- TAS sets `speed_limit` 100 on every new ISP renewal task.
- Customer Access Entitlement OS's `prior_access_state`, `supply_disruption_start` and cumulative counters are written
  on supply moves; no reader matters to this workflow.
- Connection Lifecycle OS's pause count, pause clock start and pause reason have no reader.
- The customer backend's `isCommissionEligible` is true on every plan row and never set false.
- Booking writes `NETBOX_CONFIGURED` after the first plan; proactive recharge-nudge scheduling there is removed in code.
- The customer backend's computed status thresholds: wallet policy (paid until 2 days before the latest end, overdue
  with interest from about day 6, disconnected about day 22); active-plan view (due within 10 days before, overdue to
  day 6, overdue with interest to day 21); customer state (15 pickup grace days).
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

- Whether the Renewal Validator's window sweeps and the expiry poll have an outside caller in prod (nothing in the
  snapshot; both are reachable through public routes).
- The prod values of the grace window, install verification switch, base payout rate and automatic approval.
- Whether a stored Customer status overwrite from any value is intended as a transition (the writer overwrites
  whatever is there; the "next cycle" rows in the lifecycle are inferred from that).
- Whether the install's first ISP renewal payout is an ISP renewal payout or a separate install payout (owner question).
- Whether the first recharge usually loses the race to the access record (step order says yes; logs settle it).
- The late-claim re-pause chain (ISS-RECHARGE-51) is inferred from the code paths and needs the sweeps to run.
