# Recharge to ISP Renewal · Issues register

**Status:** DRAFT · **As of:** 2026-10-14. Every known defect, for the implementation stage. Ids are kept for life
and never reused. Critical entries are the source of the workflow steps' design hazards (§6 of each step file); a
main file may cite any other issue by id with its severity, and never a withdrawn one. Code locations for each entry
are in `sources.md` under "Issues register".

Heading: id · title · severity · status · home workflow step (other steps it touches are in the body). Severity:
Critical (trust or permission gap, money paid wrongly or twice, corrupted record), High (flow breaks, stalls or
misleads), Medium (real defect, narrow reach or a workaround), Low (minor gap). Status: `confirmed` (both sides read
in code), `suspected` (one side read, or reasoned), `needs data` (only a count or frequency settles its reach) or
`withdrawn`.

Scope (owner ruling, 2026-10-09): the install verification's money and the Installation ISP Renewal Payout's release are earnings'
work (no folder); this register keeps the ISP renewal proof review, which the Wiom Ops team does, and defects whose
money is the ISP renewal payout. Defects in the Installation ISP Renewal Payout itself are noted where they share a cause.

Steps: 01 first plan at install · 02 customer recharge · 03 autopay · 04 recharge validated · 05 expiry, grace period and
lapse · 06 ISP renewal task · 07 CSP ISP renewal · 08 ISP renewal outcome.

## Critical

### ISS-RECHARGE-01 · The ISP renewal claim trusts the caller for the connection and the CSP · Critical · confirmed · step 07-csp-isp-renewal
- **Symptom:** Any caller with a CSP gateway login token can confirm an ISP renewal for any connection that is ACTIVE or PAUSED, and name any CSP as the one who did it.
- **Cause:** the CSP gateway forwards the claim with only a check that a bearer header exists. The Renewal Validator's own comment reads "Authenticated caller + valid payload = confirmation. No additional check." It stores the CSP named in the body and never compares it with the token or with the CSP that holds the connection. The named-permission check is a no-op (ISS-RECHARGE-09).
- **Effect:** Compensation OS credits the ISP renewal payout to the CSP named in the body. Connection Lifecycle OS resumes a paused connection or extends the stored window. Customer Access Entitlement OS resolves the supply obligation, so the real CSP's ISP renewal task closes as if done.
- **Risk to a solution:** must not treat a confirmed ISP renewal as proof that the CSP holding the connection renewed the ISP plan. Any new money or state built on the confirmation needs an ownership check against the connection's CSP.

### ISS-RECHARGE-02 · The claim sets its own window and its own "now" · Critical · confirmed · step 07-csp-isp-renewal
- **Symptom:** The Renewal Validator takes the claim's window start as the current time and the claim's window end as the new window end.
- **Cause:** `processRechargeConfirmation` sets `now = request.windowStart()`. The guard against a second window compares existing windows with that client value. The window end is taken as sent, or set to start plus 29 days.
- **Effect:** a claimant can write any window end (months ahead hides a lapse; Connection Lifecycle OS keeps the latest end, so a later real expiry is discarded as stale). Choosing a window start after the current window's end, with a new reference, passes the guard, so the same connection can be confirmed again and paid again inside one cycle.
- **Risk to a solution:** must not read the stored window as the ISP plan's real validity, or rely on the active-window guard to stop repeat payouts.

### ISS-RECHARGE-03 · TAS's older release route pays an ISP renewal payout on every call · Critical · confirmed · step 07-csp-isp-renewal
- **Symptom:** A call to the CSP gateway's older release route confirms ISP renewals straight to Connection Lifecycle OS and Compensation OS, skipping the Renewal Validator.
- **Cause:** the CSP gateway's token check runs only for its declarative routes, not its own controllers; its web filter rejects only a token that fails to parse, and the older ISP renewal controllers check only that a bearer header exists. So any valid token of any CSP reaches them. TAS's release asks the legacy ISP integration service to release, then posts an ISP renewal confirmation for each line to both services with a fresh random event id, a fixed 30-day period and the Renewal Validator written as the source. It checks no ISP renewal task, no owner and no duplicate. Connection Lifecycle OS and Compensation OS trust the source field and dedupe only on event id.
- **Effect:** each call credits a new ISP renewal payout per line and can resume a paused connection. The current CSP app does not call this route, but nothing blocks it.
- **Risk to a solution:** must not extend this route or the "source" field check. Any confirmation path must dedupe on the ISP renewal itself, not on a caller-made event id.

### ISS-RECHARGE-04 · Anyone with a gateway token can create a customer recharge on the CSP platform · Critical · confirmed · step 04-recharge-validated
- **Symptom:** A payment-confirmed message for any customer, with any amount and any customer entitlement dates, is accepted.
- **Cause:** the CSP gateway's customer-recharge route checks only for a bearer header and forwards the caller's token. Customer Recharge Validator permits all requests, its permission check is a no-op, and it never checks the payment reference against a payment system.
- **Effect:** Customer Access Entitlement OS enables access, rescues a connection pending deactivation (which cancels a pickup and restores the Netbox), and, through the refreshed customer entitlement, can open a supply obligation and an ISP renewal task for the CSP.
- **Risk to a solution:** must not treat Customer access: CAEO_STATE_ENABLED or a recharge confirmed on the CSP platform as proof of a paid recharge.

### ISS-RECHARGE-05 · The ISP renewal task list, with customer names and phone numbers, is open to any token holder · Critical · confirmed · step 06-isp-renewal-task
- **Symptom:** The CSP gateway serves any CSP's open ISP renewal tasks for a CSP id in the path.
- **Cause:** the CSP gateway's controllers for both ISP renewal paths check only for a bearer header (its token check does not run for them) and forward the path CSP id; TAS reads the path CSP id and its permission check is a no-op. TAS's internal ISP renewal query route also accepts a shared secret whose code default is committed in the service's config.
- **Effect:** customer names, phone numbers, Netbox identifiers and connection identifiers of any CSP can be read.
- **Risk to a solution:** must not add more customer data to the ISP renewal task feed, or expose it on a new interface, before the route checks the caller's CSP.

### ISS-RECHARGE-06 · Automation can run any ISP renewal task on any CSP's saved ISP portal · Critical · confirmed · step 07-csp-isp-renewal
- **Symptom:** The automation trigger accepts a task id and a portal id from the caller.
- **Cause:** TAS does not check that the task belongs to the CSP in the path. Recharge automation resolves the ISP portal login by portal id alone, never checking that the portal belongs to the task's CSP, and links the connection to that portal when it has no portal yet.
- **Effect:** one CSP's request can spend another CSP's ISP portal wallet balance on a connection it does not hold, and, on a connection's first run, the wrong portal stays linked to it.
- **Risk to a solution:** must not widen automation (more portals, auto-trigger, bulk runs) until the portal and the task are both checked against the caller's CSP.

### ISS-RECHARGE-07 · The manual ISP renewal claim pays on the CSP's word · Critical · confirmed · step 07-csp-isp-renewal
- **Symptom:** The CSP selects connections, answers "Did you recharge N connections?" and the ISP renewal payout is credited.
- **Cause:** the manual claim sends no proof (no photo, no portal transaction, no ISP plan expiry). The Renewal Validator's third gate is empty. Only the install's first ISP renewal needs photo proof and a review.
- **Effect:** Wiom pays for ISP renewals that may not have happened, and the connection's stored window moves forward while the ISP plan may have lapsed; a later supply loss shows up only as customer service tasks.
- **Risk to a solution:** must not use the count of confirmed ISP renewals as a measure of real ISP plan cover, or pay a bonus on it, without a proof step.

