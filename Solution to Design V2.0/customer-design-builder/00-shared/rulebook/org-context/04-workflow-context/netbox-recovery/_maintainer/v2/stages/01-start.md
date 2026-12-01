# Stage 1 · How a recovery starts and crosses into the CSP platform

**Status:** DRAFT, not LOCKED · as of 2026-10-01 · Netbox Recovery (NBREC). Read with `USING-WORKFLOW-CONTEXT.md` and `00-core.md`.

## 1. What this stage is

Starts when something decides a Netbox must come back. Ends when TAS is told to open a pickup task, or the start fails unnoticed.

- **Entry:** the connection is `ACTIVE` or `PAUSED` in Connection Lifecycle OS; Asset Custody OS records the Netbox as `DEPLOYED` at the customer.
- **Exit (normal):** connection `PENDING_DEACTIVATION`; Netbox `CUSTOMER_RECOVERY_PENDING`; Asset Custody's "Netbox entered recovery" signal reaches TAS, which opens the task ([Stage 2](02-pickup-assignment.md)).
- **Exit (CSP exit, stage S5):** the Netbox goes to `RETRIEVAL_PENDING` (awaiting hand-back) instead, with no pickup task.
- **Exit (failure):** a legacy pickup record and perhaps an SD order but no task; an order with no pickup; or a customer archived while still holding the Netbox.
- **Lookalikes** (`implemented`): never-installed connections also reach pending deactivation (booking cancel, install retry exhaustion, exit fan-out). No Netbox is deployed, so no task is raised, correctly, but the connection stays pending deactivation, and in the CSP's closing list, for good (ISS-NBREC-231).

One start writes up to four unreconciled records (core mechanic 1): the customer and Wiom CX users see the legacy record; the CSP sees custody and TAS.

## 2. Normal path

All `implemented`.

**Customer return**
1. The customer taps "Return Net-Box" (or a deeplink or chat button), picks self-drop or home pickup, and enters a UPI ID the app checks.
2. The profile service receives the save. With no open order, it first asks the customer backend to raise the pickup, then builds the order (`CREATED`). With an open order it only updates it; no pickup is raised.
3. The pickup routine queues a legacy pickup record (keyed by NAS ID), then sends a customer-keyed deactivation request to Connection Lifecycle. The stored reason is always `USER_DEACTIVATION_REQUEST`.
4. Connection Lifecycle moves the customer's one active or paused connection to pending deactivation, naming its CSP and zone.
5. Asset Custody finds the Netbox on that connection and fails any swap in flight. If deployed, it moves the Netbox to customer recovery pending, stamps a ₹200 "deduction if not recovered" value, arms a 30-day timer (if its scheduler is on) and signals TAS.

**Automatic lapse (R15).** About 15 days after plan end, if the customer is not paid up, the customer backend runs the same routine with order creation on; with no order yet open, the pickup is raised twice and the second deactivation refused. If an order is already open, the profile service only updates it — switching self-drop back to pickup and adding the pickup charge — with no inner pickup. The order carries no UPI ID unless the customer gave one earlier (ISS-NBREC-228).
- **Told before it fires** (`implemented`; text UNKNOWN): each recharge also schedules post-expiry messages independent of R15 (PayG days 0–19 quoting the R15 date, deposit, late fee and pickup charge; a renewal series for all plans). Deferring or removing R15 leaves them firing.

**Legacy "pickup created" message:** same routine, no order.

**CSP exit.** Exit OS's one CSP-wide deactivation (§5) fans out over that CSP's connections with an exit reason (`ENFORCEMENT_TERMINAL_ACTION` or `EXIT_REALLOCATION_FAILURE`); tasks go to the exiting CSP. Exit stages that touch NBREC:

