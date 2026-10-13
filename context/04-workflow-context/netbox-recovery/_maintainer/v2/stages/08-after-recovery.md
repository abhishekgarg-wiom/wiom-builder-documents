# Stage 8 · After recovery: custody, warehouse return and end states

Netbox Recovery (NBREC) stage card · DRAFT, not LOCKED · as of 2026-10-01 · read with
`USING-WORKFLOW-CONTEXT.md`. A section label applies to every claim in it unless a claim carries its own.

## 1. What this stage is

`implemented`. Starts when the Netbox leaves the customer's recovery state (TAS leg closed or never
opened). Ends when it is back at the warehouse or redeployed and the connection, customer and legacy
records reach their end states.

| Entry state (Asset Custody OS) | Meaning |
|---|---|
| `IDLE` | Recovered, in the CSP's own stock |
| `RETRIEVAL_PENDING` | Return raised, awaiting a visiting "Wiom agent" (CSP app's term; role UNKNOWN) |
| `LOST` | Soft terminal: report-unable, sweep, loss declaration, retrieval timeout |
| `WRITTEN_OFF` | Soft terminal: write-off sweep or CSP exit |

Exit states: Netbox `RETURNED` (hard terminal, detached from the CSP) or `DEPLOYED` on a new connection;
connection `DEACTIVATED` or `PENDING_DEACTIVATION`; customer archived or not; legacy, inventory and custody
records in or out of sync.

## 2. Normal path

`implemented`.
1. **Recovered.** The Netbox sits `IDLE` under the CSP. Its carry-fee spell restarts from the recovery date;
   it stays in Netbox Risk Exposure and now counts as free stock for ordering.
2. **Redeploy or return.** An install on a new connection moves it to `DEPLOYED`; the old connection never
   closes. Or the CSP taps "return to Wiom": `RETRIEVAL_PENDING`, CSP-initiated, carry
   fee paused, cancellable.
3. **Handover.** The CSP hands it to a visiting Wiom agent; the warehouse records it in the inventory system as
   "by partner" or "by RA" (`IN_WAREHOUSE`), and a bridge tells Asset Custody per Netbox.
4. **Custody closes.** Asset Custody accepts the return from any state, moves the Netbox to `RETURNED`,
   determines the returner, flags anomalies and closes the episode.
5. **Connection closes.** Asset Custody tells Connection Lifecycle, which moves the Netbox's current, else
   last, connection to `DEACTIVATED` (reason `WAREHOUSE_DEVICE_RETURN`) from any non-deactivated state — the
   only thing that finalises a recovered connection.
6. **Customer record.** Only the legacy record closing as picked removes and archives the customer
   ([Stage 7](07-customer-refund.md)); the NBREC route has no known caller. Archival, 30 minutes later, deletes
   the login-to-account mapping, so a waiting refund may become unreachable (ISS-NBREC-228).

Side paths: an unreturned Netbox goes `LOST` at the retrieval window, or `WRITTEN_OFF` at write-off or
exit.

## 3. Experience

### CSP (owner and Admins)
`implemented` unless marked.
- **Recovered Netbox.** Indistinguishable from never-installed stock; guidance says deploy or return it, as
  carry fee accrues while idle.
- **Decision** `inferred`. Redeploy, return, or hold; holding costs carry fee once grace and free allowance
  run out, and adds free stock (see Mechanics). A return leaves free stock on raise, not on warehouse log, so a
  CSP can raise a return to clear the threshold, order, then cancel.
- **CSP return, system recalls, agent visit.** Detail screen: a CSP return shows "Only {days} days left
  to return" and the loss warning; a recall (carry-fee cap, or max-hold) shows only "Pickup by {date}",
  7 days from return start, not Asset Custody's window, though the same timeout and Path A charge apply
  (ISS-NBREC-183). The Netbox home's agent-visit strip lists every waiting Netbox with the loss warning,
  never days-left.
- **Cannot** schedule or see an agent visit, see how the warehouse logged the return, or cancel a recall or
  exit retrieval, except where a stale CSP-initiated return record remains (ISS-NBREC-40).
- **Returned.** "Returned to Wiom" only for a CSP-typed return (see Mechanics). A
  3PL or by-RA return closes custody and connection too, but its episode records lost, so the CSP sees it
  under Problem, not Returned.
- **Written off.** "No further charges will apply": true, write-off moves no money.
- **Lost after the retrieval timeout, charge collected.** Reversal comes from the CSP's scan or revert,
  a technician reinstall, or a rescue or recharge reviving the connection — never a warehouse return (ISS-NBREC-12). For Path B losses the app itself invites the
  scan refund (stage 6, ISS-NBREC-16).
- **Exiting CSP.** Held Netboxes, except one mid-recovery, go to retrieval at S5 and may be written off
  (see Mechanics).

### Customer
`implemented`. Takes no action here. Their record follows the legacy pickup record; after an NBREC-only
recovery they are not marked removed or archived. Their connection stays rescue-eligible, so a recharge
revives it with no Netbox bound in custody; a later warehouse return then cuts the live connection with no
message.

### Wiom Ops team
`implemented`. Wiom Hub's Asset Ledger lists custody records by state and offers "Mark as lost" for idle,
held or returning Netboxes. Filtered to Retrieval Pending it shows device,
CSP and days in state, never visit schedule or status. No screen shows return anomalies, dropped warehouse returns, or exits stuck at S5.

### Wiom agent and warehouse
`inferred`. The warehouse records only "returned by partner" or "by RA", never custody state; which an
agent collection carries is UNKNOWN (ISS-NBREC-184).

## 4. Mechanics and parameters

`implemented`.
- **Accept-All warehouse return.** Any state but `RETURNED` is accepted. Returner is explicit CSP/3PL if
  sent, else inferred: by-partner = CSP, by-RA = 3PL, **missing/unknown = CSP**. Every return sets custody
  `RETURNED` and deactivates the connection, whoever the returner. The episode's disposition follows returner
  type, not anomaly: `RETURNED` for CSP-typed, `LOST` for 3PL-typed (even a 3PL return of an already-`LOST`
  Netbox, flagged `THREEPL_RECOVERY`, not an anomaly); the disposition drives the CSP app's Returned or
  Problem bucket. 3PL from any other state
  is `THREEPL_ANOMALY`; CSP from `DEPLOYED` is `WRONGFUL_PICKUP`. Flags are stored, never read.
- **What a return does.** From `CUSTOMER_RECOVERY_PENDING` it completes the pickup task and pays the
  recovery payout, whoever returned it, only within 30 days of entering recovery (ISS-NBREC-13) — late, it
  pays nothing. From any other state (say `RETRIEVAL_PENDING` after a walk-in accept) it still completes
  any open pickup task, since TAS closes on every custody change to `RETURNED`, but pays nothing: Asset
  Custody sends no recovery confirmation and rejects TAS's echo (ISS-NBREC-45). From `LOST`/`WRITTEN_OFF`
  it reverses no charge (ISS-NBREC-12). It closes any carry-fee spell and deactivates any referenced
  connection.
- **Condition.** The custody record holds a condition classification (functional; minor, repairable or
  non-repairable damage) and a condition detail. Classifying accepts only `RETRIEVAL_PENDING`, `deliberate`:
  a guard comment calls it post-retrieval ops work that stops a CSP classifying an idle or held Netbox
  damaged. Audit actor "ops-team". Any damage tier moves the Netbox to `DAMAGED` (hard terminal) and closes
  its carry-fee spell; Compensation then charges the CSP holding custody at classification
  ([Stage 6](06-csp-money.md)). Nothing calls it (ISS-NBREC-163). A legacy generic "damaged" value also moves the
  Netbox to `DAMAGED` but is charged nothing. CSPs cannot declare damage anywhere (`deliberate`, [Stage 3](03-field-recovery.md) §5).
  The inventory system has its own uncalled defective flag, unsynced with custody: a precedent for a warehouse
  classification screen.
- **Inventory system on return.** Clears partner, customer and network links; sets `IN_WAREHOUSE`. A
  by-partner return raises the CSP's eligible limit only if the prior status wasn't in transit, warehouse or
  RTO-initiated (no status = eligible); by-RA never raises it and logs a loss against the CSP. The
  active-plan check on returns is off in code; per-Netbox errors are swallowed, yet the return message goes
  out regardless. Any other type does nothing.
- **Bridge and retrieval timeout.** One bridge call per Netbox; failures are logged and acknowledged, no
  retry, no dead-letter (ISS-NBREC-79). A sweep moves old `RETRIEVAL_PENDING` to `LOST`
  (`RETRIEVAL_TIMEOUT`, actor system) and prices Path A, ignoring initiator and any visit.
- **Write-off.** A second sweep moves old `RETRIEVAL_PENDING` to `WRITTEN_OFF`; both select the same
  population and date, so the shorter window wins (ISS-NBREC-122). It computes a figure no ledger takes and counts toward a per-CSP pattern whose breaches go unconsumed. Both
  sweeps need an external caller.
- **Cancel a return.** CSP-initiated only, while `RETRIEVAL_PENDING`; restores the earlier state and resumes
  carry fee. Its signals to the warehouse have no consumer (ISS-NBREC-134).
- **Exit** (stages: [Stage 1](01-start.md) §2). At S5 every Netbox with a legal edge, **including `DEPLOYED`**, moves to retrieval, skipping
  `CUSTOMER_RECOVERY_PENDING` (ISS-NBREC-37). Payment Settlement's "exit completed" on the same change writes
  off whichever are then in retrieval, a race whose order decides which (ISS-NBREC-188). The S5→S6 gate never passes (ISS-NBREC-190); the gateway's exit gate never fires
  (ISS-NBREC-194).
- **Connection end, free stock, two ledgers.** Nothing finalises a recovered connection except warehouse
  return of the same Netbox (ISS-NBREC-07), and nothing ever finalises a never-installed one (ISS-NBREC-231) — redeploy first, or never return, and it stays
  `PENDING_DEACTIVATION`. Ordering counts idle plus held Netboxes per type; at or above threshold the CSP is
  on the hoarding path (ISS-NBREC-187). Nothing syncs inventory with custody (ISS-NBREC-78).

| Parameter | Default | Who can change it | Effect |
|---|---|---|---|
| Retrieval window `max-retrieval-window-days` | no fallback; local 30; prod UNKNOWN | Engineering | `RETRIEVAL_PENDING` → `LOST`; days-left count |
| Write-off window `write-off-window-days` | no fallback; local 90; prod UNKNOWN | Engineering | `RETRIEVAL_PENDING` → `WRITTEN_OFF` |
| Displayed pickup date `retrieval-deadline-days` | 7, code default (gateway) | Engineering | "Pickup by {date}" on a system recall |
| Carry-fee grace `idle-threshold-days` | 7 fallback; local 30 | Engineering | When a recovered Netbox starts costing |
| Age limit `carry-fee-max-undeployed-days` | no fallback; local 45 | Engineering | Charged whatever the allowance |
| Carry-fee cap `carry-fee-hard-cap` | 25 fallback; local 1000 | Engineering | Cap, then system recall |
| Free-stock threshold `free-device-threshold-by-type` | 10 per type (prod yml) | Engineering | Hoarding path |
| Stock buffer `target-buffer-days` | 15 (prod yml) | Engineering | Hoarding-path order size |
| Pattern `pattern-threshold-failures` / `pattern-rolling-window-days` | no fallback; local 3 in 90 days | Engineering | Write-off pattern breach |

## 5. Deliberate or accidental

| Behaviour | Label | Code signal |
|---|---|---|
| Warehouse return is accept-all; anomalies flag, not reject; unknown returner defaults to CSP | deliberate | Comments: warehouse "physically accepts any returned device"; "flag, never reject"; default called "defensive" |
| 3PL return from recovery is "not a recovery" | deliberate | Comment says so; the episode records LOST |
| …yet pays the CSP the recovery payout | accidental | Handler emits the paid event without checking the returner it just flagged |
| Return deactivates any referenced connection, without waiting for the customer | deliberate | Comments: deactivate "for ANY return that still references a connection"; follow-up "must NEVER block the deactivation" |
| No customer follow-up exists | intent unknown | Only a log line claims one was raised |
| Warehouse return keeps the charge on a lost Netbox | deliberate for 3PL/by-RA; accidental for CSP-typed; intent unknown for written-off | A comment documents 3PL/by-RA as intended; other routes reverse the CSP-typed charge, this doesn't, uncommented; a separate comment calls write-off open |
| Recovered connection left `PENDING_DEACTIVATION` | accidental | Timer removal was deliberate; its named replacement, an inbound completion signal, has no producer |
| Retrieval starts only at S5 | deliberate | Comment: "device retrieval starts only at offboarding (S5)" |
| S5 includes `DEPLOYED`, skips recovery | intent unknown | Generic legal-edge test; no comment on either |
| Write-off right after S5; exit gate never passes | accidental | Two services race on one stage change; gate filters a field never sent |
| Timeout ignores initiator; write-off shadowed; write-off moves ₹0 | intent unknown | Sweeps select by state and date, two unlinked windows; Asset Custody and Payment Settlement comments contradict on the figure |
| Return signals with no consumer | accidental | Comment: warehouse "must abort" the pickup; nothing receives it |
| Bridge drops failures | intent unknown | Per-Netbox and outer catch-and-log, no rethrow, no comment on intent |
| Inventory active-plan check off; by-RA return logged as a CSP loss; gateway's 7-day pickup date | intent unknown | Respectively: commented out, no reason; no comment; a hard value beside the custody window |
| Past holder can start a return; internal-team recovery still opens carry fee | accidental | No holder comparison in gateway or custody (ISS-NBREC-191); "CSP never had custody" flag set and never read |

## 6. Exceptions and failure

`implemented` unless marked.
- **Exceptions.** Redeployed before the warehouse: the old connection stays open forever. A post-recovery
  recharge revives a connection the later return kills. A Netbox in recovery at CSP exit is skipped by exit
  retrieval and stays with the leaving CSP; `inferred`, it likely runs the retrieval clock out and goes lost
  against an exited CSP (ISS-NBREC-37).
- **Abuse openings.** A past holder can push the current holder's idle or deployed Netbox into retrieval and
  under the timeout (ISS-NBREC-191). Holding or leaving recovered Netboxes at customers changes free stock
  and ordering (`inferred`, ISS-NBREC-187). A returnerless return counts as CSP.
- **Partial completion and conflicting updates.** Warehouse holds the Netbox, custody doesn't know (bridge
  drop): it can go `LOST` and be charged on a shelf, its connection stays open, and one awaiting hand-back waits for the retrieval timeout and a Path A charge
  (ISS-NBREC-79). Inventory says returned while custody
  says idle, or the reverse (ISS-NBREC-78). The legacy record closes as picked by either bulk close, no
  customer steps or refund (ISS-NBREC-29, ISS-NBREC-215). Hub customer exit archives a customer whose custody still shows
  deployed (ISS-NBREC-33). Custody's
  "connection deactivated" flag reads closed from recovery start while the connection stays pending
  deactivation, so a custody reconfirm after recovery names no connection and closes nothing (ISS-NBREC-206).