### ISS-RECHARGE-08 · An open internal route can force any customer access record into blocked by supply · Critical · confirmed · step 08-isp-renewal-outcome
- **Symptom:** Customer Access Entitlement OS's bulk obligation route moves records, closed ones included, to CAEO_STATE_BLOCKED_BY_SUPPLY and opens reactive supply obligations.
- **Cause:** the route checks only the no-op named permission; it skips the state machine, writes no prior state and emits no access-state change.
- **Effect:** corrupted access records, and ISP renewal tasks raised for connections that ended.
- **Risk to a solution:** must not reuse this route for any migration or correction; a correction tool needs the state machine and a real caller check.

### ISS-RECHARGE-09 · Named permission checks pass any token on every CSP platform service in this workflow · Critical · confirmed · step 04-recharge-validated
- **Also steps:** 06-isp-renewal-task, 07-csp-isp-renewal, 08-isp-renewal-outcome.
- **Symptom:** Routes in TAS, Customer Recharge Validator, Customer Access Entitlement OS, Connection Lifecycle OS, the Renewal Validator and Compensation OS accept any bearer token whose payload parses.
- **Cause:** the shared permission check has its Permit.io call removed in code and never verifies the token's signature; the services' own security settings permit all requests. Connection Lifecycle OS's only check on an ISP renewal confirmation or expiry is a caller-supplied source field. The Renewal Validator's sweep routes, its bulk window import and Customer Recharge Validator's expiry poll need no token at all; the CSP gateway also exposes the two sweeps and the expiry poll to the internet with no token, calling them with its own service token.
- **Effect:** any caller inside the network can pause or resume connections, write ISP renewal windows, and confirm or expire customer entitlements; anyone on the internet can fire the sweeps and the expiry poll through the CSP gateway.
- **Risk to a solution:** must not count a named permission as access control. The CSP gateway's token parse is the only identity step, and ISS-RECHARGE-01 and ISS-RECHARGE-03 show it does not bind the caller to the CSP.

### ISS-RECHARGE-33 · The customer backend checks no caller on plan, mandate and timeline routes · Critical · confirmed · step 01-first-plan-at-install
- **Also steps:** 02-customer-recharge, 03-autopay.
- **Symptom:** Routes that create a first plan for any amount, create a free reward plan, write any mandate status, or fire a scheduled timeline event accept any request.
- **Cause:** the customer backend has no request authentication; its token check is never called. Its base config also commits credentials as code defaults (a booking service key, a CSP lifecycle token).
- **Effect:** anyone who can reach the service can give a customer days of internet, mark a mandate active or revoked, or fire a lapse check early (which starts a pickup).
- **Risk to a solution:** must not add money or plan-granting routes to the customer backend, or call its existing ones from a new interface, without a caller check.

### ISS-RECHARGE-34 · One payment can create two plans · Critical · confirmed · step 02-customer-recharge
- **Also steps:** 03-autopay.
- **Symptom:** A redelivered or doubly published recharge message creates a second plan; at install it also sends a second legacy first-recharge release.
- **Cause:** the duplicate-payment check always answers "not a duplicate"; every plan save inserts a new row keyed by the current time, so a redelivered message makes a second plan; the code also has two intake paths for the same message key (a message-topic consumer and a queue listener), so a payment sent to both makes two plans. An autopay debit whose source text contains "wg" is treated as an online payment, not refunded as autopay.
- **Effect:** unpaid extra days for the customer, extra legacy ISP renewal tasks for the CSP, and a possible second legacy payout release.
- **Risk to a solution:** must not add more consumers of the recharge message, or replay it, until plan creation dedupes on the payment.

### ISS-RECHARGE-35 · A reward plan on a lapsed account counts as a first recharge · Critical · suspected · step 02-customer-recharge
- **Status note:** The legacy incentive service, which receives the release, is not in the snapshot.
- **Symptom:** Redeeming a reward on a lapsed account sends the legacy first-recharge release with nothing paid.
- **Cause:** the reward-plan route never sets the first-recharge time, so it defaults to now, and the plan also starts now; the customer backend reads equal dates as a first recharge.
- **Effect:** the legacy earnings release pays (or tries to pay) the CSP an install-type amount for a free plan.
- **Risk to a solution:** must not use the first-recharge flag to drive money until it is set from the real install.

### ISS-RECHARGE-48 · Each payout credit forgives the CSP's correction debt and still pays in full · Critical · confirmed · step 01-first-plan-at-install
- **Also steps:** 08-isp-renewal-outcome.
- **Symptom:** A CSP with a negative correction balance receives the full Installation ISP Renewal Payout or ISP renewal payout, and the debt shrinks by the same amount.
- **Cause:** Compensation OS works out a net amount (base less the debt it covers) and moves the correction balance up by that deduction, but writes the ledger credit and the payout-credit event with the full base amount; the net amount is never used.
- **Effect:** money paid wrongly twice over: the debt is cleared without being collected, and the full payout lands. Corrections meant to claw back wrong payouts (ISS-RECHARGE-01, ISS-RECHARGE-02, ISS-RECHARGE-07) are silently forgiven by the CSP's next confirmation. The Installation ISP Renewal Payout runs through the same handler (earnings' money). The old booking id ISS-BOOKING-16 is retired into this one; address-to-install cites ISS-RECHARGE-48.
- **Risk to a solution:** must not rely on correction balances to recover wrong ISP renewal or Installation ISP Renewal Payouts, or route more money through confirmations, until the credit uses the net amount.

### ISS-RECHARGE-12 · Customer access starts blocked with no entitlement, because the first plan's confirmation arrives before the record exists · Critical · confirmed · step 01-first-plan-at-install
- **Status note:** The ordering is read in code; what the block does to the customer's internet is UNKNOWN (ISS-RECHARGE-17 (High)).
- **Symptom:** A newly installed customer with a free or paid first plan reads CAEO_STATE_BLOCKED with no customer entitlement end.
- **Cause:** the first plan is activated at the install's speed-test step; the customer backend publishes *recharge paid*, the bridge service forwards it and Customer Recharge Validator sends *recharge confirmed* for the customer's newest connection whatever its state. Customer Access Entitlement OS drops it when no record exists, and creates the record only at the first connection activation, after the task completion handshake, as CAEO_STATE_BLOCKED with no customer entitlement.
- **Effect:** a corrupted record: Customer access contradicts the customer's plan until a later paid recharge. No proactive supply obligation can open (it needs a customer entitlement end after the window end) and no reactive one on a pause, so the CSP gets no ISP renewal task for a paying customer. The old booking id ISS-BOOKING-54 is retired into this one; address-to-install cites ISS-RECHARGE-12, and the ordering sits at the hand-off from it.
- **Risk to a solution:** must not rely on the first plan opening Customer access, or on CAEO_STATE_BLOCKED meaning the customer has no entitlement.

