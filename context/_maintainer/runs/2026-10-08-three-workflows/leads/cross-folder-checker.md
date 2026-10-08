# Cross-folder check — leads (phase 5, 2026-10-09)

Independent checker. Folders read: netbox-recovery (2026-10-07), service-task-to-resolution, booking-to-install,
recharge-to-isp-renewal. Code: `/Users/dmw/Claude/.workflow-context-runs/2026-10-08/src/` (abbreviated `src/`).
Complete.

Columns: folder | file | section | what it says or lacks | what the other folder or the code shows | code location | severity

Code paths below are relative to `src/`; `CL` = `csp-os-yaml/services/csp-connection-lifecycle-service/src/main/java/io/wiom/csp/connection_lifecycle`,
`ACO` = `csp-os-yaml/services/csp-asset-custody-service/src/main/java/io/wiom/csp/asset_custody`,
`CAEO` = `csp-os-yaml/services/csp-customer-access-service/src/main/java/io/wiom/csp/customer_access_entitlement`.

## Verdict on I9 (Connection transition triggers, service vs netbox)

No contradiction on substance; **service-task-to-resolution is right and more complete.** Code: a *custody reconfirmed*
that names a connection deactivates it from any non-terminal state, passing through PENDING_DEACTIVATION from ACTIVE,
PAUSED or PENDING_INSTALL (`CL/application/impl/InboundEventProcessingServiceImpl.java:1506-1560`); the warehouse return
does the same, and goes straight to DEACTIVATED from REQUESTED (`:1428-1503`). netbox-recovery is right that the
custody reconfirm of a Netbox lost through its own flow names no connection (the link is cleared at recovery start), so
nothing moves there; it just omits the other cases. Leads N5 and S6.

## netbox-recovery