| Stage | What happens here |
|---|---|
| S1 declared | Integrity (B2) exits deactivate every connection; Demand Allocation OS stops new routing |
| S3 routing restricted | Demand Allocation OS reroutes live allocations (also S4, S5); if its reallocation timeout fires first, it forces S4 and deactivates every connection |
| S4 execution | Wallet tranche 1, withdrawals stop ([Stage 6](06-csp-money.md)) |
| S5 offboarding | Custody retrieval, deposit tranche 2, wallet closed, write-off race ([Stage 8](08-after-recovery.md)) |
| S6 complete | Only by forced closure (ISS-NBREC-190) |

Abort is legal only before S4, and never for B2 (`implemented`): an exit cut-over that must not be undone keys on S4 entry (S1 for B2).

## 3. Experience

### Customer
- **Sees:** "Return Net-Box" only while the deposit is non-zero, status is active or grace, and no order is open; self-drop ("Full security refund") or home pickup (deposit minus pickup charge). `implemented`
- **Promised:** "Refund as soon as Net-Box is returned". No date, slot or visit window; nothing mentions remaining plan days or access. Before a lapse start (PayG): a dated R15 warning, then deposit, late-fee and pickup-charge amounts (§2); no message asks whether they want to keep the connection. `implemented`
- **Decision:** self-drop or pickup; no reason picker; no way to say when they are home. `implemented`
- **Cannot see:** whether a CSP task exists. Their state and chat follow the legacy record. `implemented`
- **Where experience and system disagree** (`implemented` unless marked):
  - "Wiom Care Center" is copy only: the drop-off address is the CSP's, and self-drop never reaches the CSP platform, so a CSP is still sent (ISS-NBREC-80). A "Wiom expert" is promised; the visitor is the CSP or their Technician.
  - The save shows success even if raising the pickup failed behind it; a blank name or any save error shows "This UPI ID is invalid" (ISS-NBREC-31, ISS-NBREC-67).
  - An active-plan return moves the connection to pending deactivation at once, but code changes no access until plan expiry; whether the network cuts access earlier is UNKNOWN.
  - R15 silently switches a self-drop customer back to pickup and deducts the pickup charge (ISS-NBREC-30); the upload-UPI deeplink can reverse it (ISS-NBREC-72).
  - Grace shows indefinitely while the Netbox is attached (ISS-NBREC-147, -110).
  - A chat "don't return" button stops neither R15 nor the pickup (ISS-NBREC-149).

### CSP and Admins
- Nothing shows before the task ([Stage 2](02-pickup-assignment.md)). `implemented`
- The task does not say why the connection ended: a customer return, a lapse and the CSP's own exit look identical (ISS-NBREC-109). `implemented`
- An exiting CSP receives pickups for its own connections; nothing hands them on (*Risk follows control*, CSP OS Principles). `implemented`

### Wiom CX user (Kapture, a third-party CX tool)
- Sees only the legacy record. Some shifting/relocation dispositions create a legacy pickup record directly; whether that reaches the CSP platform is UNKNOWN.

### Wiom Hub users
- **Customer exit** warns "Please ensure that the Netbox has been collected…", but nothing checks it. Exits can also be bulk-uploaded from a sheet; each approval archives the customer and frees the Netbox in the legacy system. No recovery starts (ISS-NBREC-33). `implemented`
- No Hub control starts a recovery; Blocked pickup only re-enters a lost or written-off Netbox. `implemented`

## 4. Mechanics and parameters

All `implemented` unless marked.