### ISS-RECHARGE-54 · A portal run that renewed nothing is recorded as a success and paid · Critical · confirmed · step 07-csp-isp-renewal
- **Symptom:** On a CSP's saved ISP portal whose address matches no known portal family, the run reports success, the app offers "Collect your share", and the collect confirms an ISP renewal and pays the ISP renewal payout although no ISP plan was renewed.
- **Cause:** recharge automation tries each known portal family in turn; if every family fails, or the discovery throws, it records the run as SUCCESS with the sub-status "renewal skipped due to error", which its own comments describe as a bypass in which the partner still gets commission. TAS maps any success to the payout claim's SUCCESS. The portal mapping is saved only on a real renewal, so the same portal bypasses on every run.
- **Effect:** money paid for ISP renewals nobody did, and a recorded window that keeps the connection ACTIVE with no ISP plan behind it (a corrupted record). Finance cannot tell these payouts from real ones.
- **Risk to a solution:** must not treat Portal run: SUCCESS or the payout claim's SUCCESS as proof that the ISP plan was renewed, and must not add automatic retries or auto-collect on top of today's run outcome.

### ISS-RECHARGE-63 · Anyone who reaches recharge automation can accept an ISP renewal proof or switch a CSP's proof off · Critical · confirmed · step 01-first-plan-at-install
- **Symptom:** The proof review routes (confirm, fault, pass, admin approve, admin reject) and the verification list routes accept any request that carries a parseable bearer token; Wiom Hub's Enable CSPs switch has no permission gate.
- **Cause:** the shared permission check is a no-op (ISS-RECHARGE-09) and recharge automation's security permits all requests; its dispatcher token filter guards only the review routes and is skipped when the token is empty, which is its code default. The reviewer recorded on a decision is the email inside an unsigned user-token header. Wiom Hub calls the service from the browser. The CSP gateway's proof upload proxy checks only that a bearer header exists, so any CSP's token can send photos for any install task.
- **Effect:** a caller can accept a proof (Proof review: PENDING → ACCEPTED, Install verification: PENDING → VERIFIED), which opens the first ISP renewal window and makes Compensation OS credit the Installation ISP Renewal Payout; or switch a CSP off the verification list, so its next installs skip proof and are paid at once. Decision records can name anyone.
- **Risk to a solution:** must not treat Install verification: VERIFIED or a recorded reviewer as proof that the Wiom Ops team checked the photos; any new proof step (for later ISP renewals too) needs a real caller and reviewer check.

### ISS-RECHARGE-67 · One payout credit marks every task of the connection as paid · Critical · confirmed · step 07-csp-isp-renewal
- **Also steps:** 08-isp-renewal-outcome.
- **Symptom:** ISP renewal tasks nobody claimed read ISP renewal payout claim: DISBURSED; a newly opened task can read DISBURSED before any work.
- **Cause:** Compensation OS sends *payout credit issued* for every *ISP renewal confirmed* it credits, with the connection, the CSP and the claim's reference. TAS ignores the reference and the CSP: it marks every open task of the connection DISBURSED, or, when none is open, every resolved one (only already-DISBURSED tasks are skipped). The credit and the obligation's resolve race; a reactive task opened by a re-pause (ISS-RECHARGE-51) before the credit lands is marked too.
- **Effect:** a corrupted record. Earlier tasks resolved as customer expired, or claimed by another CSP of the same connection, read paid; Wiom Hub's history panel and the CSP pending tab ("Marked — Payout in Process") show them so; an open task marked DISBURSED can no longer start a portal run (TAS's trigger skips it), though the CSP app's automation list still offers it.
- **Risk to a solution:** must not read DISBURSED as "this task was paid"; read Compensation OS's credit by its claim reference.

### ISS-RECHARGE-13 · A recharge is applied to the customer's newest connection, in any state · Critical · confirmed · step 04-recharge-validated
- **Symptom:** A customer with an older live connection and a newer booked or ended one loses the recharge on the CSP platform.
- **Cause:** Customer Recharge Validator takes the first connection Connection Lifecycle OS lists for the customer (newest first) and never reads its state; it still answers accepted.
- **Effect:** a corrupted record, as in ISS-RECHARGE-12: Customer Access Entitlement OS ignores the recharge (no record, or CLOSED) or applies it to the wrong connection, so the live connection's access record contradicts the customer's plan, no supply obligation opens for a paying customer, and a pending deactivation on the live connection is not rescued.
- **Risk to a solution:** must not key new recharge logic on "the customer's connection" without choosing the live one.

### ISS-RECHARGE-39 · The day-15 lapse check is recorded as the customer's own request · Critical · step 05-expiry-grace-period-lapse · withdrawn (cross-folder fix 2026-10-15: one defect with netbox-recovery's ISS-NBREC-81 (Critical), its home)
- **Status:** withdrawn as a second register entry. The cause lives in netbox-recovery's step 1: Connection Lifecycle OS's customer-keyed deactivation start stores the customer-request reason for every start whatever the sender sends, and the rescue and staff-cancel gates that trust it are netbox-recovery's. This folder cites ISS-NBREC-81 (Critical) where the lapse check sends the request (step 5 §6). Code: `customer-java/src/main/java/com/wiom/service/impl/RouterPickupService.java:160-170` (reason sent); `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle/application/impl/InboundEventProcessingServiceImpl.java:756-785` (customer-keyed start hard-codes the reason), rescue gate `ConnectionRescueServiceImpl.java:52`.
- **Symptom:** Connection Lifecycle OS stores a lapse as a customer deactivation request from the customer app.
- **Cause:** the customer backend sends that reason and source for every lapse; a recharge in the customer backend never cancels the deactivation, so a rescue depends on the CSP platform chain.
- **Effect:** a corrupted record the gates trust: Connection Lifecycle OS stores the reason as a customer request (it also hard-codes that reason itself), so nonpayment passes the rescue and staff-cancel gates with no time limit and reads as a customer leaving; any recharge-chain loss (ISS-RECHARGE-13, ISS-RECHARGE-21) leaves a pickup running for a paying customer. netbox-recovery records the same defect as ISS-NBREC-81 (Critical); the fix needs both services.
- **Risk to a solution:** must not widen rescue rules on the stored reason.

### ISS-RECHARGE-69 · A plan refund can refund the booking payment a booking cancel already refunded · Critical · confirmed · step 02-customer-recharge
- **Status note:** What the legacy payment service does with a second refund of one transaction is UNKNOWN.
- **Symptom:** For grouped bookings, the Wiom CX team's refund of the first plan refunds part or all of the booking payment.
- **Cause:** the booking service activates the first plan with the booking's payment transaction (nothing paid on the plan), so the plan rows carry that transaction. A plan refund for the active plan (the customer search page's "Customer Refund") or by that transaction looks up its paid amount from the payment record (the booking payment), works out a share, and sends a refund message on that transaction. Its duplicate check reads only the plan refund table, never the booking service's refunds. Plan & Billing hides the refund button on the oldest bill row, which it treats as the booking; the search page has no such guard.
- **Effect:** money paid twice: a booking cancel (booking-fee-to-address, ISS-BOOKING-22) and a plan refund can both refund the booking transaction; the plan refund also prices the first plan's days from the booking payment.
- **Risk to a solution:** a plan-refund or dispute design must not refund a transaction it does not own; it must check the booking service's refunds and refund only what the plan was paid.

