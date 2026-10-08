# Scout: recharge-to-isp-renewal

Read-only scouting by an Explore agent, 2026-10-08, against the run's snapshot. **Leads for the author, not facts:**
the author re-derives everything from code. Paths under `~/Claude/.workflow-context-runs/2026-10-08/src/`:
CJ = `customer-java/src/main/java/com/wiom`; OS = `csp-os-yaml/services`.

**Wording is the highest risk here.** A customer **recharge** and a CSP's **ISP renewal** are different events
(different payer, payee and duration). The code mixes them in both directions (`RENEWAL_CAPTURE_PAYMENT` is a customer
recharge; `RECHARGE_CONFIRMED`, `recharge_gates`, `SUPPLY_RECHARGE_NEEDED` are ISP renewals; the queue
`isp.renewal.request.queue` carries customer recharges). Identifiers keep their spelling; prose never crosses the line.

## 1. Likely workflow steps
0. **What the install creates (settled by the scout):** the first plan uses the same path as every customer recharge,
   `firstRecharge=true`, `payableAmount=0` (booking-service-java `CreatePlanService.java:188-216` → CJ
   `service/impl/InternetActivationService.java:168-260`). Groups I, I1, I3: free 14-day plan (plan 15593); group E:
   2-day plan priced at the booking fee (15591); other groups: the plan already on the booking; ungrouped: the first
   polygon plan for the location. It also publishes `successful.customer.recharge` (CJ `InternetPlanProcessor.java:345`).
1. **First plan at install:** booking service → customer-java plan; downstream Customer Recharge Validator, Customer
   Access Entitlement OS, and the Renewal Validator's install seed through recharge automation's verification module.
2. **Customer recharge in the app** (plans → bill → Juspay or QR): customer app → legacy `payment-old-service` (not in
   the snapshot) → customer queue → customer-java recharge handler.
3. **Autopay debit:** payments / legacy → `CUSTOMER_AUTOPAY_EVENTS` → customer-java.
4. **Recharge validated:** customer-java → bridge service → Customer Recharge Validator → Customer Access Entitlement
   OS (enable access; rescue a connection pending deactivation).
5. **Customer expiry, grace, lapse:** reminders and R-day events scheduled in customer-java; day-15 check raises a pickup
   (netbox-recovery); separately the validator's expiry poll moves access toward blocked.
6. **ISP renewal window and obligation:** Renewal Validator sweep → window approaching → Customer Access Entitlement OS
   opens a proactive obligation → supply renewal needed → TAS creates an ISP renewal task (batch) → notification and
   home feed.
7. **CSP performs the ISP renewal:** by hand then a batch claim, or through recharge automation (TAS trigger → recharge
   automation runs the ISP portal → callback to TAS).
8. **Outcome:** success: batch confirmation → Renewal Validator gate → confirmed to Connection Lifecycle, Compensation
   and Customer Access → obligation RESOLVED. Failure: window lapses → expired → connection PAUSED → access
   CAEO_STATE_BLOCKED_BY_SUPPLY → reactive obligation.

## 2. Stored status fields (candidates for lifecycles)
- **customer-java plan** (`HomeRouterPlanInfo`, DynamoDB): no status column; state comes from time plus booleans
  (`isCommissionEligible`, `rechargeISP` from `expiryForInernetFromISP`, held 30 days; `InternetPlanProcessor.java:262-300`).
  Judge: no stored status field → no lifecycle; describe in conditions.
- **Customer `wgStatus`** (`MCustomerEntity.java:35`; `model/WgStatus.java`): PAID, DUE_ON, OVERDUE, OVERDUE_INTEREST,
  INTERNET_STOPPED, DISCONNECTED, REMOVED (netbox-recovery already has a Customer status lifecycle on this field —
  align). Also `status` Active, Archive; `autopayStatus` copied from the mandate; `migrationStatus` (no writer).
- **Mandate `t_mandate_info.status`** (`MandateInfoEntity.java:17,40`): ACTIVE, REVOKED, PAUSED, EXPIRED.
- **`ScheduledEvent.status`**: ACTIVE, INACTIVE.
- **payments-service `transaction.status`**: PENDING, SUCCESS, FAILED, REFUNDED, CANCELLED (SUCCESS never downgraded);
  intent booking-payment, installation-payment, renewal-payment (check whether recharges flow through it at all).