- **Task eligibility:** exactly one active or paused connection, a linked custody record, and the Netbox deployed. Zero or several connections are refused; a non-deployed Netbox is logged and dropped.
- **Ordering:** inside the routine, order (best effort) → legacy record → deactivation. In the profile service, the pickup goes out before the order is built. The routine catches and logs every failure and carries on; the profile service catches only the pickup call, so a later failure can abort the order with the pickup already out. Neither retries; CSP-platform hops retry at the event layer.
- **Which CSP:** the CSP Connection Lifecycle records on the connection, carried through Asset Custody's signal; custody's holder is not read.
- **Cancellability is set here.** The stored reason gates later rescue at Connection Lifecycle, undoing every customer-side start, R15 included. The customer's cancel is narrower: it reaches Connection Lifecycle only while plan end is ahead, so cancelling an R15 pickup only sends the inactive-plan notice and leaves the connection, order and legacy record open. Exit starts cannot be undone ([Stage 5](05-reversal.md)).
- **Clocks started here:** the 30-day loss clock, the task deadline ([Stage 2](02-pickup-assignment.md)) and the customer SD late-fee clock, running from order creation, not plan expiry ([Stage 7](07-customer-refund.md)).
- **R15 timing:** plan-end date (UTC) at the recharge's time of day, plus 15 days; a monthly-plan chain can reschedule it, last one wins. It acts unless the status is "paid" (a lookup error counts the same).
- **Dedup:** one open order per customer (check-then-insert); one open legacy record per NAS ID under 50 days old; Connection Lifecycle refuses a connection already pending; Asset Custody's replay check never matches; TAS drops a repeat and supersedes an open task tied to an older connection.

| Parameter | Default | Who can change it | Effect |
|---|---|---|---|
| R15 offset | 15 days, hard-coded (code default) | Code change, customer backend | When a lapse becomes a pickup |
| Per-plan grace `routerPickupDaysAfterExpiry` | 15 fallback; plan values UNKNOWN | Plan data | Shown grace/status only; doesn't move R15 |
| "Paid" margin | 2 days, hard-coded (code default) | Code change | R15 skipped only while "paid" |
| Legacy duplicate window | 50 days, hard-coded (code default) | Code change, legacy system | An older open record is closed as "customer retained" (not a recovery) and replaced (ISS-NBREC-214) |
| `customer-non-recovery-sd-deduction-paise` | 20000 (₹200) (prod yml) | Asset Custody config | ₹200 shown on task; not amount charged |
| `recovery-max-window-seconds` | 30 days locally; no fallback, prod UNKNOWN | Asset Custody config | When an unrecovered Netbox goes lost |
| Asset Custody `AWS_SCHEDULER_ENABLED` | false (prod yml) | Deployment config | If off, the 30-day timer never arms (ISS-NBREC-01) |
| `SWAP_EXHAUST_CAP` | 20 minutes (prod yml) | Asset Custody config | Swap window a deactivation can break |
| Exit routing-restriction and S3 reallocation timers | prod UNKNOWN | Exit config | Which fires first decides whether an exit raises pickups |

## 5. Deliberate or accidental

| Behaviour | Intent | Code signal |
|---|---|---|
| R15 raises the pickup directly at 15 days, replacing the R18/R20 chain and a 23-day R25 | deliberate | A comment records the port decision and the day-count change |
| R15 ignores the hold date R25 honours | intent unknown | R25 has an explicit hold check; R15 has none and no comment |
| Payment-status errors count as "not paid" | intent unknown | Lookup failures map to removed on purpose; nothing shows R15 meant that as non-payment (ISS-NBREC-83) |
| Several active connections refused | deliberate | A dedicated "multiple active connections" error |
| Pickup raised before the order; failure logged, order built anyway | deliberate ordering; lost refund accidental | A comment records the ordering; a continue-on-failure log; nothing repairs a later failure |
| Every customer-side start stored as a customer request | accidental | A comment says system-raised pickups are refused on cancel, though none are ever system-raised (ISS-NBREC-81) |
| Customer-keyed deactivation skips guards the connection-keyed one applies | intent unknown | Two handlers side by side, no comment |
| Exit deactivates only at B2 S1 and the S3 reallocation timeout | deliberate; restriction-timer path intent unknown | Comments cite both emission points; the restriction-timer path to S4 emits none, uncommented |
| In-flight swap failed on deactivation | deliberate; task naming the removed Netbox accidental | A comment ties the fail to avoiding a dead-connection commit; no swap rollback follows |
| Non-deployed Netbox "queued for reconciliation" | accidental | The log names a queue that does not exist |
| TAS supersedes an open task tied to an older connection | deliberate | Comment: the old rule silently discarded later recoveries |
| Return row shown when the status fetch fails | deliberate | Comment: not "withheld on a transient fetch failure" |