## High

### ISS-RECHARGE-57 · Wiom Hub's ISP renewal history shows planned dates as done ISP renewals · High · confirmed · step 06-isp-renewal-task
- **Also steps:** 07-csp-isp-renewal, 08-isp-renewal-outcome.
- **Status note:** Rated High by owner ruling OQ-R9 (2026-10-10).
- **Symptom:** The customer detail's Plan & Billing tab lists the connection's ISP renewal tasks as "ISP Recharge History", with an "ISP Recharge Date", an "ISP Expiry Date", a "Customer Recharge Time" and a "Status" on every row.
- **Cause:** the page reads TAS's task list and labels the task's creation time as the customer's recharge time, the claim window TAS fixed at creation as the ISP renewal and expiry dates, and the payout claim field as the status. The task's own state and reason are not shown. The claim window exists whether or not the CSP renewed or claimed; the payout claim field reads DISBURSED after any credit on the connection, including on tasks nobody claimed (ISS-RECHARGE-67); SUCCESS can be the automation bypass that renewed nothing (ISS-RECHARGE-54).
- **Effect:** every row looks like proof that the CSP renewed the ISP plan on those dates. A Wiom team settling a refund or a CSP deduction on it decides money on a record that proves nothing.
- **Risk to a solution:** must not use this panel as evidence of an ISP renewal; any timeline or dispute design must replace or relabel it, not sit beside it; settle disputes on the confirmation records and network diagnostics usage.

### ISS-RECHARGE-44 · A refunded recharge keeps its days on both sides · High · confirmed · step 02-customer-recharge
- **Also steps:** 04-recharge-validated.
- **Status note:** Rated High by owner ruling OQ-R10 (2026-10-10).
- **Symptom:** A recharge the Wiom CX team refunds keeps its plan rows, its lapse clock and its customer entitlement.
- **Cause:** approval sends one refund message to the legacy payment service and changes no plan row; the refund-started reply it asks for has no handler in the customer backend; Customer Recharge Validator's payment-reversed route has no caller.
- **Effect:** the customer gets the money back and keeps the refunded days, and the CSP platform keeps asking the CSP for, and paying, ISP renewals on those days.
- **Risk to a solution:** must not assume a refund ends the plan or unwinds the CSP side; a refund design must end or shorten the plan and tell the CSP platform.

### ISS-RECHARGE-68 · A portal run that finds the ISP plan already long enough unlocks a payout · Low · step 07-csp-isp-renewal · withdrawn (owner 2026-10-10: not a defect; the ISP renewal payout is paid per window covered)
- **Status:** withdrawn by owner ruling OQ-R8 (2026-10-10).
- **Ruling:** the ISP renewal payout is per window covered, so a window the CSP's existing ISP plan already covers is paid. Stated as a business rule in step 7.

### ISS-RECHARGE-65 · An approved refund can be marked initiated when nothing was sent · High · confirmed · step 02-customer-recharge
- **Symptom:** A refund request reads approved and initiated, but the money never moves and the row never reaches success.
- **Cause:** approval sends one message to the legacy payment service's queue and saves Recharge refund request: APPROVED and Recharge refund payout: INITIATED whether or not the send succeeded (the send returns nothing on failure and the code does not check it). The status sync only reads the payment record, so the row stays INITIATED.
- **Effect:** the Wiom CX team and the customer are told the refund is on its way; nobody is alerted; the customer is not refunded.
- **Risk to a solution:** must not read Recharge refund payout: INITIATED as "sent to the payment service"; a refund dispute design needs the send result.

### ISS-RECHARGE-10 · The ISP renewal window sweeps do not run by themselves · High · confirmed · step 06-isp-renewal-task
- **Also steps:** 08-isp-renewal-outcome.
- **Symptom:** No window-approaching or window-expired signal is sent unless something outside the readable code calls the sweep routes.
- **Cause:** the Renewal Validator's scheduler class is removed in code (fully commented out). The sweeps run only through public routes on the Renewal Validator and the CSP gateway; no caller is in the snapshot.
- **Effect:** nothing in the code read calls the sweeps, so Customer Access Entitlement OS opens no proactive supply obligation, TAS creates no proactive ISP renewal task, and Connection Lifecycle OS never pauses a connection for a missed ISP renewal. The only automatic path left is the "blind window" re-check when a customer recharges after a window ended.
- **Risk to a solution:** a design that relies on the ISP renewal clock must not assume the sweeps run: the code read has no scheduler and no caller for them.

### ISS-RECHARGE-11 · A lapsed customer is never blocked on the CSP platform · High · confirmed · step 05-expiry-grace-period-lapse
- **Symptom:** Customer access stays CAEO_STATE_ENABLED after the customer entitlement ends, unless something calls the expiry poll.
- **Cause:** Customer Recharge Validator's expiry poll has no scheduler and no caller in the code read; its check-interval setting has no reader. When something calls it, the poll marks each due expiry row as sent and emits *customer entitlement expired* once. Customer Access Entitlement OS then checks whether the customer entitlement end plus the access cut-off delay has passed; if not, it returns, and nothing re-sends the expiry. The delay's `code default` is 86400 bound to a duration with no unit, which the code reads as 86,400 milliseconds, 86 seconds (not the day it is meant as); the source literal is zero (builder notes). So a poll that runs within 86 seconds of the end leaves Customer access at CAEO_STATE_ENABLED for good.
- **Effect:** while Customer access reads CAEO_STATE_ENABLED, a proactive supply obligation for a customer who stopped paying stays open, so TAS asks the CSP to renew the ISP plan of a lapsed customer.
- **Risk to a solution:** must not use Customer access to decide whether the customer is paid up; the customer backend's plan dates are the only reliable source today.

### ISS-RECHARGE-14 · The ISP renewal proof review has no end, and both apps promise one · High · confirmed · step 01-first-plan-at-install
- **Symptom:** For a CSP on the verification list, the first ISP renewal window waits for a Wiom Ops team decision with no limit. The CSP app says "Proof is being verified · Result within 48 hours"; Wiom Hub's review page says the payout "releases unverified" when a 48-hour ceiling elapses, with no value where its countdown would be.
- **Cause:** recharge automation writes no deadline on the verification (the window-end field is always empty), the 48-hour release route is commented out and its scheduler is never called, and automatic approval is off by code default. Wiom Hub's 48-hour text and bar are its own. Nothing writes the full or reduced scrutiny values, so Wiom Hub treats every proof as full scrutiny and never shows "Pass to Admin"; the admin approve and reject routes have no Wiom Hub page.
- **Effect:** until the Wiom Ops team acts, the Renewal Validator has no window for the connection, so no ISP renewal clock runs and no ISP renewal task can be raised; the Installation ISP Renewal Payout that rides on the same confirmation waits too (earnings). Nothing ages or alerts on waiting proofs, and a proof faulted back to the CSP waits on the CSP with no limit.
- **Risk to a solution:** must account for proofs that sit in review, and must not build on the 48-hour promise or the scrutiny split.

