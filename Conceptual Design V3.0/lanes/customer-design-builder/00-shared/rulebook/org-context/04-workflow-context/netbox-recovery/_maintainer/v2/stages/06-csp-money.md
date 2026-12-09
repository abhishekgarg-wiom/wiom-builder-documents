# Stage 6 · CSP money: payout, non-recovery charge and reversals

DRAFT, not LOCKED · as of 2026-10-01 · read with `USING-WORKFLOW-CONTEXT.md`. A section label applies to every claim in it unless a claim carries its own.

## 1. What this stage is

`implemented`. Starts when a custody outcome has money consequences for the CSP; ends when the payout is
credited or skipped and each charge is collected, reversed, uncollectable, under review, or still open.
**Asset Custody OS** records what happened to the Netbox, **Compensation OS** decides amounts, **Payment
Settlement OS** holds the dues and moves money, and notification sends CleverTap pushes.

| Entry (custody fact) | Money consequence |
|---|---|
| Netbox leaves `CUSTOMER_RECOVERY_PENDING` for `IDLE` (pickup scan, custody scan) or `RETURNED` (warehouse) | Recovery payout, local ₹50 |
| `LOST` with reason `NOT_RECOVERED_FROM_CUSTOMER` (report-unable or the 30-day sweep) | **Path B**: flat ₹200 from CSP Security Deposit (`CUSTOMER_NONRECOVERY`) |
| LOST for any other reason (CSP loss declaration, Wiom Ops mark-lost, retrieval timeout) | **Path A**: age-band price, wallet first (`CUSTODY_LOSS`) |
| Recovered Netbox IDLE past grace | Carry fee |
| A LOST Netbox found, rescued, reinstalled or self-reverted | Reversal, by one of two routes |
| Exit S4 (execution) | Wallet to settling (`SETTLING`); whole available balance debited as exit tranche 1 (ledger only; disbursement UNKNOWN); withdrawals blocked; collection stops |
| Exit S5 (offboarding) | Deposit released as tranche 2 (ledger only, dues not netted); wallet closed (`CLOSED`) |
| Warehouse return of a Netbox no longer in `CUSTOMER_RECOVERY_PENDING` while a pickup task is open | Task COMPLETED, ₹0, no ledger or processed-event row (ISS-NBREC-09) |

## 2. Normal path

`implemented`.
1. **Recovered.** Asset Custody confirms recovery with a method. Compensation pays for CSP pickup, a
   customer hand-back (`CUSTOMER_RETURN`: accepted, but no app, Hub or gateway flow sends it) and warehouse return; internal-team methods get ₹0, as does a
   confirmation past the payout window when the entry time is known.
2. Liability auto-adjust, computed on the gross credit, discharges outstanding liability, carry-fee overflow
   included, so the ₹50 can be partly or wholly absorbed.
3. **Not recovered (Path B).** Compensation prices ₹200. Payment Settlement creates a PENDING due, chargeable
   after the cool-off, dated to the first cadence date after the later of that and its creation.
4. On that date, if the CSP Security Deposit covers the whole amount, it is deducted and the due SETTLED;
   otherwise nothing is taken and the date rolls to next cadence date.