## 6. Exceptions and failure

All `implemented` unless marked.

- **No task, no signal.** Zero or several connections, an unlinked Netbox, or one not deployed (idle, held, mid-return) leave only the legacy record and maybe an order. Wiom Ops can act only once custody later shows the Netbox lost or written off (Blocked pickup); otherwise **nobody** handles it (ISS-NBREC-08). Never-installed connections also leave no task, correctly (§1); split any no-task count by previous state and deactivation reason (ISS-NBREC-231).
- **Order without pickup.** The customer backend reports its own failures as success, so an order can exist with nothing behind it; no one comes (ISS-NBREC-67).
- **Pickup without order.** If the order fails after the pickup went out, or an automatic start finds no name on file, the Netbox is collected and the deposit never refunded; only logs record it (ISS-NBREC-31, ISS-NBREC-32). The customer-app path blocks a blank name before any pickup, so it can't reach this path there. *Value is never silently absorbed* (Customer OS Principles) bites here.
- **Two open orders.** A concurrent app submit and R15 can both insert; every later call then breaks until a manual repair (ISS-NBREC-68).
- **Lapse raised on an error.** A paid-up customer gets a pickup; with no NAS ID no legacy record exists, so they can't cancel and the refund trigger never fires (ISS-NBREC-83, ISS-NBREC-84). *Attribution comes from evidence* bites here.
- **Double send.** R15 sends twice for customers with a deposit; the refused second deactivation buries real failures (ISS-NBREC-82, ISS-NBREC-150).
- **Swaps.** Hub or legacy swaps never reach custody, and a deactivation inside the swap window fails it after the physical change. The task then names a Netbox no longer at the home; the one there gets no pickup (ISS-NBREC-195, ISS-NBREC-196).
- **Shifting.** Recovery neither closes nor checks an open shifting request (ISS-NBREC-182).
- **Hub customer exit.** Archives and frees the Netbox in the legacy system while the connection stays live and custody deployed; no task, no refund (ISS-NBREC-33).
- **CSP exit.** Retrieval and write-off failures: [Stage 8](08-after-recovery.md) (ISS-NBREC-37, -40, -188, -190, -194).
- **Abuse openings.** Any internal caller reaching the customer-keyed deactivation can start a recovery for any customer (ISS-NBREC-62). Deeplinks/chat buttons skip eligibility: a zero-deposit customer can raise a pickup and a ₹0 order (ISS-NBREC-149).
- **Conflicting records.** The legacy record and the task can close while the other stays open (ISS-NBREC-75).
- **Stale record replaced.** A new request on a Netbox whose open legacy record is over 50 days old closes it as customer retained (comment "customer recharged") with no recharge, collection or refund behind it (ISS-NBREC-214).

## 7. Work and cost today

- **Customer:** one flow plus UPI entry; a pickup charge unless self-drop; bears the loss when no order is created. `implemented`
- **CSP:** no work here; inherits this stage's errors (wrong Netbox, self-drop, exit). `implemented`
- **Wiom Ops / Wiom CX users:** no queue shows failed starts; finding one means comparing four records by hand or reading logs. `inferred`
- **Truth owners a change would touch:** customer backend (R15, pickup, state, post-expiry messages); profile service (order, self-drop, pricing); legacy system (pickup record, dedup); Connection Lifecycle (state, reason, cancellability); Asset Custody (custody, display, clock, swaps); Exit OS; TAS (creation, dedup). The start reason is dropped at Asset Custody; self-drop lives only in the order and travels with neither call. `inferred`

## 8. Upstream and downstream