### ISS-RECHARGE-15 · TAS never closes an ISP renewal task when the connection ends, the CSP exits or the connection moves · High · confirmed · step 06-isp-renewal-task
- **Also steps:** 08-isp-renewal-outcome.
- **Symptom:** Open ISP renewal tasks stay ACTION_REQUIRED after a deactivation, an exit or a reassignment.
- **Cause:** TAS's ISP renewal handlers for deactivation, exit, reassignment, enforcement and activation are subscribed only in a config block that no code registers with the routing registry; only supply needed, supply resolved and payout credit reach TAS's ISP renewal handlers. Customer Access Entitlement OS leaves an open obligation open when the record closes.
- **Effect:** stale cards on the CSP's home feed that never archive; a claim on such a task fails at the Renewal Validator (the connection is not ACTIVE or PAUSED) and the CSP sees "Could not release commission".
- **Risk to a solution:** must not count open ISP renewal tasks as live work.

### ISS-RECHARGE-16 · A successful portal run does not confirm the ISP renewal · High · confirmed · step 07-csp-isp-renewal
- **Symptom:** The ISP plan is renewed on the portal, but the window is not extended until the CSP taps "collect" in the app.
- **Cause:** recharge automation reports the result to TAS only; TAS records it on the task and confirms nothing. Only the CSP app's collect action sends the claim to the Renewal Validator.
- **Effect:** until someone collects, the window is not extended: the connection pauses at window end and the task stays open. The collect stays offered on the open task's row, but the list draws an uncollected success like a collected one, so a CSP who left the screen is not told. The automation flow has no manual claim list in the CSP app (the claim route itself takes any caller).
- **Risk to a solution:** must account for portal successes with no claim.

### ISS-RECHARGE-17 · Nothing acts on Customer access to cut or restore internet · High · confirmed · step 05-expiry-grace-period-lapse
- **Also steps:** 08-isp-renewal-outcome.
- **Symptom:** Customer Access Entitlement OS emits block-access and enable-access signals that no service subscribes to.
- **Cause:** the two signals are not in the service's producer list and no subscriber exists in any repo read; the publisher logs and skips them.
- **Effect:** the access state is a record, not a switch. What actually stops a lapsed customer's internet is outside these repos (UNKNOWN).
- **Risk to a solution:** must not assume a change of Customer access changes what the customer gets.

### ISS-RECHARGE-18 · The customer app shows success before the server confirms, and failure while payment may still land · High · confirmed · step 02-customer-recharge
- **Symptom:** The app shows success three seconds after the payment kit reports charged, without asking the server; it shows failure after a 30-second processing wait or a 5-minute pending timer, or when the kit returns incomplete.
- **Cause:** the processing, pending and payment-kit screens decide on their own timers; "retry payment" creates a new transaction. The success screen's return to chat reloads the status, which can still read the grace status if the plan is not made yet.
- **Effect:** a customer told "failed" can pay again and receive two plans; a customer told "success" may have no plan. The banner can still say net inactive right after paying.
- **Risk to a solution:** must not take the app's outcome screens as the recharge outcome.

### ISS-RECHARGE-19 · Stopping autopay can report success when nothing stopped · High · confirmed · step 03-autopay
- **Symptom:** The app says autopay stopped; the mandate keeps debiting.
- **Cause:** the customer backend answers a failed cancel-schedule with a success code and a failure body; the app ignores the body and flips its own revoked flag. The restart call has no matching route in the customer backend.
- **Effect:** debits the customer did not expect; restart fails.
- **Risk to a solution:** must not read the app's autopay screen as the mandate's state.

### ISS-RECHARGE-20 · The customer app offers recharge after the Netbox is collected and no refund address exists · High · confirmed · step 05-expiry-grace-period-lapse
- **Symptom:** With the customer security deposit order released but no UPI ID, the server status reads "refund order created"; the app shows net inactive with a recharge button and honours the plan-page link.
- **Cause:** the app maps that status to the same banner as the grace status; the customer backend's own comment says the status means "refund but not recharge". Raw order statuses fall through to "Live".
- **Effect:** a customer can pay for a plan on a connection with no Netbox.
- **Risk to a solution:** must not reuse the app's status mapping for new lapse states.

### ISS-RECHARGE-36 · A recharge that fails in the customer backend is lost without trace · High · confirmed · step 02-customer-recharge
- **Symptom:** The customer paid; no plan exists; nobody is told.
- **Cause:** the recharge handler catches the error and returns nothing; both consumers acknowledge every message; no retry, no dead-letter queue.
- **Effect:** the paid customer lapses and can be sent to the day-15 lapse check. Payment history still shows a projected bill period for such a payment for 15 days, and when plan processing returns without a plan (plan not found) the payment-success message with a new end still goes out, so neither is evidence that days were added.
- **Risk to a solution:** must not assume a captured payment has a plan.

### ISS-RECHARGE-37 · Install activation can report success with no plan · High · confirmed · step 01-first-plan-at-install
- **Symptom:** The booking is marked configured and the first-plan days message is sent, but no first plan exists or the dates are stale.
- **Cause:** when the user lookup fails or the plan is not found, the customer backend returns the first of an empty or older list as the created plan. Grouped bookings with no plan id fail activation because the booking service clears the location the customer backend then needs; the error is swallowed.
- **Effect:** a new customer with no customer entitlement from day one.
- **Risk to a solution:** must not treat the booking's configured status as proof of a first plan.

### ISS-RECHARGE-38 · The stored customer status never returns to PAID after a recharge · High · confirmed · step 02-customer-recharge
- **Also steps:** 05-expiry-grace-period-lapse.
- **Symptom:** After paying, the stored status still reads DUE_ON, OVERDUE or OVERDUE_INTEREST.
- **Cause:** the activation code builds a PAID value but never saves it; the reminder chain writes only the downgrades.
- **Effect:** any reader of the stored field (the customer state view, Wiom Hub) sees a paying customer as overdue.
- **Risk to a solution:** must not read Customer status for payment standing; compute it from plan dates.

### ISS-RECHARGE-49 · Exit and enforcement never stop new ISP renewal tasks · High · confirmed · step 06-isp-renewal-task
- **Symptom:** A CSP that started exit, or is suspended or terminated by enforcement, still gets new ISP renewal tasks.
- **Cause:** TAS's ISP renewal handlers fill the allocation cache and its suppression flag only from allocation, reassignment, enforcement and exit events subscribed in the unregistered config block (ISS-RECHARGE-15); the registered exit and enforcement subscriptions go to the install handlers, which do not touch this cache. So the cache is empty, the CSP is always the one on the event, and the suppression check always passes.
- **Effect:** exiting and suspended CSPs are asked for ISP renewals, and can claim and be paid for them.
- **Risk to a solution:** must not rely on exit or enforcement to stop ISP renewal asks or payouts.

### ISS-RECHARGE-50 · A reactive supply obligation never dissolves when the customer lapses · High · confirmed · step 05-expiry-grace-period-lapse
- **Also steps:** 08-isp-renewal-outcome.
- **Symptom:** For a paused connection, the ISP renewal task stays open after the customer's days end.
- **Cause:** Customer Access Entitlement OS's customer-expiry handler acts only on CAEO_STATE_ENABLED; a reactive obligation always sits beside CAEO_STATE_BLOCKED_BY_SUPPLY. A deactivation also leaves it open.
- **Effect:** the CSP is asked, forever or until it claims, to renew the ISP plan for a customer who stopped paying; a claim is paid, and only then does the resume dissolve the obligation as customer expired.
- **Risk to a solution:** must not read "the customer stopped paying" as "the CSP is no longer asked" on the reactive path.