5. **Path A.** max(full cost × age-band rate, ₹300 floor) after its own cool-off, from wallet; the rest
   becomes a loss excess taken from later credits. Path A and damage settle before Path B in a cycle
   (`deliberate`: a comment's ordering rule).
6. **Found again.** A custody scan reverses through the reconfirm route; rescue, recharge reclaim, reinstall or
   self-revert through the reversal-request route (section 4).

## 3. Experience

### CSP (owner and Admins)
- **Promised** `implemented`. The pickup detail: bring the Netbox back on time and get {amount} immediately,
  or lose ₹200 from the Security Deposit. The reward
  line shows "-" at the display deadline, in photo review and after a final rejection while still earnable;
  the Netbox-tab detail promises it on another window
  (ISS-NBREC-89, -199); an unreadable Compensation shows a built-in ₹50 (ISS-NBREC-198).
- **Decision** `inferred` framing. Recover, report unable (the sheet says "Wiom will handle it", ISS-NBREC-05),
  or let the window run; each option's money and ordering cost is in core mechanic 4 (ISS-NBREC-187).
- **On recovery** `implemented`. "{amount} has been added to your wallet" appears before Compensation decides,
  always a hard-coded ₹50: the app ignores the configured amount, as does the photo-approval dialog
  (ISS-NBREC-118). The wallet shows the payout as its own full-amount "Router pickup" row
  (ISS-NBREC-116), then an "old dues paid" row; only the balance moves net. Only pickup-method payouts push (ISS-NBREC-117); the tap stays on
  Home (ISS-NBREC-192).
- **Where the CSP can check** `implemented`. Wallet: a recovery filter; a payout row shows the Netbox id and a
  "pickup confirmed" time that is payout time (ISS-NBREC-219). Earnings: a monthly pickup block, no per-Netbox line.
- **After a loss** `implemented`. The Netbox tab's "Netbox pickup" card lists Path B dues, not tasks: upcoming
  (dated, urging collection even when the deposit cannot cover it, ISS-NBREC-50) and deducted. The deduction
  breakdown adds "scan it to get your deducted security deposit refunded". Both invite the scan-refund route
  (ISS-NBREC-16). The Netbox detail never shows ₹200 and keeps offering "found it", which
  fails once collected (ISS-NBREC-177).
- **Money moves** `implemented`. One batch push per path per cycle; top-up requests repeat every cadence
  (ISS-NBREC-124).
- **Lost Netbox found** `implemented`. The scan route pushes "refund scheduled" to a pocket chosen from loss
  reason, even when the due goes to manual review (ISS-NBREC-87). Rescue, recharge, reinstall and self-revert
  reversals are silent.
- **Cannot see.** Why a payout was ₹0; manual review; go-live state; a due that never collects.

### Technician
`implemented`. Earns nothing here (no money record names a member); the Technician's app shows "pickup complete" with no amount.

### Wiom Ops team
`implemented`. Touches money only through "Mark as lost" in Wiom Hub (Path A quote and confirm, recording a
named Hub user and a remark, unverified, ISS-NBREC-59; never for a recovering Netbox, ISS-NBREC-155) and Blocked-pickup correction (re-stamps ₹200, reverses nothing,
ISS-NBREC-11). No Hub screen shows a CSP's dues or go-live date. Without a commissioning date, the dialog
promises a manual review; band 1 is priced at once (§5).

## 4. Mechanics and parameters

`implemented`.
- **Payout gates.** Method, and the window only when the entry time is present: it applies on the custody-scan
  and warehouse routes, skipped on the TAS confirm (main pickup) and internal routes (ISS-NBREC-47). No posture,
  fraud-hold or exit check (ISS-NBREC-125). Dedup is per event (Netbox id + a fresh event id): re-entry earns
  again (ISS-NBREC-115). No recovery-spell id exists; custody's episode spans dispatch to warehouse return and
  can hold several spells, so once-per-spell needs a new id stamped on entry to recovery. A ₹0 decision (unknown method, internal method, missed window) writes no
  ledger row or event, only a processed-event record: in data, a processed recovery with no ledger credit,
  reason lost.
- **Traceability.** Ledger row and wallet remarks carry the Netbox id, never a task or member; no per-task or
  per-Netbox payout read.
- **Which amount.** One Compensation value, loaded at service start; the reward line reads it per request,
  so they agree except under the ₹50 fallback (ISS-NBREC-198).
- **Path B collection.** Security Deposit only, all or nothing, no wallet fallback, no attempt cap. Each
  attempt first requests a top-up if it would drop the deposit below minimum, even if it then fails (intent unknown: no comment).
- **Go-live gate.** No go-live date: due PENDING, undated. Due created before go-live: never collectable. A
  self-heal pass dates or closes dues once go-live is set, moving dates only forward.
- **Path A.** Unknown Netbox type: no charge, permanently (ISS-NBREC-14). Missing or future commissioning date:
  band 1.
- **Damage.** Graded charges (₹150, ₹300, or ₹200 for non-repairable, the Path B value, ISS-NBREC-120) exist but
  are unreachable today (ISS-NBREC-163).
- **Two reversal routes.** The scan route acts only from LOST, on the newest PENDING or SETTLED due for
  Netbox, unfiltered by CSP or category (ISS-NBREC-16): PENDING → REVERSED; collected → back to its source,
  wallet refunds then swept by auto-adjust; unknown source → manual review. The reversal-request route filters
  correctly, without sweeping (ISS-NBREC-15). Self-revert without a scan works only before deduction.
- **Governed corrections outside NBREC.** No rule takes back a recovery payout. Two manual tools can move CSP
  money: Finance's adjustment batch (`ADHOC_ADJUSTMENT`, Wiom Hub's CSP Payout Book; maker, checker and Finance
  approval with identities and a reference document) can credit or debit any CSP's wallet (direction fixed per registered program
  reference; a debit floors at 0, the shortfall becoming a liability) or debit the deposit.
  Enforcement OS's FPV raise holds wallet money (blocking withdrawals), then deducts on a confirmed violation or
  releases, with a CSP contest. Neither is wired to NBREC; whether a recovery-payout program reference is registered (they are set at runtime) is UNKNOWN.
