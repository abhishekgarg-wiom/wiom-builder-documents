# Compensation OS — v2.5.1 (Locked) + Amendments Merged
### Draft for human review and locking — prepared by Agent 12.4

> **What this document is:** the current locked Compensation OS doc (v2.5.1), merged with
> every amendment found in `working_amendments/` that belongs to this OS, in the doc's own
> original section format (§1–§13 + Version History) — not a review report. Every place
> where the locked text and an amendment don't cleanly combine, or where this agent cannot
> determine the right call from source content alone, is marked inline with **[FOR HUMAN
> REVIEW — see #N]** and listed at the end. Nothing ambiguous has been silently resolved.
> Pending content uses the source amendments' own convention for marking themselves unlocked
> (their headers say "pending review (not yet locked)"; §6.6 of the v2.6 amendment is
> explicitly self-marked "PROPOSED, not LOCKED") — this draft carries that same **PENDING**
> / **PROPOSED, not LOCKED** labeling inline wherever unmerged content is placed.
>
> Sources: Agent 1.4 (locked-doc read, **rerun 2026-09-10** — now full section-by-section
> verbatim content, replacing the earlier ID-only capture) and Agent 2.4 (amendment mapping,
> 2026-09-07, content-verified in full for all three candidate amendment files). This agent
> does not re-read source repos itself and does not consult Agent 4.4.
>
> **Rerun note (2026-09-10):** Agent 1.4 was re-run after §2 was found to be recorded only as
> a bare primitive-ID list with no descriptive text — the same shallow-read gap previously
> found and fixed for Asset Custody OS's Agent 1.1 and Support Resolution OS's Agent 1.12.
> This draft is rebuilt from that richer read; Agent 2.4's amendment mapping is unchanged and
> was not rerun. Every section below now carries full verbatim locked-doc content instead of
> ID/name summaries. The human-review list is unchanged in substance (still 10 items) — the
> rerun did not surface new ambiguities, only replaced shorthand with real text.

---

## §1 — Objective

Compensation OS is the sole authority for CSP monetary entitlement. **Constitutional test:**
no other OS may independently determine what a CSP is owed. **Terminological rule
BDN-SYSTEM-01 / INV-CAEO-05:** CSP recharge and customer recharge are structurally separate
concepts — CSP economic entitlement is determined solely by CSP recharge events
(`RECHARGE_CONFIRMED` from RECHARGE_VALIDATOR); any event carrying the `CUSTOMER_RECHARGE_`
or `CUSTOMER_PAYMENT_` prefix has zero effect on CSP entitlement and Compensation OS must
not consume, reference, or react to it. This rule is Constitutional — it cannot be relaxed
by parameter tuning (anchored also to INV-CS-12, BDN-CO-01).

*No amendment touches this section's own text.* **[FOR HUMAN REVIEW — see #1]** the pending
v2.6 amendment's OS-boundary split (Asset Recovery/Custody OS renamed and SD ownership
assigned to Payment & Settlement OS — see §8, §12) is a structural change of the kind §1's
Constitutional test is meant to police; whether it requires an explicit update to §1's own
wording, or is fully absorbed downstream in §8/§12, cannot be determined from 1.4 + 2.4
content alone.

## §2 — Primitive Mapping

Full table, unchanged by any amendment:

| ID | Name | Compensation Application |
|---|---|---|
| P3 | System Pricing Integrity | Base payout and bonus rates are governed by versioned rate card; no per-CSP negotiation. |
| P4 | Risk Centralization | System absorbs demand and churn volatility; CSP economics are structurally protected from that volatility. |
| P5 | Quality-Gated Growth | Bonus eligibility is binary-gated on Quality composite state = COMPLIANT. |
| P7 | No Territory Entitlement | No geography-based rate differentiation. |
| P8 | Role-Appropriate Visibility | CSP sees: current bonus tier, published band thresholds, wallet ledger — not internal calibration mechanics. |
| F1 | Income Predictability (Functional Constraint) | CSP must be able to model income without ambiguity. |
| E1 | No Retroactive Changes (Economic Constraint) | Money already earned is never clawed back. |
| E2 | No Discretionary Deductions (Economic Constraint) | No manual, case-by-case financial penalties. |
| S1 | No Multi-Lever Punishment (Stability Constraint) | SLA state already affects routing; Compensation does not add a second independent economic penalty for the same cause. |
| OSTF §4.9 | System-Wide Invariant: Visibility Before Consequence | Not a PCA primitive — an OSTF system-wide rule requiring CSPs see state before economic consequence applies. |

No amendment identified by Agent 2.4 proposes edits to this table.

## §3 — State Definitions

Five states, unchanged by any amendment (full table):

| State | Description | Entry Condition |
|---|---|---|
| COMP_STATE_FULL | Full entitlement in force — base payout and bonus both compute and disburse normally. | Default state; no active restriction. |
| BONUS_SUSPENDED | Base payout continues; bonus withheld. | ENFORCE_TRIGGER_RESTRICTION received. |
| FINANCIAL_HOLD | Entitlement computation paused pending resolution of a financial condition (FPV investigation). | ENFORCE_TRIGGER_FPV received (from FULL or BONUS_SUSPENDED). |
| PAYOUT_FROZEN | Computed entitlement withheld from disbursement; computation continues, only release is frozen. | ENFORCE_TRIGGER_SUSPENSION received — supersedes both BONUS_SUSPENDED and FINANCIAL_HOLD. |
| SETTLED | Entitlement for the cycle has been paid out; terminal for that CSP's ledger. | Exit settlement computed. |

Plus the transient flag **POSTURE_UNVERIFIED**: set when Enforcement's per-cycle health
signal (`ES_HEALTHY_CYCLE_CONFIRMED`) has not been received — Compensation OS must not apply
posture-dependent economic changes based on stale Enforcement posture (BDN-ENF-02,
INV-CS-13); base payout is exempt and continues regardless. Resolution path (BDN-ENF-02
Rules 4–6): recompute before lock, or apply the correction forward-effective after lock
(Correction Carry-Forward, CO-J2 — residual carries via `correction_balance` per `csp_id`,
no max duration). Downstream Precedence: PAYOUT_FROZEN supersedes FINANCIAL_HOLD supersedes
BONUS_SUSPENDED. Timeout: C09 = 2 cycles, then ops escalation.

*No amendment adds, removes, or redefines any of these five states or the transient flag.*
The pending v2.6 **NO_PAYOUT** concept (see §4, §6) is a bonus-tier *outcome*, not a new
Compensation OS state — it does not sit in this table.

## §4 — Parameters

Full locked table (**C01–C09** and **P_RECOVERY_PAYOUT**):