### ISS-RECHARGE-51 · A late claim writes a window already over, so the connection pauses again · High · suspected · step 07-csp-isp-renewal
- **Also steps:** 08-isp-renewal-outcome.
- **Status note:** Reasoned from code: the re-pause needs the expired sweep, which nothing in the code read calls (ISS-RECHARGE-10 (High)).
- **Symptom:** A connection resumed by a late ISP renewal claim is paused again at the next expired sweep run, and a new task follows.
- **Cause:** TAS fixes the claim window when the task is created: from the old window end for a proactive task, from the task's creation time for a reactive one (no window end on the event). The claim sends that window back and the Renewal Validator takes its start as "now". A claim after the window's end writes a past window; Connection Lifecycle OS resumes and stores it; the next time something calls the expired sweep (no caller in the code read, ISS-RECHARGE-10 (High)), the sweep finds the window not yet sent and pauses the connection again.
- **Effect:** short or already-ended windows; a second reactive task and a second payout on its claim.
- **Risk to a solution:** must not measure ISP plan cover by stored windows or pay per claim without fixing where the window starts.

### ISS-RECHARGE-55 · Most failed portal runs cannot be retried from the app, and the app says Wiom will finish them · High · confirmed · step 07-csp-isp-renewal
- **Symptom:** A CSP whose run failed with a login, account, portal-registration, multiple-records or missing-expiry reason sees "Recharge is not possible right now due to a technical issue · Please wait, once the issue is resolved, the recharge will be done and your earnings will be credited", with only an acknowledgement button.
- **Cause:** the app maps only customer not found, customer inactive on the portal, low wallet balance and plan choice needed to their own screens; every other reason lands on the technical-issue screen. Opening a FAILED row only shows the error again; "Change portal" returns to the same error; a new run starts only from the low-balance or no-plan ticks or the suspended retry. Nothing on the server retries a failed run, and the automation flow has no manual claim.
- **Effect:** the CSP waits for a fix that never comes, the window runs out, the connection pauses, and the ISP renewal payout is lost even if the CSP renews by hand. A wrong saved login can never be corrected from the app.
- **Risk to a solution:** must account for failed runs having no CSP path out; a Wiom-side retry on an unmapped portal turns into ISS-RECHARGE-54.

### ISS-RECHARGE-56 · The AutoPay screen shows "Active" and a payment date whether or not a debit will run · High · confirmed · step 03-autopay
- **Symptom:** A customer whose debit never runs (a plan shorter than 28 days, a notification that failed three times, a debit already in progress) sees "Autopay · Active" and "Automatic payment date: …".
- **Cause:** the app reads the customer backend's mandate copy; the date is the plan end less 12 hours or a stored next date, adjusted after failed attempts, not a scheduled debit. An EXPIRED mandate shows neither active nor stopped. After the customer stops autopay the app shows its own "cancel scheduled" state with a restart button that has no route.
- **Effect:** the customer does not recharge by hand and lapses, untold.
- **Risk to a solution:** must not take the AutoPay display as the debit's truth; feed it from the debit outcome and the gateway's state.

### ISS-RECHARGE-29 · The customer backend's grace status never ends, and is also its answer when no plan is found or on any error · High · confirmed · step 05-expiry-grace-period-lapse
- **Also steps:** 02-customer-recharge.
- **Status note:** Logged by owner ruling TP-Q2 (2026-10-14).
- **Symptom:** From the day after the plan end, the server status the customer app reads is the grace status, and it stays so past the grace period's end until the customer security deposit order changes or the Netbox is detached. The status is also the grace status when no plan is found for the Netbox, and on any error.
- **Cause:** the status route works out the grace period's end (the plan end plus the plan's pickup days, else 15 days, code default) and passes it to the attached-Netbox check, which never compares today with it: it answers live up to the plan end's day and grace on every day after. This holds while the deposit order is empty, closed, refund order created or picked with no UPI ID; any other order value is returned as it is, and a detached Netbox is answered from the order alone. The no-plan branch and the catch-all error handler both answer grace.
- **Effect:** the customer app shows "Net inactive" with a recharge button from the first day after expiry, with no countdown and no change when the grace period ends and the day-15 lapse check starts the Netbox recovery. A paying customer whose plan lookup fails, or whose status call errors, is shown "Net inactive" and offered a recharge it does not need. No reader can tell inside the grace period from after it, or either from an error.
- **Where the folder states it:** `01-actions.md` (Chat: read the status banner); step 5 §3 ("Status the customer sees"); the terminology file ("server status", and the clash of `GRACE` with `GRACE_WINDOW`).
- **Risk to a solution:** must not use this status to time lapse messages, to tell the customer the grace period has ended, or as evidence that a customer is unpaid; a grace-period countdown or lapse notice needs the plan end and the grace period's end, not this status.

## Medium

### ISS-RECHARGE-58 · At install the customer is told of a payment and first-recharge days for a plan the Technician calls free · Medium · confirmed · step 01-first-plan-at-install
- **Symptom:** A new customer gets a payment-success text for ₹0 and, in most booking groups, an activation message counting "first recharge days", while the Technician's brief says "N days of net starting now".
- **Cause:** the first plan runs the same plan processor as a paid recharge, which sends the payment-success text per plan slice; the booking service sends the first-recharge-days message for every grouped booking except the free-plan groups; for grouped bookings the first plan is the booking's plan, activated against the booking's payment.
- **Effect:** customers read the first plan as a paid recharge, and the three tellers disagree.
- **Risk to a solution:** decide which story is true per booking group before changing any one teller.

### ISS-RECHARGE-59 · Wiom Hub's CSP pending ISP renewal tab shows a "blocked payout" that is TAS's constant · Medium · confirmed · step 06-isp-renewal-task
- **Symptom:** The CSP detail's pending tab shows "Blocked Payout Amount (₹)" and an ageing per open ISP renewal task.
- **Cause:** the amount is TAS's fixed shown payout (₹300, code default), not anything Compensation OS holds; the "created" date and the ageing both come from the task's last attention time, not its creation; tasks for ended connections stay listed; the status reads "Marked — Payout in Process" whenever the payout claim field is CLAIMED (never written) or DISBURSED, which any credit on the connection can set (ISS-RECHARGE-67).
- **Effect:** the Wiom Ops team overstates what a CSP is owed and misreads how long work has waited.
- **Risk to a solution:** read payouts from Compensation OS, not from this tab.

### ISS-RECHARGE-60 · The coupons page says a coupon comes off the bill on its own; it usually does not · Medium · confirmed · step 02-customer-recharge
- **Symptom:** With a recharge offer live, "Use coupon" on My Coupons shows "Your coupon comes off the bill on its own · Just pick a recharge to use it" and opens the offer picker.
- **Cause:** on the offer picker, a plan with advertised extra internet days gets the offer bill, which has no coupon at all; any other plan gets the ordinary bill, where only the migration reward coupon applies itself (and only when it is the biggest); every other coupon waits for the customer to press apply. A coupon picked on My Coupons is not carried to the bill (ISS-RECHARGE-31).
- **Effect:** a customer who trusts the message pays full price, or cannot use the coupon on the plan with extra internet days.
- **Risk to a solution:** must not reuse the message; any coupon-and-offer design must say on the bill which one applies.