- **Not reversed by** warehouse return (ISS-NBREC-12), Netbox-tab accept-return action (ISS-NBREC-09),
  Blocked-pickup correction (ISS-NBREC-11), or a CSP mismatch on rescue or recharge (ISS-NBREC-54). Write-off
  moves ₹0 (ISS-NBREC-48).
- **Exit.** At S4 the wallet's balance leaves as tranche 1 and withdrawals stop; at S5 the deposit is
  released without netting dues (ISS-NBREC-52) and the wallet closes. Both tranches are ledger entries; the
  only bank-payout call in code is the withdrawal path. Recovery payouts confirmed before S4 leave in tranche
  1; any credited after S4 are stranded (ISS-NBREC-232). Abort is possible only before S4, never for an
  integrity exit ([Stage 1](01-start.md) §2). Reconciliation skips an exiting CSP; Exit OS ignores any
  residual (ISS-NBREC-189).
- **Carry fee on recovered Netboxes.** A fresh spell from recovery, oldest charged first, internal-team
  recoveries included (ISS-NBREC-55, -56, -128).

| Parameter | Default | Who can change it | Effect |
|---|---|---|---|
| Recovery payout `recovery-payout-amount-paise` | no fallback; local ₹50; prod UNKNOWN | Engineering (Parameter Store) | Payout; reward line |
| Payout window `recovery-max-window-days` | 30, code default | Engineering | Late confirmation gets ₹0 |
| Path B flat charge | ₹200, code default; no config key set | Engineering | Charged; also non-repairable damage |
| Path B shown `customer-non-recovery-sd-deduction-paise` | ₹200 (prod yml) | Engineering | Shown (ISS-NBREC-53) |
| Cool-offs `nonrecovery-cool-off-days` / `custody-loss-cool-off-days` | no fallback; QA 0 / 7 | Engineering | Delay before chargeable |
| Loss cadence `loss-cadence-days-of-month` | no fallback; prod UNKNOWN | Engineering | Collection dates (ISS-NBREC-159) |
| Deposit minimum `sd-absolute-minimum-paise` | ₹20,000, code default | Engineering | Top-up trigger |
| Path A band rates, full costs; floor | no fallback, prod UNKNOWN; ₹300 code default | Engineering | Path A amount |
| CSP go-live `go_live_at` | none | Wiom Ops team, direct database update, no tool | Dues dated or never collectable |
| TDS flags | off, code default; prod UNKNOWN | Wiom Ops team, after finance confirms | Register entry per credit; withheld later in one batch (ISS-NBREC-127) |
| Retrieval window `max-retrieval-window-days` | no fallback; local 30 | Engineering | Retrieval timeout, then Path A |
| Carry-fee grace / age limit / rate | 7 fallback / no fallback / no fallback | Engineering | Carry fee |

## 5. Deliberate or accidental