- **Failure and recovery.** A dropped return needs a manual confirm-return (any state; no Hub screen).
  Sweeps not called: nothing times out or writes off, and exits sit at S5.
- **Who handles what the system cannot resolve.** Agent visits: UNKNOWN, outside readable code. Dropped
  or anomaly-flagged returns, revived-then-cut or open connections, ledger divergence, pattern breaches:
  **nobody**.

## 7. Work and cost today

`implemented` unless marked.
- **CSP.** Stores recovered Netboxes until an agent comes; bears carry fee and ordering effects; risks Path A
  if no visit comes; may be paid for a 3PL's return.
- **Wiom.** Pays for agent collection (cost UNKNOWN); loses Netboxes on dropped returns; counts recovered
  connections as open; forgoes write-off money.
- **Wiom Ops team** `inferred`. Reconciles custody, inventory and legacy records by hand, if at all; a
  dropped return needs an engineering call.
- **Truth owners.** Custody state, returner, anomaly, episode, sweeps, free stock, Netbox Risk Exposure:
  Asset Custody OS. Physical stock, partner limits: the inventory system.
  Connection end: Connection Lifecycle OS. Exit stages/gate: Exit OS. Exit write-off trigger: Payment
  Settlement OS. Customer removal/archival: customer backend and legacy system. Displays: gateway and CSP
  app.