### ISS-RECHARGE-61 · A recharge offer that ends before the payment lands gives no extra internet days, and nothing tells the customer · Medium · confirmed · step 02-customer-recharge
- **Symptom:** The customer paid on the offer bill, which showed the extra internet days; no Reward is credited and no message says why.
- **Cause:** the customer offer service checks that the offer is live and inside its end time when the customer backend calls it after capture, not when the customer paid; on refusal the customer backend logs it and returns no days (its comment says the expired-offer message is "to be wired when template ready"). Wiom Hub can also end an offer while customers are on its bill.
- **Effect:** the paid plan arrives without the promised extra internet days, untold; the payment-success message still states the plan end without them.
- **Risk to a solution:** must not treat the offer bill as a commitment the server keeps; check the offer at transaction creation or honour it at capture.

### ISS-RECHARGE-62 · Wiom Hub describes a recharge offer's audience window backwards · Medium · confirmed · step 02-customer-recharge
- **Symptom:** Wiom Hub's offer form says recharge offers "target leads whose plan expires within this window, in days from now".
- **Cause:** the customer offer service counts days since the plan ended (now less the plan end) and shows the offer only when that count sits inside the window.
- **Effect:** an offer set up with positive values for customers about to expire reaches customers who already lapsed; reaching customers before their plan ends needs negative values, which the form allows but never explains. The Wiom Hub user cannot tell from the page.
- **Risk to a solution:** any win-back or pre-expiry offer design must fix the description or the count before relying on the audience window.