| Behaviour | Label | Code signal |
|---|---|---|
| Compensation decides, Payment Settlement collects | deliberate | Comment: a liability record, not a deduction |
| Liability auto-adjust on every new credit, payout included | deliberate | Comments: refunds skip it as "not new income" |
| Path B flat, not age-based | deliberate | Comment: operational friction, not replacement economics |
| Path B deposit-only, all or nothing | deliberate | Comment: never touches wallet; partial take would desync ledgers |
| Per-category cool-offs | deliberate | Comment states each category's value |
| Pre-go-live dues never collect; dates only move forward | deliberate | Comment: never-collectable is terminal, never revisited |
| Unknown Netbox type not priced | deliberate refusal; intent unknown for the silent drop | Comment: never guess a cost; nothing queues the case |
| Undated Netbox priced at band 1 | deliberate | Comment records the amendment; Hub tells Ops it awaits review (§3) |
| Self-revert only before deduction | deliberate | Guard comment names Payment Settlement sole source of truth |
| Unknown refund source → manual review | deliberate | Comment: flag for a human rather than guess |
| No resolver for manual review | intent unknown | No code leaves that status |
| Payout push only for pickup method | deliberate | Filter comment cites a spec rule (ISS-NBREC-117) |
| Payout to the CSP whoever did the pickup | deliberate | App comment: reward popup is owner-facing; no money record names a member |
| Reconciliation skips an exiting CSP | deliberate | Comment: exit settlement supersedes the cycle |
| Exit releases the deposit without netting dues | accidental | Residual read excludes dues; Exit never stores it |
| TDS flags off | deliberate rollout gate | Comment: flipped only after finance confirms classification |
| Write-off ₹0 | intent unknown | Two services' comments contradict |
| Other section 9 defects (payout window, wallet label, wrong due) | accidental | Code contradicts its own rule |

## 6. Exceptions and failure

`implemented` unless marked.
- **Exceptions.** Deposit below ₹200: the due rolls every cadence, top-up pushes repeat, nothing escalates. No
  wallet record: no attempt, no roll (ISS-NBREC-124). No go-live date: undated; set go-live forward and due
  becomes never collectable (ISS-NBREC-51).
- **Abuse openings.** Recovery-confirmation endpoints credit whichever CSP and method the caller names
  (ISS-NBREC-20); internal mark-lost and Blocked-pickup endpoints authenticate nobody (ISS-NBREC-59). A past
  holder can self-revert, leaving the real holder's charge (ISS-NBREC-61), or declare loss from recovery and be
  priced Path A (ISS-NBREC-10). A CSP keeping its deposit below ₹200 escapes Path B but loses Netbox ordering.
- **Partial completion.** A loss with no due for an unknown type (ISS-NBREC-14); a Blocked-pickup confirm
  raising no task, only a log (ISS-NBREC-112).
- **Conflicting updates.** Custody "clears" a liability no ledger held (ISS-NBREC-123); a 3PL return pays
  ₹50 under a LOST disposition (ISS-NBREC-13); the scan route
  can refund twice or to the wrong CSP (ISS-NBREC-16); damage dues refund to wrong pocket (ISS-NBREC-17).
- **Failure and recovery.** Schedulers off: no 30-day LOST, no Path B charge; switching them on charges every
  overdue Netbox in one sweep (ISS-NBREC-01, -34). An unknown method's ₹0 cannot be replayed.
- **Who handles what the system cannot resolve.** Manual-review dues: code intends Wiom Finance to
  review them; no tool exists (`inferred`: someone with database access). Uncollectable Path B dues, open dues at exit, a double ₹200 after Blocked pickup, CSP-mismatch
  charges, charges kept after a warehouse return: **nobody**. Wrongly paid payouts: no rule; Finance can debit
  manually through the adjustment batch. Wrongly unpaid payouts: Finance can credit through it (§4). Payouts
  after exit S4: credited, never payable (ISS-NBREC-232); **nobody**.

## 7. Work and cost today

`implemented` unless marked.
- **CSP.** Gains ₹50 per paid recovery, less auto-adjusted liability; risks carry fee and the hoarding block;
  an open pickup holds an ordering slot. Loses ₹200 from the deposit (Path B) or the age-band value from the wallet (Path A).
- **Wiom.** Pays ₹50 per paid recovery, 3PL returns and repeat spells included; forgoes ₹200 through deposit,
  go-live and exit gaps.
- **Wiom Ops team.** Sets go-live by database update; flips TDS; manual review and Blocked-pickup clean-up
  happen outside any tool (`inferred`).
- **Truth owners.** Recovery fact and method: Asset Custody OS. Payout eligibility and amount, loss pricing:
  Compensation OS. Dues, collection, reversals, deposit and wallet ledgers, top-up, exit tranches, go-live:
  Payment Settlement OS. Exit financial status: Exit OS. Pushes: notification (choice), CleverTap
  (copy, UNKNOWN). Displays: gateway and CSP app. Carry fee: Asset Custody OS (units), Compensation OS (rate).