## 8. Upstream and downstream

`implemented` unless marked.
- **Feeds this stage.** [Stage 3](03-field-recovery.md) (scan, report-unable, accept-customer-return);
  [Stage 4](04-proof-verification.md) (approval); the 30-day sweep; [Stage 5](05-reversal.md) (a
  post-recovery rescue is a custody no-op); [Stage 1](01-start.md) (exit, Hub customer exit); carry-fee
  recall; the warehouse.
- **Why the step exists** `inferred`. Wiom owns the Netbox, so recovery completes only once it's back in
  Wiom stock or earning on a new connection; the return closes custody, the CSP's exposure and the
  connection together. *Risk follows control* bites at the agent handover: the CSP is charged for a visit it
  cannot schedule.
- **Depends on its output.** [Stage 6](06-csp-money.md) (payout, Path A, ₹0 write-off, missing
  reversals); [Stage 7](07-customer-refund.md) (legacy close only); Netbox ordering, the deposit card,
  exit S6, CAEO, shifting and every count waiting on `DEACTIVATED`; re-dispatch of returned stock.

## 9. Issues here

LANDMINE marks hazards a solution must not rely on, extend or expose.
- ISS-NBREC-07 · Recovered connections stay open; a later return cuts a revived one.
- ISS-NBREC-12 · Warehouse return reverses no loss charge. LANDMINE.
- ISS-NBREC-13 · 3PL return of a recovering Netbox pays the CSP. LANDMINE.
- ISS-NBREC-29, -215 · Two legacy bulk closes mark "picked" with no customer steps. LANDMINE (-29).
- ISS-NBREC-33 · Hub customer exit archives a customer still holding the Netbox. LANDMINE.
- ISS-NBREC-37 · Recovering Netboxes skipped by the exit retrieval.
- ISS-NBREC-55, -128 · Recovered and internally recovered Netboxes start a carry-fee spell. LANDMINE.
- ISS-NBREC-75, -76 · Legacy record never reconciled; legacy chain may not run.
- ISS-NBREC-78 · Inventory system and Asset Custody keep separate ledgers.
- ISS-NBREC-79 · Bridge drops returns; a warehoused Netbox can go lost. LANDMINE.
- ISS-NBREC-122 · Write-off sweep shadowed by the retrieval timeout.
- ISS-NBREC-123 · "Cleared" write-off figure no ledger held.
- ISS-NBREC-134 · Return-requested signal misses most returns, no consumer.
- ISS-NBREC-163 · Internal recovery, late recovery and damage classification uncalled.
- ISS-NBREC-167 · Enum values never written (inventory written-off, transfer triggers).
- ISS-NBREC-183 · Retrieval timeout can charge a Netbox needing an agent visit, recalls included. LANDMINE.
- ISS-NBREC-184 · Agent handover; return type for agent collections unknown.
- ISS-NBREC-187 · Recovered Netbox counts as free stock.
- ISS-NBREC-188 · S5 retrieval followed by mass write-off; pulls deployed Netboxes. LANDMINE.
- ISS-NBREC-190 · Exit custody gate never passes. LANDMINE.
- ISS-NBREC-191 · Past holder can start a return of another CSP's Netbox. LANDMINE.
- ISS-NBREC-194 · Gateway exit gates never fire. LANDMINE.
- ISS-NBREC-206 · Custody's "connection deactivated" flag says closed while the connection is open.
- ISS-NBREC-228 · Archival can put a waiting refund out of the customer's reach.
- ISS-NBREC-231 · Never-installed connections stay pending deactivation, listed as closing, forever.

## 10. Known vs assumed

- **Implemented:** sections 2, 4, 5, section 3 copy. **Inferred:** CSP trade-off; agents' view; manual
  reconciliation.
- **UNKNOWN:** who the agents are, who schedules visits and whether they come inside the window; prod retrieval and write-off windows and whether either sweep is called; the
  publisher of the legacy pickup feed into the inventory system; whether exits ever reach S6; who calls the
  NBREC customer-completion route.
- **Open questions.** Should a warehouse return reverse a loss charge when the CSP is the returner? (3PL/by-RA
  already keeps it, by design.) Should a recovered connection close at recovery? Should a recall or exit
  retrieval be chargeable on timeout? Which ledger is the Netbox truth for stock and partner limits?