- **customer-offer-service**: `account_reward.status` CREDITED, REDEEMED, EXPIRED; `offer.status`.
- **Customer Recharge Validator**: `scheduled_expiries` booleans (no status field).
- **Customer Access Entitlement OS**: `caeo_state` CAEO_STATE_ENABLED, CAEO_STATE_BLOCKED, CAEO_STATE_BLOCKED_BY_SUPPLY,
  CLOSED (netbox-recovery already documents this lifecycle — align); `cl_state` copy;
  `supply_recharge_obligations.status` OPEN, RESOLVED, DISSOLVED (`reason` PROACTIVE / REACTIVE; resolution reasons).
- **Renewal Validator `recharge_gates`**: no status column (booleans `approaching_emitted`, `expired_emitted`;
  `detection_source`; `plan_code` STANDARD 30 days, BOOST_90, BOOST_120); `dominance_consent.consent_choice`.
- **Connection `current_state`**: shared enum (REQUESTED … DEACTIVATED); `pause_reason` RECHARGE_EXPIRED.
- **TAS `recharge_execution_candidates`** (V027, V034, V039, V066): `state` ACTION_REQUIRED, RESOLVED, CANCELLED;
  `threshold_state` NORMAL, URGENT, OVERDUE; `commission_status` UNCLAIMED, IN_PROGRESS, CLAIMED, DISBURSED, FAILED,
  SUCCESS; `renewal_execution_status` / `_sub_status` free text.
- **csp-recharge-automation-service `renewal_execution.execution_status`**: SUCCESS, SYSTEM_ACTION_REQUIRED, FAILED,
  IN_PROGRESS, PROCESSED, PARTNER_ACTION_REQUIRED, PROCESSING, SYSTEM_RECOVERY, UNKNOWN; `execution_sub_status` (29
  values); `approval_status` (no writer); `flow_type`; `install_verifications.verification_status` PENDING, VERIFIED,
  RELEASED_UNVERIFIED, SKIPPED; `verification_reviews.state` PENDING, ACCEPTED, REJECTED, EXPIRED, SUPERSEDED.
- **Computed, not stored:** customer-java `CustomerState` and `CustomerStatus`.
- **Display enums, not states:** CSP app `RechargeStatus`, `RechargeUiState`, `RechargeDialogState`; customer app
  `AutoPayUiState`; Wiom Hub refund-status enum.

## 3. Interfaces by actor
- **Customer** (CustomerApp-KOTLIN, `RenewalRoutes.kt`): manage page, plans, offer plans, bill summary, payment method,
  Juspay, QR, QR-on-WhatsApp, processing / success / failed / pending; My Rewards, free-trial carousel, night-recharge
  sheet, coupons; AutoPay screen (restart, stop with reason); chat recharge prompts; SMS on payment success. The new app
  never sets up a new mandate (`subscription=false`, `RenewalPaymentViewModel.kt:163`).
- **CSP owner, Manager Plus, Manager** (wiom-csp-app): home ISP renewal batch card (forks on `renewalFlowType ==
  AUTO_RECHARGE_FLOW`, `HomeScreen.kt:628-631, 732-733`); education screen then the connection-list batch claim dialog
  (`feature/recharge/ui/*`); recharge automation (connection list, credentials and saved portals, low balance, in
  progress, earnings screen; `feature/recharge-automation/ui/agentic/*`); "ISP Recharge" hub, manage and history from
  the drawer; push to OWNER, MANAGER_PLUS, MANAGER.
- **Technician:** not a push recipient; no recharge screen gated to Technicians (role gating not traced).
- **Wiom Hub users** (team not identified): ISP verification review queue (confirm, fault, pass, admin approve or
  reject), enabled CSPs, dominance opt-in; CSP pending tickets (read-only); customer plan and billing with refund by
  transaction; two hidden pages.
- **Wiom Finance team:** no tool found.