### ISS-RECHARGE-64 · Wiom Hub's refund preview is worked out from a different plan than the refund it raises · Medium · confirmed · step 02-customer-recharge
- **Symptom:** On Plan & Billing's refund-by-transaction form, the preview's days and amount can differ from the request that is saved; on success Wiom Hub says "Refund initiated successfully".
- **Cause:** the preview call sends only the Netbox network, so the customer backend previews the customer's active plan; the request is then computed from the chosen transaction's own plan rows (paid amount over that plan's days, inside its dates, no older than six months). Raising a request starts no refund: only approval sends one. The search page's "Customer Refund" button raises a request against the active plan instead.
- **Effect:** the Wiom CX team approves an amount it never saw, and reads a raised request as a started refund.
- **Risk to a solution:** a refund or dispute design must show the amount the request stores, and say which plan it refunds.

### ISS-RECHARGE-66 · Installation ISP renewal proof copy that misstates outcomes · Low · confirmed · step 01-first-plan-at-install
- **Symptom:** the CSP app shows a fault with the reason "Other" as "Photo is not clear", tells a CSP faulted for a short ISP renewal "you can still get ₹750" whatever the track's amount, shows ₹750 when no amount is stored, and says "₹X has been added to your wallet" when the proof is accepted. Wiom Hub's review page shows "Held pending verification" on every proof (the release marker is never written) and offers Confirm and Fault on a verification with no proof yet, which fail.
- **Cause:** the CSP app maps any unknown reason code to the unclear-photo reason and hard-codes ₹750; the credit is Compensation OS's, later and at its own rate; recharge automation never writes the released marker.
- **Effect:** the CSP and the Wiom Ops team read the wrong reason or amount.
- **Risk to a solution:** note it; take the reason and amount from the server.

### ISS-RECHARGE-70 · A refund can cover days already used, and Wiom Hub labels the refunded days as days used · Medium · confirmed · step 02-customer-recharge
- **Symptom:** The Wiom CX team can refund a plan's used days in full; the request page shows "Days Consumed" and "Days Remaining" as if they were usage.
- **Cause:** the customer backend accepts any range inside the plan's dates up to the whole plan (its cap from today is commented out); it stores the plan's days less the refunded days as consumed and the refunded days as remaining; neither dialog sets a minimum date.
- **Effect:** refunds for service already delivered, decided on numbers that read as usage; the refunded days stay live (ISS-RECHARGE-44).
- **Risk to a solution:** a refund rule must count days against today and must not show these fields as usage.

### ISS-RECHARGE-21 · A paid recharge can be lost between the customer backend and the CSP platform · Medium · confirmed · step 04-recharge-validated
- **Symptom:** The bridge service drops a recharge on any client error and retries a server error only a few times, with no dead-letter queue.
- **Cause:** a fresh random event id per delivery; client errors logged, not retried; Customer Access Entitlement OS rolls back when Connection Lifecycle OS is unreachable.
- **Effect:** the customer has a plan in the customer backend and no customer entitlement on the CSP platform.
- **Risk to a solution:** must not assume the two sides agree; nothing reconciles them.

### ISS-RECHARGE-22 · A supply obligation can be dissolved as "customer expired" after the CSP renewed · Medium · confirmed · step 08-isp-renewal-outcome
- **Symptom:** When a paused connection resumes on a confirmed ISP renewal but the customer entitlement has ended, the obligation closes as DISSOLVED.
- **Cause:** Customer Access Entitlement OS checks only the customer entitlement on activation.
- **Effect:** TAS closes the task with reason customer expired; whether the payout still stands follows the claim, not the task.
- **Risk to a solution:** must not read DISSOLVED as "the CSP did not renew".

### ISS-RECHARGE-23 · The payout claim field on the ISP renewal task does not track the manual claim · Medium · confirmed · step 07-csp-isp-renewal
- **Symptom:** ISP renewal payout claim: CLAIMED is never written; a claim reaches the field only as DISBURSED, through Compensation OS's credit, which TAS applies by connection (ISS-RECHARGE-67).
- **Cause:** the manual claim and the collect go to the Renewal Validator, never to TAS; no one records which task a claim was for.
- **Effect:** the app's "claimed" display and any report on this field are wrong.
- **Risk to a solution:** must not use this field as the record of who claimed or was paid.

### ISS-RECHARGE-24 · The CSP is told ₹300 whatever Compensation OS pays · Medium · confirmed · step 07-csp-isp-renewal
- **Symptom:** The app shows "You earned ₹300" from TAS's fixed amount.
- **Cause:** TAS's amount is its own code default; Compensation OS pays its base rate (no code default), or the pilot rate on installs.
- **Effect:** the CSP's expected and actual ISP renewal payout can differ, untold.
- **Risk to a solution:** show the amount Compensation OS will credit, not a constant.

### ISS-RECHARGE-25 · One failing connection fails the whole batch claim · Medium · confirmed · step 07-csp-isp-renewal
- **Symptom:** "Could not release commission" for all selected connections.
- **Cause:** the Renewal Validator processes the batch in one transaction and throws on the first failed guard.
- **Effect:** the CSP must find and drop the bad row by trial.
- **Risk to a solution:** per-connection results are needed for any bulk claim.

### ISS-RECHARGE-26 · ISP renewal task badges and inactivity flags never fire · Medium · confirmed · step 06-isp-renewal-task
- **Symptom:** ISP renewal task badge stays NORMAL.
- **Cause:** the code leaves the urgent and overdue timers as a to-do at task creation, so nothing schedules them.
- **Effect:** the only urgency the CSP sees is a two-working-hour countdown that moves nothing.
- **Risk to a solution:** timer-driven escalation needs the timers scheduled first.

### ISS-RECHARGE-27 · Bell items for ISP renewal work and customer recharges never arrive · Medium · confirmed · step 04-recharge-validated
- **Also steps:** 06-isp-renewal-task.
- **Symptom:** The Unified Attention Framework (UAF) has seeded bell items for "Recharge needed" and "Customer recharge confirmed" but receives neither.
- **Cause:** it registers the event names in a different spelling from the ones produced.
- **Effect:** the CSP is not told when a customer recharges or when an ISP renewal is needed, except by the TAS push and the home card.
- **Risk to a solution:** fix the registration before relying on the bell.

### ISS-RECHARGE-28 · Customer app timing and date gaps · Medium · confirmed · step 02-customer-recharge
- **Symptom:** The offer bill's date range leaves out the extra internet days its strip adds; a failed create-transaction leaves the scan-to-pay screen loading forever; a failed scan-to-pay payment returns to the method screen with no message.
- **Cause:** the app computes dates and flags itself and ignores some response statuses.
- **Effect:** the plan created can differ from the dates shown.
- **Risk to a solution:** take dates from the plan the customer backend creates.

### ISS-RECHARGE-40 · Legacy ISP renewal tasks pile up unresolved · Medium · confirmed · step 02-customer-recharge
- **Symptom:** Every plan slice writes a legacy ISP renewal task in Legacy ISP renewal task: TODO, whether or not the ISP plan needs renewing.
- **Cause:** the customer backend creates it regardless of its own ISP coverage flag; its task type text differs from the one the legacy tickets service resolves; nothing in the customer backend resolves it.
- **Effect:** two ISP renewal task systems run side by side and disagree; the legacy one only grows.
- **Risk to a solution:** must not read the legacy task as ISP renewal work.

### ISS-RECHARGE-41 · Long plans repeat their side effects per 28-day slice · Medium · confirmed · step 02-customer-recharge
- **Symptom:** A three-month plan sends three payment-success texts, three analytics events and three legacy ISP reminder messages (which nothing subscribes to).
- **Cause:** post-activation steps run per slice.
- **Effect:** confusing messages.
- **Risk to a solution:** count recharges per payment, not per slice.

### ISS-RECHARGE-42 · Autopay covers only plans of 28 days or more, and skips recharge side effects · Medium · confirmed · step 03-autopay
- **Symptom:** Shorter plans never get an autopay debit or the due and overdue reminder chain; an autopay success skips the ticket close, the queued-cancel revoke and the offer call; a paused mandate is stored as REVOKED.
- **Cause:** the debit is scheduled only from the day-24 event, which only long plans get; the autopay success path is separate code.
- **Effect:** PayG plans cannot use autopay; an autopay recharge does not close a pending pickup record.
- **Risk to a solution:** a PayG autopay design needs its own trigger.

### ISS-RECHARGE-43 · The customer backend computes customer status four ways · Medium · confirmed · step 05-expiry-grace-period-lapse
- **Symptom:** The wallet policy, the active-plan view, the customer state view and the app status each compute a different status from the same dates.
- **Cause:** separate code with different thresholds (2, 6, 10, 15, 21 days).
- **Effect:** the app, Wiom Hub and the lapse check can each say something different about one customer.
- **Risk to a solution:** pick one status source and name it.

### ISS-RECHARGE-45 · The plan-expiry analytics event is cancelled as soon as it is scheduled · Medium · confirmed · step 05-expiry-grace-period-lapse
- **Symptom:** The plan-expired analytics event never fires (if the executor honours the inactive status).
- **Cause:** the cancel-all step's exclusion list compares exact names, but this event's name carries a date suffix.
- **Effect:** analytics and any message keyed on it miss expiries.
- **Risk to a solution:** note it before building on analytics expiry events.

### ISS-RECHARGE-52 · A portal run can start on a closed ISP renewal task · Medium · confirmed · step 07-csp-isp-renewal
- **Symptom:** The automation trigger runs on a RESOLVED or CANCELLED task, for example one resolved because the customer expired.
- **Cause:** TAS's trigger checks only the payout claim field, not the task state.
- **Effect:** the CSP spends its ISP wallet on a connection the platform no longer asks about.
- **Risk to a solution:** check the task state before any run.

### ISS-RECHARGE-53 · A payout for a settled CSP fails as an error after the window is already saved · Low · confirmed · step 08-isp-renewal-outcome
- **Symptom:** Compensation OS throws on a settled CSP instead of skipping.
- **Cause:** the settled-posture guard throws before the event is marked processed; the Renewal Validator has already saved the window and Connection Lifecycle OS still resumes.
- **Effect:** retries by the routing layer and an error, not a quiet refusal.
- **Risk to a solution:** treat a refused payout after a confirmation as an error to handle.

## Low

### ISS-RECHARGE-30 · The ISP renewal window drifts a day each cycle · Low · confirmed · step 07-csp-isp-renewal
- **Symptom:** A claimed window runs from the old end plus one day to the old end plus 29 days, while the CSP is told to buy a 30-day ISP plan; the Renewal Validator records the period as 30 days.
- **Cause:** TAS's obligation window offsets (1 and 29 days, code default) are sent back as the claim window.
- **Effect:** the stored window and the ISP plan's real expiry drift apart.
- **Risk to a solution:** do not compute ISP plan expiry from the stored window.

### ISS-RECHARGE-31 · Small customer app gaps · Low · confirmed · step 02-customer-recharge
- **Symptom:** The night-recharge sheet and morning reminder are unreachable; a coupon chosen on My Coupons is not carried to the bill; opening the free-trial carousel assigns a coupon; payment history shows a missing status as pending; the reward celebration reads its day count from chat text.
- **Cause:** client code.
- **Effect:** minor confusion.
- **Risk to a solution:** note only.

### ISS-RECHARGE-32 · Offer reward clocks are removed in code · Low · confirmed · step 02-customer-recharge
- **Symptom:** Manual rewards never move to EXPIRED and stuck automatic rewards are not retried.
- **Cause:** the expiry and recovery jobs are commented out in the customer offer service.
- **Effect:** the app hides expired rewards by date, but the record stays CREDITED and redeemable through the route.
- **Risk to a solution:** expiry needs a running job.

### ISS-RECHARGE-46 · Small customer backend gaps · Low · confirmed · step 02-customer-recharge
- **Also steps:** 03-autopay.
- **Symptom:** The pre-expiry message's fallback day list is the post-expiry list; day-26 and day-28 pushes go to an empty token list; the deposit-order close call expects a different reply type and swallows the error; an expired-mandate sync has no caller; autopay plan ends round to 11:30 and can lose up to about 12 hours; a re-install whose ISP expiry is still in the future skips the legacy first-recharge release.
- **Cause:** client code.
- **Effect:** minor.
- **Risk to a solution:** note only.

### ISS-RECHARGE-47 · Customer Access Entitlement OS loose ends · Low · confirmed · step 04-recharge-validated
- **Also steps:** 08-isp-renewal-outcome.
- **Symptom:** A rescue that lands ACTIVE moves blocked by supply to enabled with no customer entitlement check; every pause or recharge while an obligation is open re-sends *ISP renewal needed*.
- **Cause:** handler code.
- **Effect:** noise to TAS (deduped there by obligation) and a rare enabled record with no customer entitlement.
- **Risk to a solution:** note only.