## 8. Upstream and downstream

`implemented` unless marked.
- **Feeds this stage.** Stage 1 (entry stamps ₹200 display, starts clock); stage 3 (scans, report-unable, loss
  declaration); stage 4 (approval pays); stage 5 (reversals); stage 8 (warehouse return, retrieval timeout,
  write-off, exit); the Blocked-pickup correction.
- **Why the step exists** `inferred`. The payout rewards bringing the Netbox back; Path B makes a lapsed
  pickup cost something. *Risk follows control* bites here: the CSP is charged for outcomes it may not
  control (customer refusal, an agent who never comes, ISS-NBREC-183).
- **Depends on its output.** The CSP Security Deposit (Netbox ordering affordability, deposit card); the
  wallet; exit settlement and re-entry; TDS registers; payout analytics (ISS-NBREC-114, -116).

## 9. Issues here

LANDMINE (L) marks hazards a solution must not rely on, extend or expose.
- **Charges:** ISS-NBREC-05 (L) report-unable is an immediate loss and ₹200 due · ISS-NBREC-10 (L) declared loss
  Path A · ISS-NBREC-11 (L), -49, -112, -157 Blocked pickup · ISS-NBREC-14 (L), -121 pricing gaps · ISS-NBREC-163
  damage unreachable · ISS-NBREC-50, -124 all-or-nothing · ISS-NBREC-51 no go-live · ISS-NBREC-53, -120 shown vs
  charged · ISS-NBREC-177 detail hides ₹200 · ISS-NBREC-183 (L) Path A during a Wiom-side wait.
- **Reversals:** ISS-NBREC-12 (L) warehouse return reverses nothing · ISS-NBREC-15 (L) routes differ ·
  ISS-NBREC-16 (L) wrong due, paid twice · ISS-NBREC-17 (L) wrong pocket · ISS-NBREC-54 (L) CSP mismatch ·
  ISS-NBREC-61 (L) past holder's self-revert · ISS-NBREC-87, -131, -132 refund messages.
- **Payout:** ISS-NBREC-09 (L), -126 returns that pay nothing · ISS-NBREC-13 (L) 3PL return pays ·
  ISS-NBREC-20 (L) endpoints trust the caller · ISS-NBREC-47 (L), -115, -125 gates · ISS-NBREC-58 live amounts
  UNKNOWN · ISS-NBREC-89, -198, -199 reward line · ISS-NBREC-114, -116 connection and label · ISS-NBREC-117,
  -119 pushes · ISS-NBREC-118 "added" always ₹50 · ISS-NBREC-192 push tap · ISS-NBREC-219 payout time.
- **Other:** ISS-NBREC-01, -34 schedulers (rollout gate) · ISS-NBREC-187 ordering slot · ISS-NBREC-48, -123
  write-off · ISS-NBREC-52 (L), -189 (L), -232 (L) exit · ISS-NBREC-55 (L), -56, -57, -128 (L), -129, -130 carry fee ·
  ISS-NBREC-59 (L) unauthenticated endpoints · ISS-NBREC-127 TDS · ISS-NBREC-155 Hub mark-lost gap ·
  ISS-NBREC-159 cadences · ISS-NBREC-168 debug screens.

## 10. Known vs assumed

- **Inferred:** the CSP's decision framing; who works manual review today. All else here is `implemented`.
- **UNKNOWN:** how exit tranches reach the CSP's bank; live payout amount, cadence, cool-offs, band rates, carry-fee rate and TDS flags; whether
  30-day sweep runs in prod; push copy; how many CSPs lack a go-live date; whether anyone works manual review.
- **Open questions.** Should a 3PL or Wiom-agent return clear the CSP's charge? Should Path B fall back to
  wallet, cap attempts or escalate? Should exit net open dues, and where should a post-S4 recovery payout go? Who owns a LOST Netbox's charge when connection
  moves to another CSP? Is a second ₹50 intended after a legitimate re-churn re-entry, and after a Blocked-pickup re-entry? Should a disputed payout be corrected through the adjustment batch or FPV, and on what evidence?