## 4. Cross-service flows (leads)
Customer recharge: app → `api/AddOnPayment/CreateTransaction` on `payment-old-service` (not in snapshot) → queue
`customer.fifo`; customer-java listens on SQS `customer-v3.fifo` and Rabbit `customer.payment.renewal` — which is live is
unsettled. Recharge handler (`CustomerFunctions.java:72-107`): new plan queued to start at current expiry; mandate
revoke; `informTicketService` closes cash and pickup tickets (rescues a legacy pickup); offer service recharge
confirmed. Post-activation (`InternetPlanProcessor.java:625-648`): reschedules R-day events (R15 pickup at plan end +
15 days); publishes `renewal.capture.payment.success` (legacy ISP reminder); if `rechargeISP` → legacy earnings
release (first recharge and short plans only); `COMMIT_RECHARGE` to ISP integration disabled;
`successful.customer.recharge` → inventory-service and bridge. Bridge → Customer Recharge Validator → confirmed →
Customer Access (rescue intent while pending deactivation) → entitlement refreshed → Renewal Validator re-check.
Renewal Validator windows: install seed `INSTALL:<candidate>` from verification (SKIPPED, TIMEOUT or VERIFIED); sweeps
emit window approaching 48h before the end, then expired. Proactive obligation → TAS candidate (window = end +1 to
+29 days, ₹300 shown). CSP claim: candidates → earnings calculate → `recharge/csp-app-confirmed/batch` → gateway → Renewal
Validator → confirmed → Connection Lifecycle (renewal on ACTIVE, resume on PAUSED) → obligation resolved; Compensation
credits a base payout. Automation: trigger → TAS IN_PROGRESS → automation customers/renewal → callback SUCCESS or
FAILED → same batch confirm. `isp/api/v1|v2/*`: no gateway route; called only from screens nothing navigates to
(effectively dead); two hidden Wiom Hub pages.

## 5. Hand-offs
- booking-to-install: the first plan, install verification and proof, the Renewal Validator seed.
- netbox-recovery: R15 pickup ticket; a recharge rescues (rescue intent + ticket close); `closeSecurityDeposit` on every
  plan creation (`InternetPlanProcessor.java:594`).
- earnings: Compensation credit on confirmation; TAS connection credit → DISBURSED; legacy earnings release; install
  payout ₹300 or ₹750.
- service: blocked-by-supply borders on service tasks.

## 6. Terminology conflicts
"renewal" for customer recharges (many identifiers); "recharge" for ISP renewals (identifiers, the CSP app's "ISP
Recharge" hub); "ticket"; "commission" / "incentive" for the per-ISP-renewal earning (no canonical term; "commission" is
banned as a word for Bonus); PAYG casing (canonical PayG); bare "entitlement"; CSP screens say "customer" (canonical:
CSPs have connections); "subscription" for autopay; **first ping**: the glossary says plan validity starts on first
ping, code starts it when the activation call runs and no first-ping logic was found; free install days have no term
("Welcome offer" is the first-recharge reward); two different grace periods (customer-java pickup grace vs Customer
Access's 1-day window).

## 7. Possible defects and unknowns (leads for the register; verify each)
1. Authorization is a no-op (`PermissionAspect.java:42-66`).
2. Gateway doesn't check access on `/es-recharge/**`: TAS `commission/release` has an empty guard and sends
   confirmation with a fresh random event id each call; Compensation dedupes only on event id → repeated payouts.
   `renewal/trigger` doesn't check the path CSP owns the candidate.
3. Renewal Validator accepts any CSP's ISP renewal claim with no proof or ownership check ("Authenticated caller +
   valid payload = confirmation", `RechargeValidationServiceImpl.java:90`) → a CSP can be credited for another's
   connection.
4. Renewal Validator uses the client-supplied window start as "now".
5. Customer recharges can be forged: any token holder can call `/customer-recharge/payment-confirmed`.
6. Renewal Validator sweep schedulers commented out; sweep endpoints public; nothing calls them or the expiry poll.
7. Customer Access grace check never re-runs (defers once; the validator emits once).
8. Duplicate recharges not caught: random event ids defeat dedupe; redelivery hits a unique constraint → 500;
   `isPaymentDuplicate` always false → a redelivered payment creates a second plan.
9. Autopay-sourced recharge messages refunded after mandate registration; unclear if the same debit also arrives by the
   autopay events.
10. The validator binds a recharge to whichever connection Connection Lifecycle lists first, in any state.
- **Unsettled:** which SQS queue is live; install confirmation can arrive before the access record exists (no-op);
  where `TRIGGER_BLOCK_ACCESS` lands; where `renewalFlowType` comes from; how install proof photos are uploaded; Hub
  team; inventory cites a `customer:backend` repo not in the snapshot.