- **Feeds this stage:** recharges and plan expiry (schedule R15); the customer app and chat; the legacy pickup-created message; Kapture; Hub customer exit; Exit OS (fed by Enforcement OS and Demand Allocation OS).
- **Why it exists:** Wiom owns the Netbox; the connection ends before custody expects it back, and the refund waits on the return. `inferred`
- **Depends on its output:**
  - [Stage 2](02-pickup-assignment.md): the task, its CSP, Netbox and customer snapshot.
  - [Stage 5](05-reversal.md): cancellability from the stored reason; customer cancel needs the legacy record.
  - [Stage 6](06-csp-money.md): the ₹200 display and the 30-day clock.
  - [Stage 7](07-customer-refund.md): the order, amounts, late-fee clock and self-drop flag.
  - [Stage 8](08-after-recovery.md): the connection stays pending until a warehouse return; S5 retrievals land there.
  - Adjacent: shifting, swap and service requests share the connection; CSP-assigned legacy pickup records also enter Support Resolution OS and end redirected.

## 9. Issues here

- **No task or no refund:** ISS-NBREC-08 (no task raised) · ISS-NBREC-31 (blank name: pickup, no order) · ISS-NBREC-32 (order fails after pickup) · ISS-NBREC-67 (failed pickup reported as success) · ISS-NBREC-68 (two open orders) · ISS-NBREC-84 (error-raised lapse, no legacy record) · ISS-NBREC-214 (stale record closed as recharged and recovered) · ISS-NBREC-231 (never-installed connections listed as closing, no pickup ever).
- **R15 and lapse triggers:** ISS-NBREC-46 (only R15 runs) · ISS-NBREC-82 (R15 double-sends) · ISS-NBREC-83 (holds ignored; errors count as non-payment) · ISS-NBREC-110 (trigger and shown grace differ) · ISS-NBREC-147 (grace shown forever while attached) · ISS-NBREC-150 (pickup-created message re-runs the routine).
- **Choice and eligibility:** ISS-NBREC-30 (R15/R25 undo self-drop) · ISS-NBREC-72 (UPI deeplink switches to self-drop) · ISS-NBREC-80 (self-drop never reaches the CSP) · ISS-NBREC-149 (deeplinks/chat bypass eligibility).
- **Crossing into the CSP platform:** ISS-NBREC-62 (unguarded deactivation; replay fails) · ISS-NBREC-81 (system starts stored as customer requests) · ISS-NBREC-109 (reason never reaches the task) · ISS-NBREC-111 (replay check never matches) · ISS-NBREC-166 (one path has no producer) · ISS-NBREC-171 (second entry, different guards) · ISS-NBREC-75 (legacy record and task never reconciled).
- **Swaps, shifting, service requests:** ISS-NBREC-195 (Hub/legacy swaps bypass custody) · ISS-NBREC-196 (deactivation breaks an in-flight swap) · ISS-NBREC-182 (shifting task survives recovery) · ISS-NBREC-200 (service-request intake ignores CAEO state).
- **Exits:** ISS-NBREC-33 (Hub exit archives a holder) · ISS-NBREC-37 (in-recovery Netboxes skipped at S5) · ISS-NBREC-40 (exit retrievals stamp no reason) · ISS-NBREC-134 (return-requested signal misses exit retrievals) · ISS-NBREC-188 (S5 retrieval then mass write-off) · ISS-NBREC-190 (exit custody gate never passes) · ISS-NBREC-194 (gateway exit gates never fire).

## 10. Known vs assumed

- **Implemented:** §2–§6 unless marked; not proof of field behaviour.
- **Inferred:** failed starts go unnoticed (no alert or queue in code).
- **Open questions:**
  1. How many starts end with no task (unlinked/non-deployed Netbox, several connections)?
  2. Is recording R15 as a customer request deliberate? Is self-drop meant to stay invisible to the CSP, and where does a self-dropped Netbox go?
  3. Who sends the legacy pickup-created message; do Kapture-created pickup records reach the CSP platform?
  4. Does the network cut access when an active-plan return moves the connection to pending deactivation?
  5. Which exit timer fires first in prod?