| # | file | section | what it says or lacks | what the other folder or the code shows | code location | severity |
|---|---|---|---|---|---|---|
| N1 | 00-core.md | §8 | "No other workflow has a folder yet; rows name inventory slugs." Rows should now name folders: `renewal-recharge-habit` → recharge-to-isp-renewal; `customer-acquisition-booking`, `install-task-lifecycle`, `install-security-fee-payment` → booking-to-install; `netbox-swap`, `restore-flow` → service-task-to-resolution; the Out row's "ISP renewal" → recharge-to-isp-renewal; `technician-job-execution` splits (install part booking, service part service). | All three folders exist and each names netbox-recovery in its §8. | — | minor |
| N2 | 00-core.md | §8, rows `netbox-swap` (Shared) and `restore-flow` (Out) | The swap row carries only "which Netbox a pickup names"; the restore row says "the same connection, unlinked". Lacks: a committed swap sends the old Netbox to hand-back (RETRIEVAL_PENDING, hand-back clock, so the hand-back sweep's Path A loss and the write-off reach the CSP); a deactivation start fails a live swap; *connection deactivated* (a warehouse return in step 8) makes every open service task UNRESOLVABLE. | service-task-to-resolution §8 Shared row lists all three. Support Resolution OS subscribes to *connection deactivated*, so "unlinked" is wrong. | `ACO/application/impl/DeviceSwapSagaServiceImpl.java:366-376`; `csp-os-yaml/services/csp-support-resolution-service/src/main/resources/application.yml:109` | major |
| N3 | 02-lifecycles.md | Netbox custody | Lacks the swap moves: DEPLOYED → RETRIEVAL_PENDING (old Netbox: sets the retrieval start date, clears connection, last connection and customer) and CUSTODIED, IDLE → DEPLOYED (new Netbox). Its only DEPLOYED → RETRIEVAL_PENDING is exit retrieval, so a reader of "the main lifecycle" cannot see the second road into hand-back. | service-task-to-resolution 02-lifecycles Netbox custody has both rows. | `ACO/application/impl/DeviceSwapSagaServiceImpl.java:366-383` | major |
| N4 | 02-lifecycles.md | Netbox custody, row "CUSTOMER_RECOVERY_PENDING, LOST, WRITTEN_OFF → DEPLOYED" | Puts "an install on a new connection" in one row with the pickup cancel. Lacks DEPLOYED → DEPLOYED (install of a Netbox deployed elsewhere). | booking-to-install: the bind (connection-info step) moves no state and cancels the pickup (via *Netbox rescued*) only from CUSTOMER_RECOVERY_PENDING; DEPLOYED comes later at the Handshake's install signal; DEPLOYED → DEPLOYED is allowed (ISS-BOOKING-09). netbox's own ISS-NBREC-06 already knows bind and install are apart. | `ACO/application/impl/InboundEventProcessingServiceImpl.java:372-460` (install signal), `:465-522` (bind) | minor |
| N5 | 02-lifecycles.md | Connection | Omits *custody reconfirmed* naming a connection → DEACTIVATED, and the warehouse return from REQUESTED and PENDING_INSTALL. "A custody scan does not do this here" is right for this workflow's Netboxes only. | service-task-to-resolution lists both (see I9 verdict). | `CL/application/impl/InboundEventProcessingServiceImpl.java:1428-1560` | minor |
| N6 | 02-lifecycles.md | Customer access; Connection copy | Shows only the rescue and closure moves, as if complete. Lacks the start (new) → CAEO_STATE_BLOCKED at the first activation and the shared defect (first plan's confirmation dropped); lacks the recharge, pause and expiry moves. A pointer "other moves: recharge-to-isp-renewal" would do. | booking ISS-BOOKING-54 asks that "the owner of the Customer access lifecycle" carry the defect; recharge 02-lifecycles has the full lifecycle. | `CAEO/application/impl/InboundEventProcessingServiceImpl.java:53-110, 455-466` | minor |
| N7 | 00-core.md | §8 In `renewal-recharge-habit` | Names only "lapse starts a pickup and an order; a recharge rescues". Lacks: every plan slice (recharge, autopay, first plan, reward plan) closes the deposit order, and a recharge closes that NAS ID's legacy pickup record as retained. Both are in §7.10 and the lifecycles, not the hand-off. | recharge-to-isp-renewal §8 Out row lists all four. | `customer-java/src/main/java/com/wiom/service/impl/TaskExecutionService.java:521-535`; `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:255-287` | minor |
| N8 | 00-core.md, steps/01 | §8; step 1 | Nothing says what happens to an open ISP renewal task (Supply obligation: OPEN) when a pickup starts: the CSP can still be asked to renew the ISP plan for a connection whose Netbox it is collecting. | recharge 02-lifecycles: *deactivation started* only stops new obligations opening ("Supply obligations stop opening"); an OPEN one stays; nothing moves an OPEN obligation when the connection ends. | `CAEO/application/impl/InboundEventProcessingServiceImpl.java:285-311` (copy only, no obligation move) | minor |

## service-task-to-resolution

| # | file | section | what it says or lacks | what the other folder or the code shows | code location | severity |
|---|---|---|---|---|---|---|
| S1 | 00-core.md | §8 | "Only `netbox-recovery` has a folder; other rows name inventory slugs." `renewal-recharge-habit` should name recharge-to-isp-renewal; `install-task-lifecycle`, `customer-acquisition-booking` should name booking-to-install. | Both folders exist and name this one. | — | minor |
| S2 | 00-core.md; steps/01-problem-raised.md; steps/02 | §8; step 1 gates; step 2 routing | No row for recharge's Shared hand-off: a connection PAUSED after a missed ISP renewal (Customer access: CAEO_STATE_BLOCKED_BY_SUPPLY, an ISP renewal task open for the same CSP) presents to the customer as supply down. Intake treats access as enabled, so the same CSP gets a restore task and an ISP renewal task for one cause, and nothing links them. Nothing in this folder mentions PAUSED or a supply block as a cause. | recharge-to-isp-renewal §8 Shared row and step 8 ("a paused connection reads as a supply problem"). | — (absence; recharge 02-lifecycles Connection ACTIVE → PAUSED) | major |
| S3 | 02-lifecycles.md (Legacy service record, line ~292); steps/07 (line ~75); §8 In row | "A customer recharge (an older recharge event) closes open legacy records." | The only recharge message in the snapshot is the customer backend's CUSTOMER_RECHARGED_V2, which closes only ROUTER_PICKUP and CASH_COLLECTION records for the NAS ID; the older CUSTOMER_RECHARGED key, which closes all records of a type, has no sender in the snapshot. recharge-to-isp-renewal does not list a service-record close. Write "sender not in the snapshot", or drop. | `customer-java/src/main/java/com/wiom/service/impl/TaskExecutionService.java:521-535`; `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:241-287` | major |
| S4 | 00-core.md | §2 Customer row | "an apology and, by one path only, extra internet days" | Owner-ruled term: extra internet days are the first plan's free days (recharge terminology, `FREE_PLAN_DAYS`); `extraInternetInHours` is an "entitlement extension", explicitly not extra internet days. This folder's own step 7 says "extra internet hours". | — | major |
| S5 | 00-core.md | §8 | No In row for booking-to-install's Out row: after install, "net not working" in chat starts this intake; when the customer-status lookup fails the chat falls back to the booking side and sends no reply. | booking-to-install 01-actions "use the app after install" and §8 Out row. | — | minor |
| S6 | 02-lifecycles.md | Connection diagram | Arrow "PENDING_INSTALL --> DEACTIVATED : custody reconfirm" (and "deactivated" on the others) reads as if custody reconfirm applies to PENDING_INSTALL only; the table is right (all non-terminal states, warehouse return and named custody reconfirm alike). | I9 verdict above. | `CL/application/impl/InboundEventProcessingServiceImpl.java:1428-1560` | minor |

## booking-to-install

| # | file | section | what it says or lacks | what the other folder or the code shows | code location | severity |
|---|---|---|---|---|---|---|
| B1 | _maintainer/issues-register.md | ISS-BOOKING-54 (I11) | Cause: CRV confirms "for the customer's first connection". Effect: "the recharge-to-isp-renewal folder records the same timing (as inferred there)". Lacks recharge's consequence: with no entitlement end, no proactive or reactive supply obligation can open, so the CSP gets no ISP renewal task for a paying customer's first window. I11 wants identical wording. | CL returns a customer's connections newest first and CRV takes row 0, i.e. the **newest** (recharge ISS-RECHARGE-12 says newest). ISS-RECHARGE-12 is now "confirmed in code", not inferred. Severity agrees (Critical). | `CL/api/InternalConnectionQueryController.java:89-99`; `csp-os-yaml/services/csp-crv-service/src/main/java/io/wiom/csp/customer_recharge_validator/domain/service/CustomerRechargeGuards.java:94-103` | major |
| B2 | _maintainer/issues-register.md | ISS-BOOKING-16 (I10) | Title "The install payout clears the CSP's correction debt without deducting it"; Effect "the recharge-to-isp-renewal register should name this issue" (stale: it is ISS-RECHARGE-48). Line refs `:103-127, 178` differ from I10's `:100-121,177`. | Code: net amount computed and the balance moved at `:102-114`, ledger written with the base amount at `:123`, credit event with the base amount at `:177-178`. Recharge wording: "Each payout credit forgives the CSP's correction debt and still pays in full". Severity agrees (Critical). Only the recharge-confirmed handler touches the balance; the recovery payout (netbox) does not (`:1007`), so the defect is two-folder only. | `csp-os-yaml/services/csp-compensation-service/src/main/java/io/wiom/csp/compensation_service/application/impl/CompensationEventProcessingServiceImpl.java:102-123, 177-178` | minor |
| B3 | 00-core.md §3; steps/07 (line ~92, ~113); §8 Out row; TERMINOLOGY (line ~64) | systems map; step 7 flow; hand-off | "RV — recharge confirmed, install gate → Compensation OS"; "recharge gate (Renewal Validator)"; "seeds the install gate". | Owner ruling: "recharge" is customer-side only; the Renewal Validator's event is *ISP renewal confirmed* and it opens the **first ISP renewal window** (recharge 00-core §3, step 1). `RECHARGE_CONFIRMED` is a code name, belongs in the terminology code column only. | — | major |
| B4 | 00-core.md §2; 01-actions.md "Wiom CX user" | actors | Gives Wiom Hub Customer Detail and Refund Requests to the **Wiom CX user** (a named team). | recharge-to-isp-renewal names the same Wiom Hub surfaces' user "Customer records user, team UNKNOWN"; netbox-recovery "Wiom Hub user with customer permissions (team UNKNOWN)". Either booking has evidence the others lack, or it asserts a team the code does not show. | Wiom Hub route permissions (not checked here) | major |
| B5 | 02-lifecycles.md | Connection | Omits REQUESTED, PENDING_INSTALL → PENDING_DEACTIVATION by Exit OS's CSP-wide deactivation. Its install task row says exit cancels the task and tells the booking service nothing; §8 has no exit row. A booking whose CSP exits mid-install is left to the 14-day cap, unstated. | netbox-recovery Connection lists the move (T10, T11). | `CL/domain/service/ConnectionStateMachine.java:19-36`; `CL/application/impl/InboundEventProcessingServiceImpl.java:817` | minor |
| B6 | steps/01 (line ~110); steps/07; 01-actions | welcome offer | Says only that a welcome offer is credited on the booking payment. Lacks the redemption at the Handshake, which asks the customer offer service to redeem and so makes a second free plan through the customer backend, with its own *recharge paid*. Whether that confirmation lands before or after the access record exists (and so partly cures ISS-BOOKING-54 for offer bookings) is UNKNOWN. | recharge 02-lifecycles Reward: CREDITED → REDEEMED "the booking service after install for a booking offer". | `booking-service-java/src/main/java/com/wiom/service/impl/BookingService.java:850-852`; `.../WelcomeOfferRewardService.java:73-95` | minor |
| B7 | TERMINOLOGY; 00-core §3 | system names | "Payment system" (code not in the snapshot). | recharge names the same system "legacy payment service"; netbox's "payments service" is the newer one in the snapshot (UPI payouts). One name across folders. | — | minor |
| B8 | TERMINOLOGY (line ~89); steps/01 table | extra internet days | Defined as the deposit group's free first plan when no plan is set (14 days, plan 15593). | recharge step 1: the free-plan groups **and** the no-group first activation plan are extra internet days; every other group's first plan is first-recharge days. Settle the scope once. | `booking-service-java/src/main/java/com/wiom/service/impl/SdPaymentService.java:45-56, 177-180` | minor |
| B9 | 00-core.md | §8 header | "No other workflow named below has a folder yet, except `netbox-recovery`", while two rows name recharge-to-isp-renewal and service-task-to-resolution. | Both have folders. | — | minor |

## recharge-to-isp-renewal

| # | file | section | what it says or lacks | what the other folder or the code shows | code location | severity |
|---|---|---|---|---|---|---|
| R1 | steps/01-first-plan-at-install.md | §2 Actions, item 6 | "Customer Access Entitlement OS turns the first recharge confirmed into Customer access: CAEO_STATE_BLOCKED → CAEO_STATE_ENABLED." Contradicts the same step's exit, ISS-RECHARGE-12 and booking ISS-BOOKING-54: the first plan's confirmation is dropped and the record starts BLOCKED. | Code drops a confirmation with no record and creates the record BLOCKED at the first activation. | `CAEO/application/impl/InboundEventProcessingServiceImpl.java:53-110, 455-466` | major |
| R2 | 00-core.md §3; steps/02-customer-recharge.md (lines ~30, 53, 73); TERMINOLOGY (line ~72) | systems map; step 2 | The customer backend asks the **legacy task service** to close cash-collection and pickup records. | The message (CUSTOMER_RECHARGED_V2) goes on the "ticket" queue to the tickets service, which netbox-recovery and service-task-to-resolution call the **legacy system** (holder of the legacy pickup and service records). netbox and booking use "legacy task service" for a different, older task service whose code is not in the snapshot. The close writes resolution RECOVERED, netbox's "retained", which releases nothing. | `customer-java/src/main/java/com/wiom/service/impl/TaskExecutionService.java:521-535`; `tickets-service-net/i2e1-tickets/Tickets/StartUpClass/BootsStrapServices.cs:255-287` | major |
| R3 | 00-core.md | §8 | Header "booking-to-install and service-task-to-resolution are being written"; Shared service row names `restore-flow`. No In row for service's side: the chat's plan-expired gate sends the customer to recharge; RECHARGE_EXPIRED service tasks are direct-closed and excluded from scoring. | service-task-to-resolution §8 In row and 02-lifecycles Service task. | — | minor |
| R4 | 00-core.md | §8 | No In row from netbox-recovery: a rescue landing PAUSED moves Customer access to CAEO_STATE_BLOCKED_BY_SUPPLY and opens a reactive supply obligation, i.e. ISP renewal work. The lifecycle has it; the hand-off table shows only the Out direction. | netbox §8 Out row "a paused rescue opens ISP renewal work". | `CAEO/application/impl/InboundEventProcessingServiceImpl.java:369-409` | minor |
| R5 | 02-lifecycles.md | Customer access | CLOSED is marked an end state, yet the diagram and table move CLOSED → CAEO_STATE_BLOCKED_BY_SUPPLY by the bulk obligation route. netbox and booking treat CLOSED as terminal ("no rescue intent goes out from here"). Say the bulk route can reopen a CLOSED record (ISS-RECHARGE-08) and mark CLOSED "end state except the bulk route", or check the route really accepts CLOSED. | netbox 02-lifecycles Customer access. | `CAEO/application/impl/InboundEventProcessingServiceImpl.java:813-890` writes BLOCKED_BY_SUPPLY with no CLOSED guard but only when Connection Lifecycle OS says PAUSED, which a CLOSED record (closed only on *connection deactivated*, a terminal state) cannot meet unless the two disagree: reachable only through drift | minor |

## Checked and consistent (no lead)

- **Customer security deposit order** (netbox owner, recharge closes it): same states, same close on every plan slice
  keyed by account; recharge correctly defers the rest to netbox.
- **Customer status** (netbox writes REMOVED, recharge writes the reminder chain): states agree; both say the stored
  value lags and is account-wide.
- **Customer access rescue moves**: netbox and recharge agree with code (`CAEO/.../InboundEventProcessingServiceImpl.java:317-409`):
  rescue landing ACTIVE moves BLOCKED_BY_SUPPLY → ENABLED with no entitlement check and re-evaluates BLOCKED; landing
  PAUSED moves to BLOCKED_BY_SUPPLY and opens a reactive obligation only with entitlement left. *Deactivation started*
  moves only the Connection copy (`:285-311`), as both say.
- **Install verification**: booking's TAS copy and recharge's record agree on states, the missing timeout and the
  verification list; booking defers the record to recharge (I12 holds).
- **Connection rescue gate**: netbox and recharge agree; a booking cancel's stored reason (USER_CANCELLATION) is not
  rescue-eligible (`CL/domain/service/ConnectionGuards.java:28-29`), so a recharge cannot revive a cancelled booking.
- **Correction balance defect** (I10): both registers Critical, both confirmed; wording differs only (lead B2).
- **First-plan confirmation dropped** (I11): both registers Critical and confirmed; differences in leads B1, R1.

## Seeds for the interdependence context

- **Plan rows** (customer backend): booking-to-install makes the first plan at the speed test through the ordinary
  first-recharge path; recharge-to-isp-renewal owns every later slice; each slice closes the deposit order (netbox).
- **Customer access and its Connection copy** (Customer Access Entitlement OS): created BLOCKED at the install's first
  activation (booking); moved by recharges, pauses, expiry (recharge); by rescue and closure (netbox). One shared
  Critical defect: the first plan's confirmation arrives before the record and is dropped.
- **Connection** (Connection Lifecycle OS): booking owns REQUESTED → PENDING_INSTALL → ACTIVE and pre-install ends;
  recharge owns ACTIVE ⇄ PAUSED; netbox owns PENDING_DEACTIVATION, rescue and DEACTIVATED; service only reacts
  (deactivation fails a swap; *deactivated* makes service tasks UNRESOLVABLE). Exit OS deactivates from any live state.
- **Netbox custody** (Asset Custody OS): booking binds and deploys (a bind cancels a pickup, the Handshake deploys);
  service swaps (old Netbox to RETRIEVAL_PENDING, new to DEPLOYED); netbox owns recovery, hand-back, loss and return;
  recharge triggers the rescue back to DEPLOYED.
- **Customer security deposit**: booking collects it and copies the amount to the customer backend; netbox's order
  (customer profile service) refunds it; recharge's plan slices close the order, losing a refund owed.
- **Legacy system (tickets service)**: holds the legacy pickup record (netbox) and legacy service record (service);
  recharge's CUSTOMER_RECHARGED_V2 closes pickup and cash-collection records as retained; booking's after-install chat
  raises service records there.
- **Install verification and the first ISP renewal window** (recharge automation, Renewal Validator): booking's install
  payout waits on it; recharge owns it.
- **Compensation OS recharge-confirmed handler**: install payout (booking) and ISP renewal payout (recharge) share one
  Critical defect: full credit, correction debt forgiven. The recovery payout (netbox) uses another handler.
- **Supply obligation / ISP renewal task**: opened by recharge's clocks and by netbox's rescue landing PAUSED; not
  closed when a pickup starts; a PAUSED connection meets service intake as supply down.
- **Chat in the booking service**: one chat front door after install: the plan-expired gate sends to recharge, the
  internet-problem flow to service, plan answers to recharge.
- **Hand-off rows to rename**: netbox §8 (all slugs), service §8 (`renewal-recharge-habit`, `install-task-lifecycle`,
  `customer-acquisition-booking`), booking and recharge §8 headers.
