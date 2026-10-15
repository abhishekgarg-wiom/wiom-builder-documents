# Payment Settlement OS — v3.4.1 (Locked) + Amendments Merged
### Draft for human review and locking — prepared by Agent 12.10

> **What this document is:** the current locked Payment Settlement OS doc (v3.4.1, locked
> 2026-04-14), merged with the amendment found for this OS in `working_amendments/`, in the
> doc's own original section format (§1–§13 + Appendices) — not a review report. Every
> place where the locked text and the amendment don't cleanly combine, or where this agent
> cannot determine the right call from source content alone, is marked inline with **[FOR
> HUMAN REVIEW — see #N]** and listed at the end. Nothing ambiguous has been silently
> resolved, and nothing pending has been treated as merged.
>
> Sources: Agent 1.10 (locked doc read, 2026-05-30 commit check, content as of v3.4.1) and
> Agent 2.10 (amendment mapping, confirmed by content + commit-date checks, 2026-09-07).
> This agent does not re-read source repos itself and does not use Agent 4.10's OSTF-rubric
> review as an input.

---

## Human Reviewer 1 — Feedback for Review (added 2026-09-10, before locking)

The points below are Vaibhav's first-pass review of this draft. Please read these alongside
the agent's own **[FOR HUMAN REVIEW — see #N]** markers throughout the document and the
consolidated list at the end — several of these directly overlap with, correct, or override
specific numbered items below (cross-references noted where applicable).

1. **SD-empty scenario is undefined.** If there's no money in the Security Deposit wallet
   when a deduction is due, does the shortfall get recorded as an SD liability? Nothing in
   this OS currently addresses this. (Relates to #5, #7, #10 below.)
2. **Missing ledger entry type.** The canonical wallet ledger entry-type enum (§4.4) is
   missing an `ADHOC` entry type — needs to be added.
3. **Correction to the CSP-caused-loss path (§4.4).** This should be wallet → payout →
   **liability**, not wallet → payout → SD. A CSP-caused loss (device lost/damaged by the
   CSP) should never touch the Security Deposit at all. This corrects the current text of
   §4.4, which describes CSP-caused loss as settling from the wallet consistent with the
   existing waterfall (implying SD as an eventual backstop).
4. **Remove the top-up-or-breach mechanism entirely.** The proposed flow (notify CSP of an
   SD shortfall, give a grace period, then automatically force the breach) should not be
   built. (Directly affects §4.4, §4.6, §5, #7, #10, #11 below — all reference this
   mechanism and will need to be revisited if it's removed.)
5. **No treatment of SD liability anywhere in this OS.** Payment Settlement OS does not say
   what happens when a deduction is due but the SD does not have the funds to cover it —
   where does that pending amount get recorded, and when does it get executed? This needs
   to be explicitly defined. (Relates to #1 above.)
6. **Missing entry type in Compensation OS.** A "lost" entry type does not currently exist
   in Compensation OS — needs to be checked and added if this OS's design depends on it.
7. **Correction to the intended event flow for a lost device.** The "lost" event should go
   to Compensation OS first; Compensation OS is what tells Payment OS which entry type to
   deduct under. Payment OS should not be deciding this on its own.
8. **Ownership split for SD credit/debit.** The Security Deposit wallet credit and debit
   entries (including the value/amount) should be decided and emitted by Compensation OS.
   Payment OS should only execute whatever Compensation OS sends it, consistent with §2's
   "Payment OS moves money, it does not decide money" boundary — it should not be deciding
   SD amounts or entry types itself.

---

## §1 — Objective

Payment Settlement OS executes immediate wallet mutations from upstream credit/debit
events and manages withdrawal to CSP bank accounts. It enforces freeze (release gating),
executes deterministic exit settlement in tranches, and reconciles asset and enforcement
impacts as finalized upstream signals. It does **not** compute entitlement, interpret SLA,
or decide eligibility.

**One-line lock:** "Payment OS moves money. It does not decide money."

**[FOR HUMAN REVIEW — see #1]** The locked doc's own prose shorthand is "Payment OS"
throughout, but the canonical company-wide name for this OS is "Payment Settlement OS."
This inconsistency exists in the locked text itself, not introduced by any amendment —
carried forward here unchanged pending a house-style decision (rename the shorthand
throughout, or formally register "Payment OS" as an accepted short form).

*No amendment touches this section.*

## §2 — Scope & Boundary

**Does (in scope):** immediate wallet credit/debit, liability ledger, withdrawal with
single-balance model + gate, freeze/hold driven by Compensation posture, entitlement
↔ wallet reconciliation, exit settlement tranches, deposit ledger, write-off processing
(`ASSET_LIABILITY_SETTLED`), `POST_EXIT_RECOVERABLE_DUE`, audit trail, CSP bank account
entity.

**Does NOT (out of scope):** compute entitlement, interpret SLA, decide bonus
eligibility/tier, alter rate card, decide routing, run collections, apply discretionary
corrections, write back to Compensation OS, or batch credits.

*No amendment touches this section as a boundary statement. See §4 for how the pending
Security Deposit amendment introduces a new debit path that stays within this boundary
(Payment OS still only executes a generic debit; it does not decide *why* a loss
occurred).*

## §3 — Primitives Implemented

- **P4 — Risk Centralization**
- **P6 — Pattern-Based Enforcement**
- **P8 — Role-Appropriate Visibility**
- **E1 — No Retroactive Changes**
- **E2 — No Discretionary Deductions**
- **E3 — No Invisible Starvation**
- **F1 — Income Predictability**
- **F4 — Transparency**

*No amendment touches this section.*

## §4 — States

### §4.1 — Wallet States

- **Compensation-posture-driven states:** `ACTIVE`, `HOLD`, `FROZEN` — mirror Compensation
  OS posture (`FULL`/`BONUS_SUSPENDED`, `FINANCIAL_HOLD`, `PAYOUT_FROZEN` respectively).
- **Exit-driven states:** `SETTLING` (entered on `EXIT_TRIGGER_TRANCHE_1` /
  `EXIT_STAGE_CHANGED`), `CLOSED` (entered on `EXIT_COMPLETED`). `SETTLING` is irreversible;
  only `EXIT_COMPLETED` moves a wallet to `CLOSED`.

**[FOR HUMAN REVIEW — see #2]** See §7 — the locked doc itself states Payment OS does not
actually emit or receive a well-defined `EXIT_COMPLETED` signal (RECON FIX-CRIT-024). The
`CLOSED` transition described here depends on a signal whose source is currently
undefined.

### §4.2 — Single Balance Model

`WALLET_BALANCE` (v3.0) — replaced the earlier three-balance / `RESERVED_FOR_SETTLEMENT`
model.

### §4.3 — Withdrawal Window & Caps

Fixed days only (`P_PA_WITHDRAWAL_DAYS` / P175), per-day cap
(`P_PA_MAX_WITHDRAWALS_PER_DAY` / P176), gate evaluated after all higher-priority debits.

### §4.4 — Wallet Mutation Priority Order (v3.0)

| Priority | Mutation |
|---|---|
| 1 | Liability auto-adjust |
| 2 | Carry fee / FPV |
| 3 | Withdrawal |
| 4 | Cross-ledger transfer |

Credit-before-debit rule applies within an execution window (one atomic per-CSP
transaction).

**Wallet ledger entry types (canonical enum):** `BASE_PAYOUT`, `BONUS_CREDIT`,
`CARRY_FEE`, `LIABILITY_AUTO_ADJUST`, `NETBOX_SECURITY_DEDUCTION`, `FPV_DEDUCTION`,
`FPV_RELEASED`, `INTERVENTION_CREDIT`, `WITHDRAWAL`.

**PENDING (SD Amendment 3 — Payment & Settlement, split-waterfall variant — not yet
merged):** the amendment introduces a loss-settlement waterfall that is *fault-dependent*
rather than a single order applied to every loss:

- **CSP-caused loss** (device lost or damaged by the CSP): settles from the CSP's
  **wallet first**, consistent with the existing priority order above.
- **Customer-caused non-return** (`NOT_RECOVERED_FROM_CUSTOMER`): settles **directly from
  the Security Deposit**, skipping the wallet entirely, with a top-up-or-breach path if
  the deduction pushes the Security Deposit below its floor.

Per Agent 2.10's mapping: two drafts of this amendment were added in the same commit
(2026-05-30) and genuinely conflicted (a single universal wallet→payouts→SD waterfall vs.
this fault-dependent split). The user resolved on 2026-09-07 that the **split-waterfall
draft is authoritative**; the single-waterfall draft should be disregarded. This resolution
picks the correct *design intent* — it has not yet been formally merged into a locked
version of this OS, and the mechanical detail of how it plugs into this section (new ledger
entry type name, exact debit/credit pairing, and update to the priority-order table above)
is not fully specified in the sources available to this agent.

**[FOR HUMAN REVIEW — see #3]** The amendment's Security-Deposit-first path for
customer-caused non-return does not correspond to any existing entry in the canonical
wallet ledger entry-type enum above, and it debits the *deposit* ledger rather than the
*wallet* ledger — it may belong more naturally as an addition to §4.6 (Cross-Ledger
Transfer) or as a new §4.6a, rather than as a wallet mutation-priority row. Confirm the
correct home section and the new entry-type name(s) before merging.

**[FOR HUMAN REVIEW — see #4]** Whether the ₹200 flat charge is applied "regardless of CSP
effort" (per the companion Compensation OS amendment, `SD_Amendment_2_Compensation.md`,
invariant `INV-CS-SD-05`) is a Compensation OS determination that Payment OS simply
executes as a generic debit instruction. It is not established in either source document
whether Payment OS needs a new interface event to read this charge (see §7), or whether it
already arrives through an existing Compensation-routed credit/debit event.

### §4.5 — Withdrawal Lifecycle

Synchronous, atomic debit-execute-or-rollback. Two terminal outcomes only: `COMPLETED` /
`FAILED`. No `INITIATED` reservation state. No automatic retry.

### §4.6 — Cross-Ledger Transfer (Wallet → Deposit)

Gated on wallet state = `ACTIVE`. Atomic. Produces `NETBOX_SECURITY_DEDUCTION` (wallet
debit) + `SECURITY_FROM_WALLET` (deposit credit).

**[FOR HUMAN REVIEW — see #5]** If the pending Security Deposit amendment (§4.4) is merged
here, this section would need a new, opposite-direction flow — a **deposit debit** for
customer-caused non-recovery, plus the top-up-or-breach path when that deduction pushes the
deposit below its floor. This is not a simple extension of the existing wallet→deposit
transfer described above; it is a new mechanism that this agent cannot specify from source
content alone (gating conditions, atomicity guarantees, and the floor-breach consequence
are not detailed in Agent 2.10's mapping).

### §4.7 — Exit Settlement

Write-off (`ASSET_LIABILITY_SETTLED`) satisfies the Tranche 2 custody gate as an
alternative to `RETURNED` status. `POST_EXIT_RECOVERABLE_DUE` records any residual when
Exit OS forces S6 at the P36 cap before settlement completes.

### §4.7a — Wallet Entity

**[FOR HUMAN REVIEW — see #6]** This is an open item already flagged inside the locked doc
itself (RECON FIX-CRIT-028), not introduced by this review or by any amendment: the Wallet
Entity's field list and status enum omit `HOLD` and `SETTLING` from §4.1, and the locked
doc marks this `[REQUIRES HUMAN DECISION]`. Still unresolved as of this draft.

### §4.8 — CSP_BANK_ACCOUNT Entity

0 or 1 `ACTIVE` account per CSP. Owner-only add/change/deactivate. Withdrawal uses whichever
account is `ACTIVE` at withdrawal time (no cycle binding).

*No amendment touches this section.*

### Financial Instruction Model (v2.0)

Payment OS is reason-agnostic: it executes a generic `debit(target_ledger, amount)`, the
`reason_code` is recorded for audit only and never alters logic. This model is what allows
the pending Security Deposit amendment (§4.4) to be expressed as "just another debit
instruction with a different `target_ledger` and `reason_code`" rather than as new decision
logic inside Payment OS — the *decision* of which ledger to hit for which fault-type still
originates upstream (Compensation OS / Asset Custody OS), consistent with §2's boundary
that Payment OS does not decide money, it moves it.

## §5 — Parameters

- Liability auto-adjust = 100% of incoming credit until liability = 0.
- Non-negative wallet (floor ₹0).
- No interest / penalty multiplier.
- Tranche 1 = wallet balance post final liability auto-adjust.
- Tranche 2 = deposit refund minus asset recovery liabilities.
- Max settlement window = P36 (forced S6 at expiry).
- `P_PA_WITHDRAWAL_DAYS` (P175).
- `P_PA_MAX_WITHDRAWALS_PER_DAY` (P176).
- `P_PA_RECONCILIATION_SCHEDULE` (P202, daily 02:00 Asia/Kolkata).

**PENDING (SD Amendment 3, split-waterfall variant):** introduces a Security Deposit
**floor** concept for the customer-caused non-return path (the deduction cannot silently
push the deposit negative; instead it triggers a top-up-or-breach path).

**[FOR HUMAN REVIEW — see #7]** No parameter ID has been assigned to this Security Deposit
floor in either source document, and its interaction with the existing non-negative-wallet
parameter and the "no interest/penalty multiplier" parameter above is not addressed — is
the floor ₹0, the original SD amount, or some other threshold? Assign a parameter ID and
value once decided.

## §6 — Dependencies

**Upstream:** Compensation OS v2.3 (per-event credit + posture), Exit OS v1.11
(`EXIT_STAGE_CHANGED`, S4/S5), Asset Custody OS v1.8 (custody confirmation, carry fee,
write-off). All Enforcement-originated freeze signals route through Compensation OS posture
only — Payment OS never reads directly from Enforcement OS (`INV-PAY-11`).

*No amendment touches this section directly, though see §7 for whether the pending
amendment implies a new upstream read.*

## §7 — Interface Contract

**Reads-from:** `COMP_CONNECTION_CREDIT_ISSUED` (3 credit_types), `COMP_POSTURE_CHANGED`,
`COMP_RECOVERY_PAYOUT_ISSUED`, `CUSTODY_STATE_CHANGED`, `CUSTODY_CARRY_FEE_ACCRUED` (the one
direct ACS → Payment debit path, no Compensation routing), `CUSTODY_CONDITION_CLASSIFIED`,
`ASSET_LIABILITY_SETTLED`, `EXIT_STAGE_CHANGED` (`new_stage IN [S4, S5]` — replaces
deprecated `EXIT_TRIGGER_SETTLEMENT`/`TRANCHE_1`/`TRANCHE_2`).

**Writes-to:** `WITHDRAWAL_COMPLETED`, `WITHDRAWAL_FAILED`, `DEPOSIT_BALANCE_UPDATED`,
`BANK_ACCOUNT_ADDED`, `BANK_ACCOUNT_DEACTIVATED`.

**Write-back prohibition:** never writes to Compensation OS, Quality OS, Enforcement OS, or
Demand & Allocation OS.

### §7.2 — Settlement Completion Signal

**[FOR HUMAN REVIEW — see #8]** Open item already flagged inside the locked doc itself
(RECON FIX-CRIT-024), not introduced by this review: the locked doc explicitly states
Payment OS does **not** emit `EXIT_COMPLETED` (a prior version listed this in error), and
the actual settlement-completion signal is undefined — marked `[REQUIRES HUMAN DECISION]`
in the source itself. This directly affects §4.1's `SETTLING → CLOSED` transition above.

**[FOR HUMAN REVIEW — see #9]** If the pending Security Deposit amendment (§4.4) merges,
`NOT_RECOVERED_FROM_CUSTOMER` (referenced by Agent 2.10's mapping as the triggering event)
does not currently appear anywhere in the Reads-from list above. Confirm whether this event
already reaches Payment OS through an existing Compensation-routed credit/debit event, or
whether a new interface registration is required.

## §8 — Invariants

`INV-PAY-01` through `INV-PAY-12` (12), plus `INV-PS-08, 09, 10, 11, 13, 15, 16, 17, 19,
20, 21, 22, 23, 24` (14) — 26 total. Covers: ledger reconciliation, non-negative wallet,
freeze scope, credit immutability, no discretionary mutation, liability transparency, no
interest, no routing dependency, forward-effective-only, exit atomicity, posture authority,
immediate credit processing, deposit event completeness, deposit cash status, initial
deposit recording, no combined wallet/deposit ledger, no retroactive clawback,
exit-doesn't-block, fixed withdrawal days, atomic withdrawal, cross-ledger atomicity/gate,
withdrawal event completeness, single active bank account, withdrawal requires bank
account, Owner-only bank modification.

**[FOR HUMAN REVIEW — see #10]** No invariant currently governs the new Security Deposit
floor-breach behavior introduced by the pending amendment (§4.4/§5). If merged, this
section will likely need a new `INV-PAY-` or `INV-PS-` entry (e.g., a floor-non-negative
guarantee analogous to the existing non-negative-wallet invariant) — this agent cannot
draft invariant text without a confirmed floor value and confirmed top-up-or-breach
mechanics (see #7).

*All other invariants unchanged by the amendment.*

## §9 — Trade-offs

`TRD-PAY-02` through `TRD-PAY-08` (7 total): non-negative wallet vs. payable ledger, full
visibility vs. summarized view, auto-adjust vs. terminal-only liability, freeze-withdrawal-
only vs. freeze-all, auto-credit + manual-withdraw vs. full-auto, fixed withdrawal days vs.
anytime, per-day withdrawal cap vs. unlimited.

*No amendment touches this section, though a new trade-off row (fault-based waterfall vs.
single universal waterfall — the explicit choice made on 2026-09-07) would be a reasonable
addition once the amendment is formally merged.*

## §10 — Structural Assumptions

- `ASM-PAY-01` — banking infrastructure.
- `ASM-PAY-03` — single wallet per CSP.
- `ASM-PAY-04` — INR only.
- `ASM-PAY-05` — deposit is collateral, not withdrawable.
- `ASM-PAY-06` — synchronous atomic withdrawal. Marked **constitutional, hard model
  constraint**: any move to async banking invalidates the model and requires an OS
  amendment first.

**[FOR HUMAN REVIEW — see #11]** `ASM-PAY-05` states the deposit is "collateral, not
withdrawable." The pending amendment's top-up-or-breach path implies CSPs may need to add
funds back into the deposit after a Security-Deposit-first deduction — confirm this
top-up mechanic does not conflict with `ASM-PAY-05`'s framing, or whether the assumption's
wording needs to be qualified (e.g., "not withdrawable by the CSP, but replenishable").

## §11 — Feedback Loops

Participates in: `LOOP-SYS-03` (posture cash consequence), `LOOP-SYS-04` (exit settlement +
forced closure), `LOOP-FPV-01` (integrity-violation financial consequence). Does not
participate in `LOOP-SYS-01` (quality) or `LOOP-SYS-02` (routing).

*No amendment touches this section.*

## §12 — Failure Modes

`FM-PAY-02` through `FM-PAY-07`: entitlement desync, banking rail failure, incorrect
freeze, exit with asset unresolved, withdrawal on non-withdrawal day, withdrawal daily
limit exceeded.

**Rollback protocol:** no credited entry is ever reversed; corrections are new
forward-effective entries only.

*No amendment adds a new failure mode, though the Security-Deposit-first path (§4.4)
plausibly needs one for "deduction pushes deposit below floor and top-up is not received in
time" — not specified in source content, so not added here without a human decision.*

## §13 — Version History

v1.0 (Feb 2026) through v3.4.1 (2026-04-14, "OS Reconciliation fix phase" — event payload
schemas, cross-OS event registrations, parameter fixes). Key structural pivot at v3.0
(April 6, 2026): removed the fictional regular-settlement batch, moved to per-event credit
model, collapsed three balances to one `WALLET_BALANCE`.

**PENDING:** SD Amendment 3 — Payment & Settlement (split-waterfall variant, confirmed
authoritative 2026-09-07) is not yet reflected as a version entry here — a new version
number (e.g. v3.5.0) would be assigned at the point this document is actually locked.

## Appendix A — CSP Dashboard

- **Level 1:** wallet balance, pending liability, deposit pool balance.
- **Level 2:** transaction history, monthly earnings, liability line items,
  auto-adjustment history, withdrawal history, deposit ledger.

**[FOR HUMAN REVIEW — see #12]** If the Security Deposit amendment merges, CSPs will need
visibility into deposit deductions taken for customer-caused non-return distinctly from
existing deposit-ledger entries (per F4 — Transparency, §3) — neither source document
specifies whether this requires a new Level 1/Level 2 dashboard line item or fits within
the existing "deposit ledger" entry.

## Appendix B — Economic Application Matrix

14 rows mapping each event type to its wallet/liability/deposit effect (unchanged by any
amendment; the source content available to this agent does not include the full matrix, so
no new row for the pending amendment has been drafted here — see #3 and #5).

---

## For human review (every item this agent could not resolve from source content alone)

1. The locked doc's own prose shorthand is "Payment OS" throughout, while the canonical
   company-wide name is "Payment Settlement OS" — a pre-existing naming inconsistency,
   carried forward unchanged. — §1
2. `SETTLING → CLOSED` (§4.1) depends on `EXIT_COMPLETED`, but §7.2 states Payment OS does
   not actually emit or receive a well-defined signal by that name (RECON FIX-CRIT-024,
   pre-existing open item in the locked doc itself). — §4.1 / §7.2
3. The pending Security Deposit amendment's customer-caused non-return path debits the
   deposit ledger directly, which does not fit the existing wallet mutation-priority table
   or the canonical wallet ledger entry-type enum — confirm whether it belongs in §4.4, as
   a new §4.6a, or elsewhere, and assign entry-type name(s). — §4.4
4. Whether the ₹200 flat charge (from the companion Compensation OS amendment,
   `INV-CS-SD-05`) requires a new interface event into Payment OS, or already arrives via
   an existing Compensation-routed credit/debit event, is not established in either source
   document. — §4.4
5. The Security-Deposit-first deduction and its top-up-or-breach path is a new,
   opposite-direction mechanism relative to the existing wallet→deposit cross-ledger
   transfer in §4.6 — gating conditions, atomicity guarantees, and floor-breach
   consequences are not detailed in the available sources. — §4.6
6. The Wallet Entity's field list/status enum omits `HOLD` and `SETTLING` from §4.1 — a
   pre-existing open item in the locked doc itself (RECON FIX-CRIT-028), still unresolved.
   — §4.7a
7. No parameter ID or value has been assigned to the new Security Deposit floor, and its
   interaction with the existing non-negative-wallet and no-interest parameters is
   undefined. — §5
8. The settlement-completion signal referenced by §4.1 is undefined in the locked doc
   itself (RECON FIX-CRIT-024, pre-existing open item, marked `[REQUIRES HUMAN DECISION]`
   in the source). — §7.2
9. `NOT_RECOVERED_FROM_CUSTOMER` (the amendment's triggering event) does not appear in
   Payment OS's current Reads-from list — confirm whether it already reaches Payment OS via
   an existing routed event or needs a new interface registration. — §7.2
10. No invariant currently governs the new Security Deposit floor-breach behavior; drafting
    one requires the floor value and top-up mechanics to be confirmed first (see #7). — §8
11. The amendment's top-up-or-breach path implies deposits can be replenished by the CSP,
    which may need to be reconciled with `ASM-PAY-05`'s framing of the deposit as
    "collateral, not withdrawable." — §10
12. Whether CSP-facing dashboard visibility needs a distinct line item for Security
    Deposit deductions taken under the new amendment, or fits within the existing deposit
    ledger view, per the Transparency primitive (F4). — Appendix A

**Also carried forward, not a merge conflict but worth the reviewer's attention:** Agent
2.10's mapping notes that a second, single-waterfall draft of the same amendment
(`SD_Amendment_3_Payment.md`) exists in the same commit and was explicitly rejected in
favor of the split-waterfall draft used throughout this document
(`SD_Amendment_3_Payment (6).md`) — the rejected draft should be formally superseded or
removed from `working_amendments/` once this document locks, so it does not resurface as a
live candidate in a future amendment-mapping pass.