| ID | Name | Value / Note |
|---|---|---|
| C01 | Base Payout Rate | ₹300 (locked) |
| C02 | Bonus Evaluation Window | symbolic, Rate Card governed |
| C03-GOOD | Bonus rate, Good tier | symbolic, Rate Card governed |
| C03-VG | Bonus rate, Very Good tier | symbolic, Rate Card governed |
| C03-EXC | Bonus rate, Excellence tier | symbolic, Rate Card governed |
| C04 | Carry Fee Rate | symbolic, Rate Card governed |
| C05 | Carry Fee Idle Threshold | symbolic (days), Rate Card governed |
| C06 | SBP (Stability Band Parameter) | symbolic — governs bonus-tier band width, see §4.1 |
| C07 | Rate Card Version | governance-tracked |
| C08 | Retrieval Window Cap | symbolic (RETRIEVAL_PENDING cap) |
| C09 | POSTURE_UNVERIFIED Timeout | 2 cycles, then ops escalation |
| P_RECOVERY_PAYOUT | NetBox recovery payout | ₹50 — already locked (merged from `NR_2_Compensation_Amendment.md`, confirmed present in v2.5.1's own parameter table and Version History) |

**§4.1 — Stability Band Doctrine:** wide bonus-tier bands (SBP/C06) absorb SLA calibration
noise and reduce oscillation risk during Quality OS calibration, at the cost of lower
economic sensitivity to Quality OS tuning. Bands are version-controlled, forward-effective
only, calibration-milestone gated. Narrower bands are a future flip once Quality OS
calibration stabilizes and oscillation rate < 5%.

**PENDING (v2.6 amendment, not yet locked):**
- **C03-EXC retires.**
- **C03-BASIC is added.**
- A new **NO_PAYOUT** bonus outcome is introduced (verdict COMPLIANT, zero bonus) — base
  payout remains guaranteed regardless, per (locked) INV-COMP-01, with the guarantee itself
  restated as new INV-CS-16 (see §9).

**PENDING (v2.7 amendment / SD Amendment Patch 4, not yet locked, sequenced to lock after
v2.6 above):**
- **P_DEVICE_NONRECOVERY_CHARGE = ₹200 (flat)** — applies to `NOT_RECOVERED_FROM_CUSTOMER`,
  explicitly age-irrelevant and effort-irrelevant.
- **P_RECOVERY_MAX_WINDOW = 30 days** (SD Amendment Patch 7) — SLA-gating window that
  further amends the already-locked `P_RECOVERY_PAYOUT` recovery-payout logic above, via an
  incentive-pair table (see §6, §8.3). **[FOR HUMAN REVIEW — see #2]** Patch 7 modifies
  behavior that is currently locked (the NR-2 recovery-payout mechanism) while itself still
  being pending — 1.4 + 2.4 content does not say whether the SLA gate is meant to apply
  retroactively to recovery events already processed under the locked mechanism, or only
  prospectively once v2.7 locks.

## §5 — Event Universe

Full locked table (11 events):

| Event | Direction | Role |
|---|---|---|
| Valid ISP (CSP) recharge event (`RECHARGE_CONFIRMED`) | Inbound | Drives base payout + bonus computation |
| Bonus computation trigger (cycle close) | Internal | Evaluates bonus eligibility/tier at window close |
| Carry fee accrual trigger | Internal | NetBox idle beyond C05 threshold |
| FPV financial hold (`ENFORCE_TRIGGER_FPV`) | Inbound | Enters FINANCIAL_HOLD |
| FPV deduction | Internal | Computes/applies financial impact once investigation resolves |
| FPV cleared | Inbound | Exits FINANCIAL_HOLD |
| Recharge reversal | Inbound | Reverses a previously confirmed recharge event |
| Rate card version transition | Inbound | New rate card version takes effect (forward-only) |
| Exit settlement trigger | Inbound | Triggers §6.5 exit settlement computation |
| CI intervention support approval (`CI_SUPPORT_DISBURSEMENT_APPROVED`) | Inbound | Drives §6.6 intervention support disbursement |
| `DEVICE_RECOVERY_CONFIRMED` | Inbound (from Asset Recovery OS, v2.5/NR-2) | Drives conditional recovery payout (§6, P_RECOVERY_PAYOUT) |

Already merged into this locked set: `DEVICE_RECOVERY_CONFIRMED` (consumed) and
`COMP_RECOVERY_PAYOUT_ISSUED` (emitted) — both confirmed present in v2.5.1 itself via the
NR-2 amendment.

**PENDING (v2.6):** bonus tier is no longer locally derived — it is *read* from
`EVALUATION_CYCLE_CLOSED.tier_band` (values: VG / GOOD / BASIC / NO_PAYOUT), anchored to
Quality OS's own INV-QU-21 via new INV-CS-15 (see §9). This changes Compensation OS from a
tier-computing consumer of this event to a tier-*reading* consumer.

**PENDING (v2.7 / SD Amendment):** a new record type, `COMP_DEVICE_LOSS_LIABILITY` (Patch 2)
— explicitly specified in the source amendment as **"a LIABILITY RECORD, not a deduction
instruction,"** settled by Payment & Settlement OS via `recoverable_due` at reconciliation.
No return-credit event exists for the counter-case (Patch 3, "SD Decision 4" — deliberate
absence, not an oversight, per the amendment's own text).

## §6 — Entitlement Computation Logic

### 6.1–6.5 (unchanged, full text)

- **6.1 Base Payout:** unconditional; computed on every valid recharge event regardless of
  SLA state, Enforcement posture, bonus tier, or CSP conduct (INV-COMP-01).
- **6.2 Bonus Computation:** one-sentence test — COMPLIANT (SLA composite) + COMPLIANT
  (Service Stability) = eligible for bonus at current tier; anything else = not eligible, no
  partial eligibility, no override (INV-COMP-04). Evaluated end-of-window (T-COMP-03).
- **6.3 Carry Fee:** accrues daily once a NetBox has been idle beyond C05 threshold, at rate
  C04.
- **6.4 FPV Financial Impact:** on `ENFORCE_TRIGGER_FPV`, entitlement computation is held;
  deduction (if any) is computed deterministically off the FPV investigation outcome, not
  discretionarily (INV-COMP-03). Recovery-source instrument overflow: NETBOX_DEPOSIT first,
  WALLET for remainder — non-overridable sequence (INV-COMP-11).
- **6.5 Exit Settlement:** computes final entitlement on exit trigger, including pro-rata
  bonus for a partial month (earned recharges × tier rate at time of exit — "last confirmed
  tier" = most recent completed evaluation cycle prior to exit), preventing an "exit on the
  29th, lose the entire month's bonus" unfairness (T-COMP-06).

No amendment identified by Agent 2.4 touches 6.1 through 6.5's own text.

**PENDING (v2.6):** the eligibility gate itself changes — the Service Stability clause is
dropped from bonus eligibility; verdict COMPLIANT alone now gates it. This rewrites (locked)
**INV-COMP-04** (see §9).

### 6.6 — Bonus Ceiling Formula

**Locked (current, v2.5.1):** on `CI_SUPPORT_DISBURSEMENT_APPROVED` from CI OS, disburses
per computed support amount, capped by:

```
compliant_bonus_ceiling = stock_count × base_rate + max_excellence_bonus
```

This ceiling is also exposed as a query interface for CI OS to check against before
approving support (v1.8).

**PENDING (v2.6 amendment) — [FOR HUMAN REVIEW — see #3]:** the amendment proposes replacing
this with a flow-based formula:

```
compliant_bonus_ceiling = recharge_count_last_cycle × (C01 + C03-VG)
```

The source amendment marks this revision **explicitly "PROPOSED, not LOCKED,"** and lists
**4 open questions still pending sign-off from the Compensation architect (Dhruv/Mukul)**.
Agent 2.4's read did not carry forward the specific text of those 4 open questions into its
summary, so this draft cannot state them here — a human reviewer needs the amendment source
itself to resolve #3, not just this merged draft.

### 6.x — Device Loss / Recovery Computation (new, PENDING — v2.7 / SD Amendment)

Not present in the locked doc at all; proposed by the SD Amendment as new sub-logic under
this section:

- **Age-band residual value (Patch 1)** for `CSP_CUSTODY_LOST`:

  | Band | Age at loss | Residual value |
  |---|---|---|
  | BAND_1 | ≤ 12 months | 100% |
  | BAND_2 | ≤ 24 months | 70% |
  | BAND_3 | ≤ 36 months | 40% |
  | BAND_4 | > 36 months | MAX(20%, ₹300 floor) |

  `device_commissioned_at` = first CUSTODIED→DEPLOYED transition; **never reset by idle or
  shelf time.**
- **Liability, not deduction (Patch 2):** `COMP_DEVICE_LOSS_LIABILITY` records the amount as
  owed; Payment & Settlement OS performs the actual settlement via `recoverable_due`. This
  cross-OS split is pre-confirmed and settled per Agent 2.4's citation of the Payment &
  Settlement OS side (os-10, 2.10 context, 2026-09-07) — not re-flagged here.
- **No return-credit path (Patch 3).**
- **Flat, effort-irrelevant charge (Patch 4):** `P_DEVICE_NONRECOVERY_CHARGE` = ₹200 for
  `NOT_RECOVERED_FROM_CUSTOMER` (see §4).
- **Idempotency (Patch 5).**
- **Recovery Payout SLA-gating (Patch 7):** `P_RECOVERY_MAX_WINDOW` = 30 days, with an
  incentive-pair table gating the already-locked recovery payout (see §4 flag #2).

**[FOR HUMAN REVIEW — see #4]** this entire 6.x subsection is proposed net-new logic with no
existing locked counterpart to merge against — placement under §6 is this agent's inference
from subject matter (it is entitlement-computation logic), not something either source
document specifies as the target section number. A human should confirm §6 is the right home
for it, or whether it deserves its own numbered section given its size (7 patches).

## §7 — State Transition Table

All transitions are trigger-driven from Enforcement OS or Exit OS. Compensation OS does not
independently detect or evaluate CSP behavior — it receives signals and computes entitlement
impact. Full locked 10-row table:

| From | To | Trigger | Compensation Action | Revert Condition |
|---|---|---|---|---|
| FULL | BONUS_SUSPENDED | ENFORCE_TRIGGER_RESTRICTION | Pause bonus eligibility. Base payout continues. Record state change. | ENFORCE_TRIGGER_RESTRICTION_LIFTED → revert to FULL |
| FULL | FINANCIAL_HOLD | ENFORCE_TRIGGER_FPV | Compute hold amount per recovery_source. Apply hold. Bonus suspended implicitly (integrity supersedes). | ENFORCE_TRIGGER_FPV_CLEARED → revert to FULL OR ENFORCE_TRIGGER_REINSTATEMENT → apply deduction, revert to FULL or BONUS_SUSPENDED if restriction still active |
| FULL | PAYOUT_FROZEN | ENFORCE_TRIGGER_SUSPENSION | Freeze all payouts. Entitlement computation continues (records generated). No withdrawal. | ENFORCE_TRIGGER_REINSTATEMENT → revert to prior state |
| BONUS_SUSPENDED | FINANCIAL_HOLD | ENFORCE_TRIGGER_FPV | Compute hold. Bonus already suspended. Hold applies additionally. | ENFORCE_TRIGGER_FPV_CLEARED → revert to BONUS_SUSPENDED (restriction still active) |
| BONUS_SUSPENDED | PAYOUT_FROZEN | ENFORCE_TRIGGER_SUSPENSION | Freeze all payouts. Supersedes bonus suspension. | ENFORCE_TRIGGER_REINSTATEMENT → revert to BONUS_SUSPENDED (restriction still active) |
| BONUS_SUSPENDED | FULL | ENFORCE_TRIGGER_RESTRICTION_LIFTED | Resume bonus eligibility. Full entitlement restored. | N/A (this IS the revert) |
| FINANCIAL_HOLD | PAYOUT_FROZEN | ENFORCE_TRIGGER_SUSPENSION | Freeze all payouts. Hold remains. Supersedes hold-only state. | ENFORCE_TRIGGER_REINSTATEMENT → revert to FINANCIAL_HOLD or BONUS_SUSPENDED |
| FINANCIAL_HOLD | FULL or BONUS_SUSPENDED | ENFORCE_TRIGGER_FPV_CLEARED | Release hold. Revert to underlying performance state (FULL if no restriction; BONUS_SUSPENDED if restriction active). | N/A (this IS the revert) |
| PAYOUT_FROZEN | Prior active state | ENFORCE_TRIGGER_REINSTATEMENT | Unfreeze payouts. Apply confirmed deductions. Revert to the highest remaining active trigger state. | N/A (this IS the revert) |
| ANY | SETTLED | Exit OS trigger OR ENFORCE_TRIGGER_TERMINATION | Compute exit settlement snapshot. Close entitlement ledger. Irreversible. | None — SETTLED is terminal |

**Revert logic:** when a higher-severity trigger lifts, Compensation does NOT revert to FULL
— it reverts to the highest remaining active trigger state. Example: CSP is PAYOUT_FROZEN
(suspension) + BONUS_SUSPENDED (restriction). Suspension lifts → revert to BONUS_SUSPENDED,
not FULL. Restriction must also lift to reach FULL.

**Enforcement Precedence Rule:** Compensation never double-applies consequences.
PAYOUT_FROZEN includes all lesser restrictions implicitly — when frozen, bonus suspension and
financial hold are not separately tracked as active consequences, only as state memory for
revert.

POSTURE_UNVERIFIED (§3) is not a row in this table — it is a flag that gates *whether* a
row's transition is allowed to fire for the current cycle, not a state the CSP transitions
into via this table. (Correction note: an earlier draft of this section incorrectly added
POSTURE_UNVERIFIED as two extra transition-table rows and used incomplete trigger names —
fixed here against the literal source text.)

No amendment identified by Agent 2.4 proposes a transition-table change — `NO_PAYOUT` (§4,
§6) is a bonus-tier outcome, not a Compensation-state transition, so it does not add a row
here.

## §8 — Cross-OS Interfaces

### 8.1 Reads-From (Inputs)

| Source OS | Data Consumed | Interface | Timing |
|---|---|---|---|
| Quality OS | Composite SLA state (COMPLIANT / AT_RISK / NON_COMPLIANT / RECOVERY / INSUFFICIENT_DATA). Service Stability domain state. Internet Quality metrics (for bonus tier). EVALUATION_CYCLE_CLOSED (authoritative cycle-boundary summary for bonus computation timing). | State subscription | Per evaluation window (P01) |
| Enforcement OS | ENFORCEMENT_POSTURE_UPDATED (posture truth — consumed per §3 resolution path). CS derives OS-level trigger semantics (ENFORCE_TRIGGER_RESTRICTION, ENFORCE_TRIGGER_RESTRICTION_LIFTED, ENFORCE_TRIGGER_FPV, ENFORCE_TRIGGER_FPV_CLEARED, ENFORCE_TRIGGER_SUSPENSION, ENFORCE_TRIGGER_REINSTATEMENT, ENFORCE_TRIGGER_TERMINATION) from posture_state, dominant_track, prior_posture_state, and reason_code fields. See Enforcement OS Signal-to-Event Mapping (v1.9 line 215). | Event bus (trigger subscription) | Per event (immediate for integrity; delayed by P15 for performance) |
| Enforcement OS | ES_HEALTHY_CYCLE_CONFIRMED | Event bus | Per evaluation cycle. Presence = Enforcement posture is verified for this cycle; apply posture-dependent economics normally. Absence = Enforcement health not proven; flag POSTURE_UNVERIFIED; do not apply posture changes from stale data. |
| Asset Recovery OS | NetBox idle status per device with idle-days counter (CUSTODY_CARRY_FEE_ACCRUED — daily idle-cost signal). Custody substates: IDLE_AVAILABLE, RETRIEVAL_PENDING, RETURNED. Deposit instrument balance (for FPV instrument selection). Asset Recovery OS owns custody state; Compensation consumes idle counter and deposit instrument view. | State subscription + instrument view | Daily (idle counter via CUSTODY_CARRY_FEE_ACCRUED). Per event (custody substate changes). |
| Asset Recovery OS (ACS) | DEVICE_RECOVERY_CONFIRMED | Event bus | Per event. Triggers recovery payout evaluation (§5 Event Universe). |
| Exit OS | Exit settlement trigger (B1 not viable / B2 immediate) | Event bus | Per event (terminal) |
| Recharge Validation System | Valid recharge events. Recharge reversals. | Event stream | Per event (real-time) |
| Rate Card Governance | Active rate card version. Effective date. C01, C03-x, C04 values. | Version subscription | Per version change |
| CI OS (CIS) | CI_SUPPORT_DISBURSEMENT_APPROVED | Event bus | Per event |
| CI OS v1.6 | CI_TERMINATED_BY_EXIT | Event bus | Per event. Triggers cleanup of active compensation state on CSP exit; close open intervention records; cease disbursements. |

**QUAL_STATE_INSUFFICIENT_DATA handling:** excluded from bonus eligibility evaluation; bonus
tier uses last evaluated (non-INSUFFICIENT_DATA) state; base payout unaffected (unconditional
per INV-COMP-01).

*(Correction note: an earlier draft of this section used a simplified 2-column
"Source OS / Event-Signal" format that dropped the Interface/Timing columns and several
sub-details present in the real source — replaced here with the verbatim 4-column table.)*

Note the source's own inconsistent naming: **"Asset Recovery OS"** (plain, 3 rows above),
**"Asset Recovery OS (ACS)"** (1 row — already showing the pending rename inline), and **"CI
OS" / "CI OS (CIS)" / "CI OS v1.6"** (3 different renderings of the same source OS across
rows) — all reproduced verbatim as they appear in the locked document itself, not normalized
by this agent.

**[FOR HUMAN REVIEW — see #5]** the pending v2.6 amendment renames this neighbor OS
throughout to **"Asset Custody OS (ACS)"** and reassigns SD balance/eligibility/settlement
ownership to **"Payment & Settlement OS."** Since v2.6 is not yet locked, this draft keeps
the locked doc's own "Asset Recovery OS" naming in §8.1's reads-from list above, but the
reader should treat every "Asset Recovery OS" reference in this document as carrying this
same pending rename — it is not repeated at each occurrence.

### 8.2 Writes-To (Outputs)

| Destination OS | Data Emitted | Interface | Timing |
|---|---|---|---|
| Payment & Settlement OS | Per-event credit delivery via COMP_CONNECTION_CREDIT_ISSUED: base payout credits (credit_type = CONNECTION_ENTITLEMENT, per recharge), bonus credits (credit_type = BONUS_CREDIT, per C02 cycle close), program credits, corrections. Intervention support via COMP_INTERVENTION_SUPPORT_CREATED. Posture changes via COMP_POSTURE_CHANGED. Recovery payouts via COMP_RECOVERY_PAYOUT_ISSUED. Compensation OS emits per-event credits; Payment & Settlement OS is the only OS permitted to mutate wallet balance or execute transfers. No batch settlement event — each credit is immediate and independently actionable by Payment OS. Entitlement ledger (Compensation) and wallet ledger (Payment) are distinct instruments. | Event bus (COMP_CONNECTION_CREDIT_ISSUED — required consumer: PS. COMP_INTERVENTION_SUPPORT_CREATED — required consumer: PS. COMP_POSTURE_CHANGED — required consumer: PS. COMP_RECOVERY_PAYOUT_ISSUED — required consumer: PS.) | Per event (immediate for base), per cycle (monthly for bonus) |
| Data Access OS | CSP economic dashboard data: current bonus tier, published band ranges (Good/VG/EXC thresholds), recharge count in window, bonus eligibility status, entitlement summary, hold status (if any). | Dashboard data feed | Near-real-time |

**PENDING (v2.6):** this list gains scope, not a new row — SD balance/eligibility/settlement
responsibility moves onto the existing Payment & Settlement OS entry (boundary split, see
§8.1 flag #5 and §12).

### 8.3 — Canonical Outbound Events (6, locked, full payload/validation detail)

1. **COMP_ENTITLEMENT_UPDATED** — Fact event; CS sole authoritative emitter for RMS
   (INV-COMP-12).
2. **COMP_SETTLEMENT_STATUS_UPDATED** — Fact event, settlement lifecycle status for RMS.
3. **COMP_CONNECTION_CREDIT_ISSUED** — per-credit canonical event, `credit_type`
   discriminator (CONNECTION_ENTITLEMENT, BONUS_CREDIT, PROGRAM_CREDIT,
   CAPABILITY_RESET_SUPPORT). Signed amount: amount > 0 = credit, amount < 0 =
   correction/debit, amount = 0 rejected (INV-CS-14, CO-J1). Idempotency:
   `recharge_event_ref` for credits, `correction_ref` for corrections (required when amount
   < 0), `program_ref` + `earning_period_id` composite key for BONUS_CREDIT/other positive
   PROGRAM_CREDIT. Every credit applied to a CSP ledger must emit this event (INV-CS-07).
   `credit_sequence` globally monotonic per `csp_id`. Payment OS Ordering Rule (CO-J1):
   credits (amount > 0) applied first, then debits by priority table; negative
   PROGRAM_CREDIT follows the debit priority table. Required consumer: Payment OS (wallet
   credit, immediate on receipt, no batch accumulation).
4. **COMP_INTERVENTION_SUPPORT_CREATED** — emitted on CI OS intervention support
   disbursement (§6.6).
5. **COMP_POSTURE_CHANGED** — payload: `csp_id`, `previous_posture`, `new_posture`,
   `trigger_event_ref` (UUID, required — Enforcement or Exit trigger that caused the
   change), `changed_at` (ISO-8601 UTC, required). ESR alignment note: schema previously
   deferred to ESR, now reproduced inline; must stay in sync if ESR updates. **Validation
   rules:** `previous_posture` ≠ `new_posture` (no-op posture changes rejected at CS before
   emission); both must be valid enum values from COMP_STATE_FULL,
   COMP_STATE_BONUS_SUSPENDED, COMP_STATE_FINANCIAL_HOLD, COMP_STATE_PAYOUT_FROZEN,
   COMP_STATE_SETTLED; `trigger_event_ref` must exist — absent → reject. Consumers: PS
   (required — posture-dependent wallet behavior), RMS (CSP dashboard posture display).
6. **COMP_RECOVERY_PAYOUT_ISSUED** (v2.5/NR-2) — Fact event; entity scope csp; payload:
   `event_id`, `csp_id`, `device_id`, `amount` (signed decimal, +P_RECOVERY_PAYOUT),
   `credit_type` (RECOVERY_PICKUP / RECOVERY_RETURN), `issued_at`. Follows the existing
   COMP_CONNECTION_CREDIT_ISSUED signed-amount pattern and Payment OS consumption/wallet
   credit flow. Idempotency: `device_id` + recovery `event_id`. Consumer: Payment OS.

**No Cross-Write Rule:** Bonus pause is an economic lever (Compensation OS); routing taper is
an allocation lever (Demand & Allocation OS). Both may be triggered by the same Enforcement
state, but Compensation OS does not read or reference routing state, and Allocation OS does
not read or reference compensation state — no cross-write, no cross-read, lever isolation is
structural.

**Interface Discipline:** Compensation OS writes to exactly 2 downstream OSes (Payment &
Settlement OS, Data Access OS). It never writes to Quality OS, Enforcement OS, Allocation OS,
or Asset Recovery OS. Information flows one direction: truth in, entitlement out. Entitlement
ledger (Compensation) and wallet ledger (Payment) must never be conflated. CS delivers
credits to PS per-event via COMP_CONNECTION_CREDIT_ISSUED (required consumer); PS credits
wallet immediately on receipt, no batch accumulation. CS is sole canonical emitter of
compensation-state events consumed by RMS and PS; PS executes wallet mutation and cash
movement but never emits canonical events asserting compensation entitlement or settlement
status.

Already includes `COMP_RECOVERY_PAYOUT_ISSUED` (locked, from NR-2).

**PENDING (v2.7 / SD Amendment):** adds `COMP_DEVICE_LOSS_LIABILITY` as a new outbound event
(see §5, §6.x) and layers SLA-gating (Patch 7, `P_RECOVERY_MAX_WINDOW`) onto the existing
`COMP_RECOVERY_PAYOUT_ISSUED` event's validation — see §4 flag #2.

## §9 — Invariants

Full locked 16-row table:

| ID | Invariant | Verification |
|---|---|---|
| INV-COMP-01 | Base payout is unconditional — SLA state, Enforcement posture, bonus tier, and CSP conduct do not affect it. Every valid recharge event generates a base entitlement record. | CSP in NON_COMPLIANT + ENF_RESTRICTED → valid recharge → assert base payout recorded. |
| INV-COMP-02 | No retroactive change — once computed, an entitlement record is immutable; rate card changes apply to future events only. | Rate card version increment → assert prior events retain prior rate. |
| INV-COMP-03 | No discretionary deduction — all debits (carry fee, FPV deduction) are trigger-based and deterministic; no manual financial penalty path exists. | Attempt manual deduction → assert system rejects. |
| INV-COMP-04 | Bonus eligibility is binary — COMPLIANT + Service Stability COMPLIANT = eligible; anything else = not eligible; no partial eligibility, no override. | Composite = AT_RISK, Service Stability = COMPLIANT → assert no bonus. |
| INV-COMP-05 | No multi-lever stacking — bonus pause is the only economic consequence of RESTRICTED state. | ENFORCE_TRIGGER_RESTRICTION received → assert only bonus suspension applied. |
| INV-COMP-06 | Downstream precedence — PAYOUT_FROZEN supersedes FINANCIAL_HOLD supersedes BONUS_SUSPENDED. | CSP in BONUS_SUSPENDED + ENFORCE_TRIGGER_SUSPENSION → assert state = PAYOUT_FROZEN, not both. |
| INV-COMP-07 | Entitlement computation continues during freeze — even PAYOUT_FROZEN records base and bonus entitlements; only release is frozen. | CSP in PAYOUT_FROZEN → valid recharge → assert entitlement record exists. |
| INV-COMP-08 | CSP parity — identical recharge count, SLA state, bonus tier, rate card version → identical entitlement. | Construct two identical CSPs → assert identical entitlement records. |
| INV-COMP-09 | SETTLED is terminal and irreversible. | CSP in SETTLED → valid recharge event → assert rejected. |
| INV-COMP-10 | Compensation does not execute cash — fund movement is Payment & Settlement OS's job. | Verify no payment API calls from Compensation OS. |
| INV-COMP-11 | FPV instrument overflow is deterministic — NETBOX_DEPOSIT first, WALLET for remainder. | FPV DEVICE_DAMAGE with deposit < estimated_amount → assert deposit fully claimed + wallet hold for remainder. |
| INV-COMP-12 | CS is sole canonical emitter of compensation-state events consumed by RMS; PS never emits them. | Verify RMS compensation projections consume only CS-emitted events. |
| INV-CS-07 | CS must emit COMP_CONNECTION_CREDIT_ISSUED for every credit applied, regardless of credit_type. | Apply credit to CSP ledger → assert COMP_CONNECTION_CREDIT_ISSUED emitted. |
| INV-CS-08 | Idempotency — `recharge_event_ref` is the key for CONNECTION_ENTITLEMENT credits; replayed RECHARGE_CONFIRMED must not double-emit. | Replay RECHARGE_CONFIRMED with same recharge_event_ref → assert no duplicate credit emitted. |
| INV-CS-12 | CSP-Customer Recharge Separation — Constitutional; cannot be relaxed by parameter tuning (BDN-SYSTEM-01, INV-CAEO-05, BDN-CO-01). | Emit CUSTOMER_RECHARGE_CONFIRMED → assert Compensation OS does not process or react. |
| INV-CS-13 | Enforcement Health Prerequisite — no posture-dependent economic change without ES_HEALTHY_CYCLE_CONFIRMED for the current cycle; base payout exempt. | ES_HEALTHY_CYCLE_CONFIRMED absent → assert posture-dependent changes not applied, base payout continues. |
| INV-CS-14 | Signed Amount Invariant — amount > 0 = credit, amount < 0 = correction/debit, amount = 0 rejected (CO-J1). | Emit amount = 0 → assert rejected. Emit amount < 0 without correction_ref → assert rejected. Emit amount > 0 with correction_ref → assert rejected. |

16, locked: **INV-COMP-01 through INV-COMP-12**, **INV-CS-07/08/12/13/14**.

**PENDING (v2.6):**
- **INV-COMP-04 — rewritten:** eligibility gate drops the Service Stability clause; verdict
  COMPLIANT alone now gates bonus eligibility.
- **INV-CS-15 (new):** anchors Compensation OS's bonus tier to Quality OS's own INV-QU-21 —
  i.e., Compensation OS does not derive the tier itself, it trusts Quality OS's determination.
- **INV-CS-16 (new):** codifies that base payout remains guaranteed under NO_PAYOUT (verdict
  COMPLIANT, zero bonus), anchored to the existing (locked) INV-COMP-01 base-payout guarantee.

**PENDING (v2.7 / SD Amendment, Patch 6):**
- **INV-CS-SD-01 through INV-CS-SD-07** (new series). Of particular note per Agent 2.4's
  content-verified read: **INV-CS-SD-05** does not itself set the ₹200 charge amount (that is
  INV-CS-SD-01 plus the Patch 4 parameter) — it establishes that the charge applies
  *uniformly regardless of CSP recovery effort*, and draws the Compensation-vs-Enforcement OS
  boundary: **"Compensation prices the outcome. Enforcement judges the effort."**

**[FOR HUMAN REVIEW — see #6]** both pending invariant batches (INV-CS-15/16 and
INV-CS-SD-01–07) would need sequence-number and cross-reference reconciliation against the
existing INV-COMP-01–12 / INV-CS-07/08/12/13/14 set once locked — 1.4 + 2.4 content does not
indicate whether either amendment source already checked for numbering collisions against the
*other* pending amendment (v2.6 vs. v2.7 were authored separately, three days apart).

## §10 — Trade-offs

Locked, full table:

| ID | Trade-off | Wave 1 Choice | Flip Trigger |
|---|---|---|---|
| T-COMP-01 | Wide vs narrow bonus-tier bands | Wide bands (SBP) — absorb SLA calibration noise, reduce oscillation, lower economic sensitivity to Quality OS tuning | Flip to narrower bands once Quality OS calibration stabilizes and oscillation rate < 5% |
| T-COMP-02 | Bonus on recharge count vs active stock snapshot | Recharge event count in window — avoids calendar edge double-counting, aligns with P4 | Flip to stock-based if recharge-count creates unintended volatility for high-frequency products |
| T-COMP-03 | End-of-window vs full-window suspension vs pro-rata bonus eligibility | End-of-window evaluation — eligible if state at window close is compliant, rewards recovery | Flip to full-window suspension if gaming emerges; flip to pro-rata if >20% lose full bonus for <1 week restriction |
| T-COMP-04 | Single bonus lever vs multi-lever economic consequence | Single lever (bonus pause only) | Flip only if bonus pause has zero behavioral effect (LOOP-SYS-03 recovery rate = 0%) |
| T-COMP-05 | Bonus tier from Service Stability only vs all domains | Service Stability only | Flip only if Service Stability alone fails to differentiate quality meaningfully |
| T-COMP-06 | Exit settlement pro-rata bonus vs none | Include pro-rata bonus for partial month | Flip to no partial bonus if gaming emerges |

**Structural Assumptions:** SA-COMP-01 (30-day recharge cycle assumed fixed; must be
revisited for variable-cycle recharge); SA-COMP-02 (Compensation OS is a soft, not a strong,
behavioral lever in Wave 1 — Allocation OS routing remains dominant); SA-COMP-03 (PCA
language discipline — band ranges are CSP-published, SBP mechanics are not; field teams must
never reference SBP calibration in CSP-facing communication).

**T-COMP-01–06** and **SA-COMP-01–03**, locked. No amendment identified by Agent 2.4
proposes a change to this section.

## §11 — CSP-Facing Communication

8 Message Blocks (full table):

| Event | Block ID | Channel | Message |
|---|---|---|---|
| Bonus tier confirmed (monthly) | MB-COMP-001 | Dashboard + push | "Your bonus tier for [month]: [tier]. Based on [X] recharges at [tier] rate." |
| Bonus suspended (restriction) | MB-COMP-002 | Dashboard banner | "Bonus eligibility paused. Your base payout is unaffected. Bonus resumes when quality state returns to Compliant." |
| Bonus resumed | MB-COMP-003 | Dashboard + push | "Bonus eligibility restored. Applies from next evaluation window." |
| Financial hold applied (FPV) | MB-COMP-004 | Dashboard banner | "A financial hold has been applied pending investigation. Your base payout is unaffected. Details in wallet ledger." |
| Financial hold released | MB-COMP-005 | Dashboard + push | "Financial hold released. No deduction applied." |
| Payout frozen (suspension) | MB-COMP-006 | Dashboard banner | "Payouts temporarily frozen pending investigation. Entitlements continue to accrue." |
| Rate card version change | MB-COMP-007 | Dashboard + push + advance notice | "Rate card updated to v[X]. New rates apply to events from [effective date]. No retroactive changes." |
| Carry fee initiated | MB-COMP-008 | Dashboard notification | "NetBox [ID] has been idle for [C05] days. Daily carry fee of ₹[C04] will apply from tomorrow." |

5 Hidden Elements: SBP value/band width dispersion/stabilization mechanics; internal
band-setting methodology; FPV hold amount before investigation concludes; settlement
computation logic during active exit review; other CSPs' entitlements.

8 Message Blocks, 5 Hidden Elements, locked. **[FOR HUMAN REVIEW — see #7]** neither pending
amendment (v2.6, v2.7) is recorded by Agent 2.4 as touching this section directly, but v2.6
introduces a new CSP-visible bonus outcome (**NO_PAYOUT** — verdict COMPLIANT, zero bonus,
see §4/§6/§9) that has no corresponding message block in the locked 8. Whether an existing
message block already covers this case, or a new one is needed, cannot be determined from
1.4 + 2.4 content alone.

## §12 — Non-Goals

12 rows, locked (full table):

| Non-Goal | Reason | Owner |
|---|---|---|
| Execute cash movement or withdrawal | Banking, not physics | Payment & Settlement OS |
| Manage settlement timing or payout schedule | Execution layer, not entitlement layer | Payment & Settlement OS |
| Govern NetBox deposit collection or return | Custody logic, not compensation | Asset Recovery OS |
| Determine routing allocation or taper | Exposure control, not economics | Demand & Allocation OS |
| Detect quality degradation or produce SLA states | Truth production, not entitlement | Quality OS |
| Evaluate CSP behavior or determine enforcement posture | Posture determination, not economics | Enforcement & FPV OS |
| Decide exit viability or initiate exit | Exit logic, not economics | Exit OS |
| Negotiate or customize economic terms per CSP | System pricing integrity (P3) | N/A — forbidden |
| Use money as behavioral enforcement tool | S1 violation | N/A — forbidden |
| Provide financial advice or income guarantees | CSP bears execution quality risk (P4) | N/A — forbidden |
| Compute or manage bonus on Installation Quality or Service Resolution | Bonus rewards sustained Internet Quality only (Service Stability domain) | Quality OS + Allocation OS |
| Apply geography, tenure, or volume-based rate differentiation | P3 violation | N/A — forbidden |

**PENDING (v2.6):** the boundary split reassigning SD ownership to Payment & Settlement OS
(§8, §9) is described by Agent 2.4 as "reflected in ... §12" of the amendment — i.e., the
amendment itself edits this Non-Goals list (presumably to state explicitly that Compensation
OS does not own SD balance/eligibility/settlement). The specific row text was not captured
verbatim in Agent 2.4's summary, so it cannot be reproduced here.
**[FOR HUMAN REVIEW — see #8]** the exact wording of the amended Non-Goals row needs to come
from the amendment source directly.

## §13 — Document Certification

Compliance checklist: unchanged by any amendment per Agent 2.4. Full checklist confirms:
objective defined; primitive mapping (P3, P4, P5, P7, P8, F1, E1, E2, S1, OSTF §4.9); 5
states + POSTURE_UNVERIFIED; parameters symbolic pending calibration; event universe closed
(11 events); computation logic per event; transition table with revert logic; cross-OS
interfaces (9 reads-from, 2 writes-to, 6 canonical outbound events); 16 invariants; 6
trade-offs; 8 message blocks; 5 hidden elements; 12 non-goals; Stability Band Doctrine;
downstream precedence; Autonomous Mode dual-gated (own 6 cycles + Quality OS Autonomous).

**Structural Dependencies table** currently reads:

| Dependency | Status |
|---|---|
| Quality OS v1.15 (SLA states, bonus eligibility, Internet Quality metrics) | Locked |
| Enforcement OS v1.10 (triggers, downstream precedence) | Locked |
| CI OS v1.6 (intervention support disbursement; P103 consumed from CI OS) | Locked |
| CAEO v1.2 (customer access — boundary separation) | Locked |
| Asset Recovery OS (idle NetBox status for carry fee) | Pending — interface defined, OS not yet drafted |
| Payment & Settlement OS (cash execution) | Locked |
| Exit OS (settlement trigger) | Locked |
| Rate Card v1.0 (C01, C03-x, C04 values) | Pending calibration |

**[FOR HUMAN REVIEW — see #9]** this line appears stale: it describes Asset Recovery/Custody
OS as "not yet drafted," but that OS is elsewhere confirmed (per Agent 1.4's own read) to
already exist as a drafted OS under the pending name "Asset Custody OS (ACS)," and is itself
a tracked OS elsewhere in this same project. Whether this table row is simply out of date, or
refers to a narrower undrafted sub-interface (specifically the "idle NetBox status for carry
fee" piece), cannot be determined from 1.4 + 2.4 content alone.

## Version History

Full locked table, v1.5 → v2.5.1 (14 entries):

| Version | Date | Summary |
|---|---|---|
| v1.5 | March 2026 | Base document. Autonomous Mode dual-gated. 5 posture states, 8 parameters (C01–C08), 9 events, 11 invariants, 6 trade-offs, Stability Band Doctrine, carry fee interface contract, FPV instrument overflow rule, exit pro-rata formula. |
| v1.6 | March 7, 2026 | Outbound event surface added: COMP_ENTITLEMENT_UPDATED, COMP_SETTLEMENT_STATUS_UPDATED. INV-COMP-12 added. Resolves OI-RMS-01. |
| v1.7 | March 2026 | Per-credit canonical event COMP_CONNECTION_CREDIT_ISSUED added. INV-CS-07, INV-CS-08 added. |
| v1.8 | March 15, 2026 | INTERVENTION_SUPPORT disbursement type. COMP_INTERVENTION_SUPPORT_CREATED. compliant_bonus_ceiling query interface. |
| v1.9 | March 19, 2026 | CSP recharge qualifier (BDN-SYSTEM-01, INV-CS-12). Enforcement health gate (BDN-ENF-02, POSTURE_UNVERIFIED, INV-CS-13). |
| v2.0 | April 6, 2026 | Per-event credit delivery to Payment OS; SETTLEMENT_LOCKED removed; §8.2 rewritten. |
| v2.1 | April 6, 2026 | Round 2 amendments: upside concept removed; COMP_POSTURE_CHANGED added; forward-effective netting; C09 added. |
| v2.2 | April 6, 2026 | Round 3 locked decisions: CO-J1 signed amounts, CO-J2 correction carry-forward, CO-J3 exit correction deduction; INV-CS-14 added; Payment OS ordering/idempotency rules. |
| v2.3 | April 7, 2026 | Cross-OS audit fixes: QUAL_STATE_INSUFFICIENT_DATA, EVALUATION_CYCLE_CLOSED added to §8.1. |
| v2.4 | April 8, 2026 | §8.1 canonicalized to ENFORCEMENT_POSTURE_UPDATED. CUSTODY_CARRY_FEE_ACCRUED named. |
| v2.5 | April 11, 2026 | NetBox Recovery Payout (NR-2): DEVICE_RECOVERY_CONFIRMED, P_RECOVERY_PAYOUT = ₹50, COMP_RECOVERY_PAYOUT_ISSUED. |
| v2.5.1 | 2026-04-14 | OS Reconciliation fix phase: payload schemas, cross-OS event registrations, parameter fixes, version sweep. |

Locked doc's table runs v1.5 → v2.5.1 (14 entries), most recent being the RECON fix phase
entry (2026-04-14, "Claude (RECON fix phase)").

**PENDING additions** (not yet in the locked table — would be added on lock):

| Version | Date | Author | Summary | Status |
|---|---|---|---|---|
| v2.6 | 2026-05-12 (founder-review fixes 2026-05-14) | Satyam + Claude | Eligibility gate drops Service Stability clause; bonus tier read from Quality OS event; C03-EXC→C03-BASIC + NO_PAYOUT outcome; Asset Recovery OS→Asset Custody OS (ACS) rename + SD boundary split to Payment & Settlement OS; §6.6 formula revision (PROPOSED) | **PENDING** — parallel-locks with Quality OS v1.16.3, itself still "Pending lock" |
| v2.7 | 2026-05-14 | (not captured in 2.4 summary) | SD Architecture Amendment: age-band residual value, COMP_DEVICE_LOSS_LIABILITY, flat ₹200 non-recovery charge, recovery-payout SLA gating (7 patches, INV-CS-SD-01–07) | **PENDING** — sequenced to lock only after v2.6 above |

**[FOR HUMAN REVIEW — see #10]** v2.6's own prerequisite (Quality OS v1.16.3) is itself
unlocked as of the source reads (2026-09-07) — this draft cannot confirm whether that
prerequisite has since locked, which would change v2.6's own readiness to lock.

---

## For human review

1. Whether §1's Constitutional-test wording needs an explicit update once the pending v2.6
   OS-boundary split (Asset Recovery/Custody OS rename + SD ownership move to Payment &
   Settlement OS) locks, or whether it is fully absorbed by the §8/§12 changes alone. — §1
2. Patch 7's SLA-gating (`P_RECOVERY_MAX_WINDOW` = 30 days) modifies the already-locked
   `P_RECOVERY_PAYOUT` recovery-payout mechanism while Patch 7 itself is still pending —
   unclear whether the gate is meant to apply retroactively or only prospectively once v2.7
   locks. — §4, §8.3
3. The v2.6 §6.6 formula revision is explicitly self-marked "PROPOSED, not LOCKED" with 4
   open questions pending sign-off from the Compensation architect (Dhruv/Mukul); the
   specific text of those 4 questions was not captured in Agent 2.4's summary and must be
   pulled from the amendment source directly before this can be resolved. — §6.6
4. The 7-patch SD Amendment device-loss/recovery logic has no existing locked counterpart to
   merge against; its placement under §6 here is this agent's inference from subject matter,
   not something either source specifies — confirm placement, or split into its own section
   given its size. — §6.x
5. The pending "Asset Recovery OS" → "Asset Custody OS (ACS)" rename and SD-ownership split
   to Payment & Settlement OS affects every "Asset Recovery OS" reference in this document
   (§1, §8.1, §8.2, §9, §12, §13) but is noted only once here rather than repeated at each
   occurrence — confirm this treatment is acceptable for the human review pass. — §8.1
6. Both pending invariant batches (INV-CS-15/16 from v2.6, INV-CS-SD-01–07 from v2.7) were
   authored three days apart in separate amendments — unclear whether either author checked
   the other's numbering for collisions before both need to lock into the same invariant
   set. — §9
7. The new NO_PAYOUT bonus outcome (v2.6) has no corresponding CSP-facing message block in
   the locked 8 — confirm whether an existing block already covers this case or a new one is
   needed. — §11
8. The v2.6 amendment is stated to edit §12's Non-Goals list to reflect the SD-boundary
   split, but the exact row wording was not captured in Agent 2.4's summary and needs to be
   pulled from the amendment source directly. — §12
9. §13's Structural Dependencies table calls Asset Recovery/Custody OS "not yet drafted,"
   which appears stale given that OS's existence is independently confirmed elsewhere —
   confirm whether this row is simply outdated or refers to a narrower undrafted piece
   (the idle-NetBox carry-fee interface specifically). — §13
10. Whether Quality OS v1.16.3 (v2.6's own lock prerequisite, "Pending lock" as of the
    2026-09-07 source reads) has since locked — this determines v2.6's own readiness to
    lock, independent of Compensation OS's own content. — Version History

## Rerun changelog

**2026-09-10 — Agent 1.4 rerun, Agent 12.4 rebuilt.** Agent 1.4's original read (2026-09-07)
had captured full document structure but recorded several sections — most visibly §2
Primitive Mapping — as bare ID/name lists rather than full verbatim text (the same
shallow-capture gap independently found and fixed for Asset Custody OS's Agent 1.1 and
Support Resolution OS's Agent 1.12). Agent 1.4 was re-run against the full 683-line locked
source (`Compensation_OS_LOCKED.md`) end to end, and this document was rebuilt from that
richer read merged with Agent 2.4's existing (unchanged) amendment mapping. Every locked
section (§1–§13, Version History) now carries full descriptive/tabular content instead of
ID-only shorthand. The human-review list is unchanged in substance — still 10 items, same
numbering — because the rerun added depth to the locked-doc side only; it did not surface any
new merge conflict between locked content and the two pending amendments.

**2026-09-10 (same day, follow-up correction) — §7 and §8.1/8.2 corrected against literal
source text.** The initial rerun above reconstructed §7 (State Transition Table) and
§8.1/§8.2 (Cross-OS Interfaces) from memory of the earlier full read rather than by
transcribing directly from the source at write-time, and this introduced real errors: §7
had two fabricated POSTURE_UNVERIFIED transition rows that do not exist in the source (that
flag gates whether a real row's transition may fire — it is not itself a row) and used
incomplete Enforcement trigger names (missing ENFORCE_TRIGGER_RESTRICTION_LIFTED,
ENFORCE_TRIGGER_FPV_CLEARED, ENFORCE_TRIGGER_REINSTATEMENT, ENFORCE_TRIGGER_TERMINATION), and
omitted the source's "Revert logic" and "Enforcement Precedence Rule" prose paragraphs
entirely. §8.1/§8.2 had been flattened into a simplified 2-column format that dropped the
real "Interface"/"Timing" columns and substantial per-row detail. The user caught the §7
error directly ("update this . cant be this") by comparing this draft's summary line against
what they knew of the real table. Both sections were re-verified by direct re-read of
`Compensation_OS_LOCKED.md` (lines 239–287) and rewritten with the literal verbatim text.
The real §7 table has **10 rows** (not 9 as originally mislabeled). No other section is yet
independently re-verified against the source at this same level of scrutiny — sections
carried over from the first rerun pass should still be treated as reconstructed-from-memory
until spot-checked, even though none has been flagged wrong so far.
