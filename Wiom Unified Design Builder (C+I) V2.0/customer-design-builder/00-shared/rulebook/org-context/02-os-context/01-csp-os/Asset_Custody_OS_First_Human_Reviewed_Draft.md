# Asset Custody OS — v1.11.1 (Locked) + Amendments Merged
### Draft for human review and locking — prepared by Agent 12.1 (rerun)

> **What this document is:** the current locked Asset Custody OS doc (v1.11.1, LOCKED,
> April 2026), merged with every amendment found in `working_amendments/` for this OS, laid
> out in the doc's own original section format (§1–§13 + Appendix A) — not a review report.
> Every place where the locked text and an amendment don't cleanly combine, or where this
> agent cannot determine the right call from source content alone, is marked inline with
> **[FOR HUMAN REVIEW — see #N]** and listed at the end. Nothing ambiguous has been silently
> resolved. None of the three amendments found are marked MERGED by Agent 2.1 — all three
> are still DRAFT/pending, so every amendment below appears using the **PENDING** convention,
> inserted at the point in the locked structure it would occupy if merged.
>
> **This is a rerun.** The previous pass of this document (2026-09-10, first run) carried 11
> review items, several of which existed only because Agent 1.1's prior read captured
> primitive/invariant/parameter *IDs only*, not full text. Agent 1.1 has since been re-run
> against the same source commit and now provides full section-by-section content. This
> rerun replaces every ID-list placeholder with real text and re-checks each of the 11 prior
> review items against that real content — several are now mechanically resolvable and have
> been folded into prose; one new item surfaced that the placeholder text had obscured. See
> the "Rerun changelog" note at the end of the review list for the full before/after mapping.
>
> Sources: Agent 1.1 (locked-doc read, source commit `9bbb1348904b9301ccd0e771fcfa4bed8d66e17e`,
> confirmed unchanged 2026-09-10) and Agent 2.1 (amendment mapping, read complete, amendments
> dated 2026-05-14 through 2026-07-10). This agent does not re-read source repos itself and
> does not consult Agent 4.1's OSTF review.

---

## Human Reviewer 1 — Feedback for Review (added 2026-09-10, before locking)

This draft was checked against Reviewer 1's own review comments on the Agent 4.1
`Asset_Custody_OS_Updated_Combined_V2.docx` (rounds dated 2026-09-04 and 2026-09-07 — note
that docx follows OSTF Template v1's section order, not this document's own house format, so
the mapping below is by topic, not by matching section number).

**Already decided by Human Reviewer 1 and now applied in this draft** (previously missing —
this rerun corrects them):
1. **RETURNED_FAULTY is not a separate state.** T_FAULT_02 (§4.2) now points
   FAULTY_RETURN_PENDING → RETURNED, with "faulty" recorded only as a label — not a distinct
   terminal state.
2. **Invariant renaming to this doc's own INV-ACO- convention.** `INV-ACS-CUSTOMER-01`,
   `INV-ACS-OWN-CSP-01`, and `INV-ACS-AGENT-01/02/03` (all from the CSP Bounded Agent
   amendment) are renamed to `INV-ACO-CUSTOMER-01`, `INV-ACO-OWN-CSP-01`, and
   `INV-ACO-AGENT-01/02/03` throughout §3, §4.4, and §8.
3. **`INV-SD-REPLACEMENT-01` renamed to `INV-ACO-REPLACEMENT-01`** (§8) — the ID is a proposed
   default, not yet separately confirmed; the *homing* question (should this invariant live in
   Asset Custody OS or Payment OS at all) is still open as review item #8 below.

**Not yet reflected in this draft — added below as new review items** (items #11–19 in the
"For human review" list at the end; please read these alongside the agent's original 10):
4. TRD-ACO-03 is stale against the Faulty Device Amendment's FAULT/DAMAGE/LOSS split, and five
   new trade-offs implied by the amendments have no formal code yet (item #11).
5. INV-ACO-07 ("no auto-classification") vs. the Faulty Device Amendment's age-based
   auto-approve path — flagged as needing a named reviewer's sign-off before treating as
   settled (item #12).
6. INV-ACO-11 (custody confirmation completeness) is not reconciled against LOST-can-reverse
   under the CRS Amendment (item #13).
7. INV-ACO-REC-04 ("not CSP-held") vs. the SD Amendment's exposure table treating
   CUSTOMER_RECOVERY_PENDING as "in exposure" — likely two different concepts needing explicit
   reconciliation (item #14).
8. Six of nine primitive codes in §3 (P5, E1, E2, E3, F1, F4) reuse a company-wide code for an
   unrelated, OS-specific meaning (item #15).
9. `INV-ACO-SD-05` appears to duplicate locked `INV-ACO-03` — recommend consolidating
   (item #16).
10. CSP Dashboard has no surface for the new exposure concept, new states, or the CRS
    correction flow — decide if in scope for this merge (item #17).
11. "PUT creation" (the term tied to the 21-day payout window) is undefined anywhere in
    source — needs a plain-language definition (item #18).
12. Structural gaps (Message Block Hooks section, Determinism Certification) remain open
    regardless of any amendment decision (item #19).

---

## §1 — Objective

Asset Custody Lifecycle OS (ACS) is the authoritative system governing and publishing the
custody state of every Wiom-owned NetBox, from device request through assignment, deployment,
return, reassignment, write-off, or decommissioning. Reassignment between CSPs is recorded as a
custody state transition only *after* a separate Allocation OS decision — ACS does not decide
reassignment, only records it.

It maintains a deterministic, per-device custody state machine and emits factual custody
signals downstream. It produces: (1) Per-NetBox Custody State Records (assignment, deployment,
idle status, retrieval status, condition classification, resolution state, idle-days counters,
carry-fee accrual units); (2) Aggregate Custody Pattern Signals (threshold-based frequency
metrics) for Enforcement OS classification; (3) Device Ordering Records (request, approval,
dispatch, rejection) with cap enforcement at ordering time.

All custody thresholds/pattern parameters are deterministic and versioned. ACS contains **zero
monetary constants** and executes **zero financial mutations**. It does not determine governance
consequences or influence routing.

**One-line lock:** "Asset Custody OS is the single source of custody truth. It observes and
emits. It does not punish, pay, or route."

**PENDING (CSP Bounded Agent — Decision Note, 2026-06-30, DRAFT):** the amendment restates
this objective — ACS remains a "custody truth layer," but the restated language now
explicitly says ACS draws on **field-reality evidence** (CSP-reported, CRS-adjudicated), not
only on system-initiated transitions. **[FOR HUMAN REVIEW — see #1]** this is a change to the
Objective section's own character, not just an added mechanism further down the doc — it
widens what counts as a legitimate source of truth for a "custody-truth-only" system. Confirm
whether the one-line Objective statement itself should be reworded once this amendment
merges, or whether the truth-layer promise is meant to survive unchanged with CRS treated as
purely an input channel.

## §2 — Scope & Boundary

**Does (2.1):** (1) device ordering workflow REQUESTED→APPROVED→DISPATCHED→CUSTODIED with
Capacity OS cap enforcement at approval time; (2) per-NetBox custody state machine
(CUSTODIED→deployment→idle→retrieval→return/write-off/decommission); (3) tracks current
custodian (which CSP holds which NetBox); (4) monitors idle duration per device; (5) emits
carry-fee accrual units per CSP per daily cycle (P_ACO_EMISSION_CADENCE); (6) enforces carry fee
hard cap (P_ACO_MAX_CARRY_CAP) per device — mandatory, non-removable; (7) classifies condition on
return/damage (FUNCTIONAL/DAMAGED/LOST); (8) emits DEPOSIT_ELIGIBILITY_UPDATED (classification +
detail — Rate Card maps to claim factor); (9) emits CUSTODY_CONFIRMED to Payment OS and Exit OS;
(10) emits CUSTODY_PATTERN_BREACH/CLEAR (pattern detection — Enforcement does NOT consume these
per S1-D decision); (11) records reassignment as custody state transition after Allocation OS
decision; (12) manages device write-off terminal path with bounded liability; (13) maintains
immutable custody audit trail per device.

**Does NOT (2.2):** compute entitlement (Compensation OS); move money/wallet mutations (Payment
OS); define carry fee rate in rupees (Rate Card); interpret SLA state (Quality OS); apply
governance consequences/posture changes (Enforcement OS); decide routing/demand allocation
(Demand & Allocation OS); decide which CSP gets a NetBox (Allocation/Supply Formation OS);
conduct customer communication (PCA); manage Wiom warehouse inventory/procurement (Supply
Formation OS); freeze wallets or block withdrawals (Payment OS).

No amendment touches this section's boundary list directly, though PENDING amendment #2 (CRS,
see §4.4) narrows how "does not make entitlement/routing decisions" is honored in practice —
CRS itself never writes custody state; ACS remains the sole writer (see §6 and §7 below, where
CRS's write-authority split is checked against the existing write-back prohibition).

## §3 — Primitives Implemented (full text)

| Primitive | How ACS Implements It |
|---|---|
| **P4 — Risk Centralization** | NetBox is Wiom-owned. CSP is custodian, not owner. Custody risk clearly assigned. |
| **P5 — Quality-Gated Growth** | Device allocation follows cap governance (P_ACO_CSP_DEVICE_CAP) — CSP device count checked at ordering time. |
| **P6 — Pattern-Based Enforcement** | Emits aggregate pattern signals (not single events). One incident = economic. A pattern = integrity input. Write-offs feed pattern detection. |
| **P8 — Role-Appropriate Visibility** | Per-device state, idle counter, accrual units visible. Non-gameable. |
| **E1 — No Retroactive Changes** | State transitions are forward-only. RETURNED cannot become LOST retroactively. |
| **E2 — No Discretionary Deductions** | ACS emits no deductions — only factual accrual units. Rate comes from Rate Card, not ACS. |
| **E3 — No Invisible Starvation** | Idle counters and accrual units visible in real time so the CSP can act. |
| **F1 — Income Predictability** | Idle thresholds published, versioned, deterministic. Carry fee cap bounds exposure. |
| **F4 — Transparency** | Per-device records; every transition carries timestamp, source, audit trail. |

No amendment adds or removes a primitive ID. PENDING amendment #2 (CSP Bounded Agent) is
explicit that CRS must not let CSPs bypass any ACS invariant grounded in these primitives (see
new invariant `INV-ACO-AGENT-01`, §8) — E1 (No Retroactive Changes) and E2 (No Discretionary
Deductions) are the primitives most directly at stake if CRS-mediated corrections were ever
allowed to rewrite history or apply ad hoc deductions; the amendment's forward-only
reconciliation rule (§8) is explicitly designed to preserve E1/E2.

## §4 — States & Transitions (full logic)

### §4.1 — Ordering states (locked)

- **REQUESTED** — CSP submitted a device request; system evaluating against Capacity OS cap. Not counted in CSP device stock.
- **APPROVED** — cap check passed, device allocated, awaiting physical dispatch. Not counted.
- **DISPATCHED** — device dispatched to CSP, awaiting physical receipt/custody confirmation. Not counted.
- **REJECTED** — terminal; cap exceeded, CSP ineligible, or duplicate request. Not counted.

Full ordering transition table: `[None] → REQUESTED` (CSP submits R-01 request via
RH-SPEC-02, guarded by INV-ACO-13 single-active-order); `REQUESTED → APPROVED` (Capacity OS cap
check passes, `current_device_count + requested_quantity ≤ P_ACO_CSP_DEVICE_CAP`);
`REQUESTED → REJECTED` (cap check fails or CSP ineligible, reason ∈ {CAP_EXCEEDED,
ELIGIBILITY_FAILED, DUPLICATE_REQUEST}); `APPROVED → DISPATCHED` (Wiom Ops confirms dispatch);
`DISPATCHED → CUSTODIED` (CSP confirms physical receipt); `DISPATCHED → REJECTED (timeout)`
(P-ACO-01 dispatch confirmation window expires, cap released).

**PENDING (SD Architecture Amendment, 2026-05-14, DRAFT):** splits the CUSTODIED endpoint of
this flow in two by introducing a new pre-custody state, **PENDING_CSP_RECEIPT**, between
DISPATCHED and CUSTODIED. The stated purpose is to separate *dispatch* from *confirmed
receipt* — CSP risk exposure (carry-fee eligibility, custody-loss liability) starts only once
receipt is confirmed, not at dispatch. The amendment states the rest of the ordering flow,
v1.10, and v1.11 core lifecycle are otherwise unchanged.

### §4.2 — Custody lifecycle states (locked)

- **CUSTODIED** — allocated to CSP, entry point from DISPATCHED, idle-by-definition when never deployed. Idle counter runs from custody confirmation date; carry-fee accrual active after P19 threshold flag.
- **DEPLOYED** — actively serving a customer. Idle counter reset to 0; accrual paused.
- **IDLE** — device physically confirmed with CSP, not currently deployed. Entered via confirmed recovery (CUSTOMER_RECOVERY_PENDING → IDLE) or direct custodying (never deployed). Idle counter/carry fee logic apply from this state only; counter runs from deactivation date, accrual active after P19.
- **CUSTOMER_RECOVERY_PENDING** — device was deployed to a customer, connection deactivation initiated; device is physically at the customer's house, not yet recovered. Not IDLE (not with CSP), not DEPLOYED (deactivating), not LOST (location known), not RETRIEVAL_PENDING (that's CSP→Wiom, not customer→CSP). Not terminal, no carry fee, cannot deploy, not CSP-held.
- **RETRIEVAL_PENDING** — return initiated, awaiting physical handover. Idle counter and accrual both paused.
- **RETURNED** — received by Wiom, inspection pending/complete. Trigger (per §4.4 transition table): physical handover confirmed. Idle counter N/A, accrual stopped.
- **DAMAGED** — returned, classified as damaged (damage confirmed during inspection). N/A, stopped.
- **LOST** — declared lost (CSP report or unresolved retrieval beyond P20). N/A, stopped.
- **WRITTEN_OFF** — device unreturned beyond write-off window; terminal; carry fee stopped; liability settled.
- **REASSIGNED** — atomic transient state; must not persist across evaluation cycles. Idle counter and accrual reset.

**PENDING (SD Architecture Amendment):** redefines the RETURNED trigger to fire on
**Wiom-authorized handover** rather than "warehouse receipt" language, and calls for condition
classification (good/damaged/etc.) to be decoupled into a separate, later event rather than
read as bundled into the RETURNED transition. Checked now against the full locked text: the
locked doc's own transition table already defines RETURNED's trigger as "physical handover
confirmed" (not "warehouse receipt" — that phrasing existed only in this document's prior,
placeholder-era draft) and already describes RETURNED as "received by Wiom, **inspection
pending/complete**" — i.e. the locked design already tolerates RETURNED existing before
classification finishes, and DAMAGED is already a distinct, separately-triggered state
("damage confirmed during inspection") rather than a sub-flag of RETURNED. On the real text,
this amendment reads as a terminology clarification (naming who authorizes the handover) that
is compatible with, not contradictory to, the existing state design — **folded in as a
clarifying restatement, not flagged for human review.**

**PENDING (SD Architecture Amendment):** new sticky device fields — `was_ever_deployed`
(bool) and `device_commissioned_at` (timestamp) — feeding Compensation OS's age-band
depreciation logic downstream. Neither field exists in the v1.11 device-record field set
(`current_connection_id`, `last_connection_id`, `recovery_pending_since`, `recovery_method`,
`lost_reason`, `retrieval_reason`, `csp_never_had_custody`), so this is a clean addition, not a
redefinition of an existing field.

**PENDING (SD Architecture Amendment):** carry-fee scope narrowed — applies only to IDLE
devices where `was_ever_deployed = true`; a CUSTODIED device that was never deployed is
exempt. This is a genuine narrowing of current behavior, not a no-op: per the locked text
above, CUSTODIED devices already accrue carry fee "after P19 threshold flag" today (accrual is
not IDLE-only in the locked doc) — so this amendment would newly exempt never-deployed
CUSTODIED devices from a charge they currently are exposed to. CUSTODIED devices may
additionally be recalled fee-free after 45 days if never deployed. The amendment states the
carry-fee **rate** itself (governed by `P_ACO_MAX_CARRY_CAP` etc., §5) is unchanged — only its
applicability is narrowed.

**PENDING (Faulty Device Replacement Amendment, 2026-07-10, DRAFT):** introduces a
FAULT / DAMAGE-LOSS distinction that determines who bears the cost of a device leaving
custody: FAULT (hardware failure, no CSP fault) is Wiom's cost; DAMAGE/LOSS remains the
CSP's cost under the existing custody-loss rules (locked FUNCTIONAL/DAMAGED/LOST
classification, §5.5 below). Ambiguous cases default to FAULT ("fail in favor of CSP"). New
state **FAULTY_RETURN_PENDING** and three new transitions:

| Transition | From → To | Trigger | Notes | Status |
|---|---|---|---|---|
| T_FAULT_01 | DEPLOYED → FAULTY_RETURN_PENDING | verified fault | requires fault verification (below) | PENDING |
| T_FAULT_02 | FAULTY_RETURN_PENDING → RETURNED | physical return | RETURNED_FAULTY is **not** a separate state (resolved 2026-09-07) — device lands in ordinary RETURNED, "faulty" recorded only as a label | PENDING |
| T_FAULT_03 | (new device) → DEPLOYED | replacement issued | bypasses the ordering flow (§4.1) directly; linked to the faulty device via `replacement_group_id` | PENDING |

Fault verification (physical inspection, remote diagnostics, or age-based auto-approve past
48 months) is required before T_FAULT_03 can fire; absent verification, the flow falls back
to the standard return + reorder path (§4.1). The swap is explicitly 1-for-1: no eligibility
recalculation, no security-deposit assessment, no loss charge, and no carry fee accrues during
the swap window.

**[FOR HUMAN REVIEW — see #2]** the amendment notes fault reporting "can flow through CRS" —
i.e., it assumes the Custody Reconciliation Service from PENDING amendment #2 (§4.4) already
exists. Amendment #2 is itself still unapproved DRAFT. If #2 does not land, this amendment's
fault-reporting path has no stated fallback channel; only the DEPLOYED → FAULTY_RETURN_PENDING
verification step itself is otherwise channel-agnostic.

**[FOR HUMAN REVIEW — see #3]** the 48-month age-based auto-approve threshold above and the
`device_commissioned_at` field introduced by the (separately pending, unmerged) SD
Architecture Amendment are an obvious natural pairing — the 48-month clock would presumably
read from `device_commissioned_at` — but neither amendment states this dependency, and
`device_commissioned_at` does not exist in the locked doc today (confirmed against the full
v1.10/v1.11 device-field additions above — no existing field would otherwise carry a
commissioning date). Confirm whether the 48-month clock is meant to run from that field once
both amendments merge, or from some other existing timestamp.

### §4.3 — Device-binding & swap mechanisms (locked)

**DEVICE_BOUND_TO_CONNECTION:** CSP App emits `{device_id, connection_id, csp_id, timestamp}`;
gate = device in CUSTODIED or IDLE and belongs to csp_id; sets `current_connection_id`,
CUSTODIED → DEPLOYED. Binding happens before activation with no gap (INV-ACO-18, INV-ACO-22) —
structurally impossible to be ACTIVE without binding.

**DEVICE_SWAP:** emitted by SR OS on resolution type `DEVICE_REPLACED`. Payload
`{old_device_id, new_device_id, connection_id, csp_id, complaint_id, swap_reason, timestamp}`,
`swap_reason ∈ {FAULTY_DEVICE, UPGRADE}`. Guards: G1 old device DEPLOYED; G2 new device
CUSTODIED or IDLE; G3 both same csp_id; G4 old device's `current_connection_id` non-null; G5 it
equals `connection_id`; G6 connection ACTIVE in CL OS (SR OS, pre-emission); G7 `complaint_id`
exists and open (SR OS, pre-emission); G8 diagnosis complete on complaint (SR OS,
pre-emission). Atomic (INV-ACO-19): old device DEPLOYED→RETRIEVAL_PENDING, new device
CUSTODIED/IDLE→DEPLOYED, connection itself has no state change. The locked doc **already**
supports a `FAULTY_DEVICE` swap_reason for exactly the "faulty device swapped out" scenario.

**[FOR HUMAN REVIEW — see #4]** the locked doc's existing DEVICE_SWAP `FAULTY_DEVICE`
swap_reason and the PENDING Faulty Device Replacement Amendment's FAULTY_RETURN_PENDING /
T_FAULT_01–03 mechanism both address the same real-world event (a faulty device leaving
custody), but with materially different gates: DEVICE_SWAP requires an open SR OS complaint
with diagnosis complete (G6–G8) and is initiated by SR OS; T_FAULT_01–03 triggers on "verified
fault" via physical inspection, remote diagnostics, or age-based auto-approve, with no stated
SR-complaint requirement. Whether the new mechanism supersedes the existing swap_reason path,
extends it for fault cases that never generated a complaint, or the two are meant to coexist as
separate entry points into the same outcome is not stated in either source and needs a human
call before §4.3 can be merged without leaving two competing fault-handling paths.

### §4.4 — CSP-initiated & cross-CSP transitions

**PENDING (CSP Bounded Agent — Decision Note):** introduces a new external service, the
**Custody Reconciliation Service (CRS)**, that lets CSPs *initiate* corrections to recorded
custody state; CRS adjudicates proposed corrections against deterministic rules, but **ACS
retains sole state-write authority** at all times (CRS proposes, ACS writes — CRS cannot
write custody state directly). This introduces:

- 7 new CSP-initiated transitions via CRS: T_AGENT_01–07.
- 6 new ops-confirmed return transitions: T_OPS_RET_01–06.
- WRITTEN_OFF → RETURNED explicitly stays excluded/terminal — this amendment does not open
  that path (consistent with the locked doc's E1/INV-ACO-02 forward-only rule).
- A new **CUSTODY_TRANSFERRED** transition (SD Architecture Amendment) for CSP-to-CSP
  logical migration — the device itself doesn't move, only the custodian of record changes —
  gated on migration approval plus a Payment OS security-deposit adequacy check.

Customer protection: a new invariant (`INV-ACO-CUSTOMER-01`, §8) blocks any CSP-initiated
transition out of DEPLOYED while Connection Lifecycle OS shows the original customer still
active or paused-within-window — this mirrors the spirit of the existing locked guard AC-J1 on
DEPLOYED → REASSIGNED (which similarly rejects reassignment while the connection is still
active).

CRS is gated to go live only after an initial custody-data audit completes (a sequencing
gate, not a design gate); legacy corrections stay offline/manual until then. Motivation cited
in the amendment: 25 CSP complaints in 9 days of the Batch 1 rollout, reflecting recorded
custody state diverging from physical reality with no architectural correction path.

Open production-readiness dependencies named in the amendment (none of which are ACS's own
work): the custody-data audit (Ops), a separate CAEO companion amendment that is itself a
precondition for a new Connection Lifecycle OS transition (`T_CL_REACTIVATE`), Customer App
UX work, and Enforcement OS threshold calibration — all marked TBD/Tier 3 in source.

**[FOR HUMAN REVIEW — see #5]** this amendment's own go-live path depends on a *different*
OS's *separate, also-unmerged* amendment (the CAEO companion piece enabling
`T_CL_REACTIVATE` in Connection Lifecycle OS). That cross-OS sequencing cannot be verified or
resolved from Agent 1.1 + Agent 2.1 content alone — it needs confirmation from whoever owns
the CAEO amendment and Connection Lifecycle OS's own Part A agents.

**[FOR HUMAN REVIEW — see #6]** the SD Architecture Amendment's CUSTODY_TRANSFERRED
transition and this amendment's T_AGENT_01–07 / T_OPS_RET_01–06 both introduce new,
independently-authored transitions touching custody-of-record changes and RETURNED-adjacent
reconciliation. Agent 2.1 flagged this as worth a consistency check if/when both amendments
are merged together — that check has not been done (it is explicitly out of scope for both
Agent 1.1 and Agent 2.1), so it is carried forward here rather than resolved.

**[FOR HUMAN REVIEW — see #7]** CUSTODY_TRANSFERRED's gate on "a Payment OS security-deposit
adequacy check" would be a new *read*-dependency from ACS onto Payment OS's deposit data. The
now-available full locked text makes this tension visible for the first time: ACS's write-off
path (§4.4/T_WRITEOFF) was deliberately redesigned in v1.6 specifically to **remove** a
Payment-OS-deposit read dependency — "ACS emits liability only via ASSET_LIABILITY_SETTLED...
ACS has no read dependency on Payment OS deposit data" is stated as a design principle in two
places in the locked doc (§4.4 T_WRITEOFF spec and §6.5 hard-contract fulfillment). The SD
Architecture Amendment's CUSTODY_TRANSFERRED gate appears to reintroduce exactly the kind of
read dependency the locked doc's own version history recorded removing. Confirm whether this
is an intentional, narrowly-scoped exception (transfer-eligibility check only, not a general
reversal of the no-read-dependency principle) or an oversight in the amendment that should be
redesigned to keep ACS's zero-read-dependency-on-Payment-deposit-data posture intact.

## §5 — Parameters & Thresholds (full detail)

**5.1 Idle parameters:** Idle threshold = P19 days from state entry (a threshold flag within
the state, not a state transition; versioned). Idle counter unit = 1 per calendar day per
NetBox, aggregated per CSP per cycle for Payment OS. Idle counter pauses in RETRIEVAL_PENDING.
Accrual emission = daily (`P_ACO_EMISSION_CADENCE`; ACS owns its own clock), payload
`{csp_id, total_accrual_units, cycle_start, cycle_end, drill_down_ref}`. Accrual format = units
only, no rupees. **Carry fee cap (BDN-ACS-01, MANDATORY):** hard-capped at
`P_ACO_MAX_CARRY_CAP` per device regardless of write-off timing; cannot be configured away.

**5.2 Retrieval parameters:** Max retrieval window = P20 days from RETRIEVAL_PENDING entry
(unresolved beyond P20 → LOST, deterministic).

**5.3 Write-off parameters:** `P_ACO_WRITE_OFF_WINDOW` (device_writeoff_window) — days from
RETRIEVAL_PENDING entry before auto-write-off; tier Calibration; default still open (team
proposes value, decision B-AC-3). `P_ACO_EMISSION_CADENCE` (carry_fee_emission_cadence) —
tier Operational; default Daily. `P_ACO_MAX_CARRY_CAP` (carry_fee_hard_cap) — MANDATORY; tier
Calibration; default TBD. `P_ACO_DEVICE_VALUE` (standard_device_value) — from Rate Card; tier
Calibration; default TBD.

**5.4 Custody pattern parameters:** Pattern threshold = P21 failures in P22 rolling window
(deterministic, versioned). Signal format `{csp_id, failure_count, types[], window,
threshold_ref}`. Emission trigger = on threshold breach only.

**5.5 Condition classification:** Categories = FUNCTIONAL / DAMAGED / LOST (exhaustive for
v1). Input source = field inspection report from ops team. Damage tiers deferred to a future
version. Deposit eligibility = classification + condition_detail only, no factor/rupees.

**5.6 Ordering parameters:** `P-ACO-01` (device_dispatch_confirmation_window) — tier
Operational; default **72 hours**. `P_ACO_CSP_DEVICE_CAP` (csp_device_cap) — tier
Calibration; default **[REQUIRES HUMAN DECISION: specify numeric cap]** — still unresolved in
the locked doc itself.

**5.7 Recovery parameters:** `P_RECOVERY_WINDOW` = 7 days (604,800s), owner SPR — deadline for
CSP to recover device, TAS marks OVERDUE after. `P_RECOVERY_MAX_WINDOW` = 30 days
(2,592,000s), owner SPR — terminal deadline driving CUSTOMER_RECOVERY_PENDING → LOST. No manual
extension in v1. `P_RECOVERY_PAYOUT` = ₹50, owner SPR — Compensation OS reads this value; ACS
itself does not know the amount (zero-monetary-constants rule holds even here).

**5.8 Parameter naming:** P19, P20, P21, P22 are symbolic names governed via the Parameter
Dependency Map, consistent with all locked OSes.

No amendment adds a new named parameter to this section directly. The SD Architecture
Amendment's carry-fee narrowing (§4.2) changes **when** `P_ACO_MAX_CARRY_CAP`-governed fees
apply, not the parameter's value or the cap itself.

## §6 — Wave Assignment & Dependencies

Must lock before Exit OS. Payment OS v3.2 consumes signals from ACS. ACS depends only on
operational signals and the assignment feed. Dependency direction: Asset Custody → Payment,
Exit.

**Upstream (locked):** NetBox assignment signal from Onboarding/Allocation OS (pending —
manual process exists); customer installation and deactivation from operational system
(exist); field inspection report from Ops team (exists, manual); physical handover
confirmation from Ops/field (exists, manual); Capacity OS cap `P_ACO_CSP_DEVICE_CAP`.

**Downstream (locked):** Payment OS v3.2 reads `CUSTODY_CARRY_FEE_ACCRUED`,
`DEPOSIT_ELIGIBILITY_UPDATED`, `CUSTODY_CONFIRMED` (Tranche 2), `ASSET_LIABILITY_SETTLED`.
Enforcement OS row struck through per S1-D (does not consume custody patterns). Exit OS reads
per-NetBox custody resolution status; write-off satisfies the custody gate for Tranche 2. CSP
Dashboard reads per-device state, idle counter, accrual units, classification.

**PENDING:** the CSP Bounded Agent amendment adds the Custody Reconciliation Service (CRS)
as a new upstream-adjacent actor (CRS proposes corrections; it is not itself a fact source ACS
reads from the way Onboarding/Allocation or Capacity OS are). The SD Architecture Amendment's
CUSTODY_TRANSFERRED transition adds a read-dependency on Payment OS's security-deposit
adequacy check — see **[FOR HUMAN REVIEW — see #7]** in §4.4 above, since this appears to
reopen a Payment-OS-deposit read dependency the locked doc's own v1.6 changelog records
deliberately removing.

## §7 — Interface Contract (full detail)

**7.1 Reads-from:** Onboarding/Allocation (assignment); operational system (installation,
`CL_DEACTIVATION_INITIATED`); Ops team field (handover confirmation, inspection report); CSP
self-report (loss declaration, auditable); Allocation OS future (reassignment decision); D&A
OS v1.7 (`REALLOCATION_INITIATED`); Exit OS v1.10 (exit-triggered retrieval,
`EXIT_COMPLETED`); Capacity OS (`P_ACO_CSP_DEVICE_CAP`); SR OS (`DEVICE_SWAP`).

**7.2 Writes-to:** Payment OS v3.2 receives `CUSTODY_STATE_CHANGED`,
`CUSTODY_CARRY_FEE_ACCRUED`, `CUSTODY_CONDITION_CLASSIFIED`, `CUSTODY_CONFIRMED`,
`ASSET_LIABILITY_SETTLED`. SR OS receives `DEVICE_SWAP_COMPLETED`. Telemetry Routing reads
`current_connection_id`. TAS reads `DEVICE_ENTERED_CUSTOMER_RECOVERY` /
`DEVICE_RECOVERY_CONFIRMED`. CSP Dashboard receives per-device state in real time. Audit
Trail receives an immutable log on every mutation. Ordering events, write-off events, and
recovery events are enumerated in full in Agent 1.1's underlying read (all Facts,
entity-scoped and partition-keyed as documented there).

**7.3 Command interface:** `POST /custody/device/{device_id}/recovery-confirmed` (CSP App),
gate = device in CUSTOMER_RECOVERY_PENDING and csp_id matches. `POST
/custody/device/{device_id}/internal-recovery` (Ops Tool), gate = device in
CUSTOMER_RECOVERY_PENDING.

**7.4 Write-back prohibition (locked, full text):** ACS never writes to Compensation OS (no
entitlement influence), Quality OS (no SLA state influence), the wallet ledger (no financial
mutation), routing state (no demand/allocation influence), or Enforcement posture (emits
pattern signal only — Enforcement decides).

**Resolved (previously flagged, now checked against full text):** CRS's "propose, ACS writes"
model (§4.4) does not name any of the five specifically-prohibited write targets above — CRS
mediates a *proposal*, and the resulting write, if any, still lands only in ACS's own custody
state tables (the same tables every other transition already writes to). Nothing in the
locked write-back prohibition is worded as a general "ACS may not accept externally-proposed
triggers" rule — it is a specific list of five other OSes' domains ACS must not write into.
On that basis, CRS's design does not violate §7.4 as written. **No longer flagged for human
review**; if CRS's actual implementation is later found to write anywhere outside ACS's own
custody tables, that would be a new, separate violation to catch at build-review time, not a
merge-time doc conflict.

## §8 — Invariants (full text)

- **INV-ACO-01** Single Source of Custody Truth — ACS is the only authoritative source for NetBox custody; no other OS may override or cache it.
- **INV-ACO-02** Forward-Only State Machine — transitions are irreversible; errors are corrected via forward-effective entries.
- **INV-ACO-03** Zero Monetary Constants — no rupee values anywhere; only units and classifications.
- **INV-ACO-04** No Governance Consequence — ACS never applies posture, routing, bonus, or wallet actions.
- **INV-ACO-05** Idle Counter Integrity — increments only in CUSTODIED/IDLE, pauses in RETRIEVAL_PENDING/DEPLOYED/terminal; P19 threshold is a flag, not a state change.
- **INV-ACO-05a** Idle Counter Reset — resets to 0 on DEPLOYED or REASSIGNED, no residual carry.
- **INV-ACO-06** Pattern Signal Determinism — fires only on a P21-in-P22 breach, no discretionary signals.
- **INV-ACO-06a** Pattern Signal Symmetry — breach emitted once per window, clear emitted once per correction.
- **INV-ACO-07** Classification Factuality — classification comes from field inspection only, no inference, no auto-classification.
- **INV-ACO-08** Retrieval Window Determinism — RETRIEVAL_PENDING → LOST only after P20 days, no manual override.
- **INV-ACO-09** Accrual Emission Completeness — every cycle must account for every idle NetBox, no partial emission.
- **INV-ACO-10** Deposit Eligibility Factuality — emits classification + detail only, no rupees, no factor; Rate Card maps.
- **INV-ACO-11** Custody Confirmation Completeness — fires only when ALL devices are terminal; write-off satisfies this for written-off devices.
- **INV-ACO-12** Ordering Gate — no device may enter CUSTODIED without passing REQUESTED→APPROVED→DISPATCHED; emergency exceptions require an explicit logged Ops override.
- **INV-ACO-13** Single Active Order — at most one active ordering record per csp_id at any time.
- **INV-ACO-14** Cap Enforcement at Ordering — `P_ACO_CSP_DEVICE_CAP` evaluated at REQUESTED→APPROVED; exceeding it mandates REJECTED, no override path.
- **INV-ACO-15** Carry Fee Bounded — accrual hard-capped at `P_ACO_MAX_CARRY_CAP` (mandatory); total device liability always finite and computable.
- **INV-ACO-16** Write-Off Is Deterministic — fires automatically at `P_ACO_WRITE_OFF_WINDOW`; no manual intervention can delay/prevent it.
- **INV-ACO-17** Write-Off Feeds Pattern Detection — every `DEVICE_WRITE_OFF_CONFIRMED` updates `CUSTODY_PATTERN_UPDATED`.
- **INV-ACO-18** DEPLOYED must have non-null `current_connection_id` — binding must occur before DEPLOYED.
- **INV-ACO-19** DEVICE_SWAP is atomic — zero or two devices mapped to a connection at any point, never one.
- **INV-ACO-20** On DEPLOYED exit, `last_connection_id` = `current_connection_id` before clearing, and persists through subsequent states.
- **INV-ACO-21** One connection per device — `current_connection_id` is a single value.
- **INV-ACO-22** A connection must NEVER become ACTIVE before a binding exists.
- **INV-ACO-REC-01** A device in CUSTOMER_RECOVERY_PENDING cannot be re-deployed.
- **INV-ACO-REC-02** Carry fee must not accrue during CUSTOMER_RECOVERY_PENDING.
- **INV-ACO-REC-03** Idle counter must not start during CUSTOMER_RECOVERY_PENDING.
- **INV-ACO-REC-04** A device is not considered CSP-held during CUSTOMER_RECOVERY_PENDING.
- **INV-ACO-REC-05** `current_connection_id` = null on DEPLOYED→CUSTOMER_RECOVERY_PENDING.
- **INV-ACO-REC-06** LOST from CUSTOMER_RECOVERY_PENDING carries `lost_reason` = NOT_RECOVERED_FROM_CUSTOMER, distinct liability from CSP_CUSTODY_LOST.
- **INV-ACO-REC-07** RETRIEVAL_PENDING from CUSTOMER_RECOVERY_PENDING carries `retrieval_reason` = EXIT_DURING_RECOVERY and `csp_never_had_custody` = true.
- **INV-ACO-REC-08** A pickup task does not auto-close.
- **INV-ACO-REC-09** DEPLOYED→IDLE direct transition does not exist — must go through CUSTOMER_RECOVERY_PENDING.

**PENDING — new invariants introduced by the three amendments:**

| Invariant | Source | Statement (as given in source) | Status |
|---|---|---|---|
| `INV-ACO-SD-01`–`06` | SD Architecture Amendment | Six new invariants supporting the PENDING_CSP_RECEIPT split, narrowed carry-fee scope, and CUSTODY_TRANSFERRED transition. Full text not captured by Agent 1.1/2.1 (amendment source out of these agents' scope) — IDs and topic only. | PENDING |
| `INV-ACO-CUSTOMER-01` *(renamed from INV-ACS-CUSTOMER-01, resolved 2026-09-07)* | CSP Bounded Agent amendment | Blocks any CSP-initiated transition out of DEPLOYED while Connection Lifecycle OS shows the original customer still active or paused-within-window. | PENDING |
| `INV-ACO-OWN-CSP-01` *(renamed from INV-ACS-OWN-CSP-01, resolved 2026-09-07)* | CSP Bounded Agent amendment | No cross-CSP action — a CSP cannot use CRS to act on another CSP's custody record. | PENDING |
| `INV-ACO-AGENT-01` *(renamed from INV-ACS-AGENT-01, resolved 2026-09-07)* | CSP Bounded Agent amendment | CRS cannot bypass any existing ACS invariant. | PENDING |
| `INV-ACO-AGENT-02` *(renamed from INV-ACS-AGENT-02, resolved 2026-09-07)* | CSP Bounded Agent amendment | Audit fields are mandatory on every CRS-mediated write. | PENDING |
| `INV-ACO-AGENT-03` *(renamed from INV-ACS-AGENT-03, resolved 2026-09-07)* | CSP Bounded Agent amendment | ACS does not author events belonging to other OSs. | PENDING |
| `INV-ACO-REPLACEMENT-01` *(renamed from INV-SD-REPLACEMENT-01, resolved 2026-09-07 — ID is a proposed default, not yet separately confirmed)* | Faulty Device Replacement Amendment | No eligibility recalculation, no SD assessment, no loss charge, and no carry fee during a 1-for-1 fault-replacement swap. | PENDING |

**[FOR HUMAN REVIEW — see #8]** `INV-ACO-REPLACEMENT-01` (renamed from INV-SD-REPLACEMENT-01,
resolved 2026-09-07) governs what the *security deposit / Payment OS side* does (or rather,
does not do) in response to an ACS-emitted fault event — the amendment's own source text notes
this invariant technically belongs to SD/Payment OS, not ACS OS. The rename to the INV-ACO-
convention is settled; whether it should be numbered and homed in this document at all, or
cross-referenced here and actually defined in Payment OS's own locked doc / amendment set
instead, is still open.

**[FOR HUMAN REVIEW — see #9]** the CSP Bounded Agent amendment states that its forward-only
reconciliation approach (any reversed liability is forward-settled at the next reconciliation
cycle, never a retroactive ledger rewrite — consistent with locked `INV-ACO-02`/E1 above)
revises how "Decision 12 / the ₹200 non-recovery charge reversal" is treated, making
`CSP_CUSTODY_LOST` and `NOT_RECOVERED_FROM_CUSTOMER` symmetric. Checked against the now-full
invariant list (`INV-ACO-01`–`22`, `INV-ACO-REC-01`–`09`), parameter list (§5), and trade-off
list (§9) above: no ID or entry named "Decision 12" or a ₹200 figure appears anywhere in
Agent 1.1's full locked-doc read. This remains a dangling cross-reference that cannot be
resolved from source content alone — locate the reference (likely a Payment OS or Compensation
OS decision log entry) or have the amendment replace it with a resolvable citation.

## §9 — Trade-Offs (full text)

- **TRD-ACO-01** Daily per-device vs aggregated-only → chose daily internal tracking with aggregated per-CSP emission.
- **TRD-ACO-02** Idle pause during RETRIEVAL_PENDING → chose to pause counter + accrual, for fairness (P4); P20 caps the gaming window.
- **TRD-ACO-03** Binary vs tiered damage classification → chose binary (FUNCTIONAL/DAMAGED/LOST) for v1.
- **TRD-ACO-04** Pattern on breach only vs continuous → chose breach-only signal.
- **TRD-ACO-05** Accrual units vs pre-computed rupees → chose units only, Payment multiplies.
- **TRD-ACO-06** Pre-FPV signal vs new FPV category → chose signal to the existing classification engine.
- **TRD-ACO-07** Write-off vs recovery effort → chose auto-write-off after a fixed window; rationale: at a 70–90% non-return rate in ops reality, prolonged recovery isn't cost-effective. Flip trigger: if return rate improves above 50% after the write-off window, consider increasing `P_ACO_WRITE_OFF_WINDOW`.

No amendment restates or revises a trade-off entry directly. Checked against the full text
above: none of TRD-ACO-01–07 make a claim about "system-initiated transitions only" as the
exclusive source of truth (the closest candidates, TRD-ACO-06 and TRD-ACO-07, concern signal
routing and write-off timing, not truth-source exclusivity) — so the CSP Bounded Agent
amendment's field-reality-evidence framing (§1) does not directly contradict any specific
recorded trade-off; it simply isn't addressed by one.

**[FOR HUMAN REVIEW — see #11]** TRD-ACO-03 (binary FUNCTIONAL/DAMAGED/LOST classification,
"binary for v1") is stale relative to the Faulty Device Replacement Amendment, which
effectively splits this into three categories (FAULT / DAMAGE / LOSS) without formally
revising this trade-off's own text. Recommend rewriting TRD-ACO-03 once the Faulty Device
Amendment's boundary is adopted. Additionally, the amendments imply five new trade-offs with
no formal `TRD-ACO-` code yet: carry-fee narrowed to IDLE-only (SD Amendment); CSP-as-bounded-
agent vs. pure adherent (CRS Amendment); reversed liabilities forward-settle, never
retroactively (CRS Amendment); CRS starts only post-audit (CRS Amendment); fault/damage
ambiguity defaults to FAULT (Faulty Device Amendment). Decide whether to assign codes to these
five at merge time, consistent with this doc's own convention.

## §10 — Structural Assumptions (full text)

- **ASM-ACO-01** Unique NetBox ID — system-wide unique ID persists across custody transfers.
- **ASM-ACO-02** Field Ops Capacity — ops can inspect/retrieve within reasonable timelines; P20 is the backstop.
- **ASM-ACO-03** Single Custodian — one CSP per device at any time, no shared custody.
- **ASM-ACO-04** Assignment Signal Exists — currently manual until Allocation OS exists.
- **ASM-ACO-05** Deployment Signal Exists — operational system emits install/deactivation linked to NetBox ID.
- **ASM-ACO-06** Deposit + Factor External — deposit value and claim factor live in Rate Card/Payment; ACS emits classification only.
- **ASM-ACO-07** DEVICE_BOUND_TO_CONNECTION comes from CSP_APP.
- **ASM-ACO-08** Telemetry routing reads `current_connection_id` with a 60-second swap handoff, no overlap, no orphan.
- **ASM-ACO-09** DEVICE_SWAP is emitted by SR OS; every swap traces to a complaint_id; SR OS validates guards G6–G8.
- **ASM-ACO-10** CL OS T2 verifies binding before ACTIVE.

No amendment content maps cleanly onto this section. Note for the human reviewer: PENDING
amendment #4/#4.3's proposed T_FAULT_01–03 mechanism (§4.3 above) has no stated complaint-id
requirement, which is in some tension with ASM-ACO-09's "every swap traces to a complaint_id"
assumption for the *existing* DEVICE_SWAP path — this is the same underlying issue already
captured as **[FOR HUMAN REVIEW — see #4]**, not a separate item.

## §11 — Feedback Loops (full text)

**Self-correction loop:** carry-fee acts as a behavioral signal — a CSP sees idle devices
costing money and deploys or returns them. Framed explicitly as not punishment, but making
custody cost visible so the CSP can self-correct; the carry fee cap bounds the cost so it
can't accumulate indefinitely.

Participates in: **LOOP-SYS-03** (carry-fee accrual signal, economic arm of the recovery
loop, self-correcting); **LOOP-SYS-04** (custody confirmation for exit; Exit + Payment
Tranche 2 depend on this; write-off is an alternative terminal resolution); **LOOP-FPV-01**
(custody pattern to Enforcement; write-offs feed pattern detection).

Does NOT participate in: **LOOP-SYS-01** (no quality signal interface); **LOOP-SYS-02** (no
routing interface).

No amendment adds or removes a feedback-loop participation. The CSP Bounded Agent amendment's
CRS mechanism is, in effect, a new correction channel feeding into the same self-correction
loop described above (a CSP now has a second way to make custody reality visible — via CRS —
in addition to the existing carry-fee cost signal) but doesn't change the loop's participants
or logic as recorded here.

## §12 — Failure Modes & Rollback (full text)

- **FM-ACO-01** Accrual Emission Failure → roll to next cycle, no partial emission, no double-charge.
- **FM-ACO-02** Missing Inspection Report → device stuck in RETRIEVAL_PENDING, ops escalation, idle paused, exit extends.
- **FM-ACO-03** Duplicate Assignment → reject the second; first-in-time holds; audit trail.
- **FM-ACO-04** Unlinked Customer Signal → queue for reconciliation, no state inference.
- **FM-ACO-05** Pattern Signal Desync → re-evaluate on correction, emit pattern-clear per INV-ACO-06a.
- **FM-ACO-06** Mass Retrieval (CSP Exit) → queue all in RETRIEVAL_PENDING, each resolves independently, write-off path applies after `P_ACO_WRITE_OFF_WINDOW`.
- **FM-ACO-07** Binding missing at installation → device stays CUSTODIED, CL OS holds PENDING_INSTALL, `P_BINDING_WAIT` runs, expiry → INSTALLATION_FAILED.
- **FM-ACO-08** Swap guard failure (G1–G5) → rejected, no state change, SR OS notified, audit logged.
- **FM-ACO-09** Partial swap (atomic failure) → rollback both devices, forward-effective correction; INV-ACO-19 violation triggers a system alert.
- **FM-ACO-10** Orphaned binding → on `CL_DEACTIVATION_INITIATED`, lookup by `current_connection_id`; if not found, falls to FM-ACO-04.
- **FM-ACO-11** Telemetry handoff > 60s → stale data briefly, ops alert, self-heals.
- **FM-ACO-12** Swap on deactivating connection → deactivation clears `current_connection_id`, so G4 fails mechanically; either race ordering stays consistent.
- **FM-ACO-REC-01** `CL_DEACTIVATION_INITIATED` with no bound device → log warning, no state change.
- **FM-ACO-REC-02** Recovery confirmation but device not in CUSTOMER_RECOVERY_PENDING → log warning, return 200 (idempotent).
- **FM-ACO-REC-03** Exit triggered during CUSTOMER_RECOVERY_PENDING → T_REC_4 forces RETRIEVAL_PENDING with EXIT_DURING_RECOVERY.
- **FM-ACO-REC-04** `P_RECOVERY_MAX_WINDOW` expires during active internal recovery → terminal transition to LOST, no manual extension in v1.

**Rollback protocol:** no custody state transition is ever reversed; errors are corrected via
forward-effective entries with audit trail; a pattern-clear signal is emitted if a correction
drops the CSP below threshold; all corrections carry full provenance.

**[FOR HUMAN REVIEW — see #10]** checked against the full failure-mode list above: none of the
16 locked `FM-ACO-*`/`FM-ACO-REC-*` entries cover any of the three PENDING amendments' new
failure paths — specifically (a) a CRS-proposed correction that fails adjudication, (b) a
fault-verification step that cannot determine FAULT vs. DAMAGE/LOSS beyond the stated
"default to FAULT" rule, and (c) a `PENDING_CSP_RECEIPT` device that never resolves to
CUSTODIED (dispatched but receipt never confirmed — note this is a distinct scenario from the
already-covered `DISPATCHED → REJECTED (timeout)` ordering-stage timeout, since
PENDING_CSP_RECEIPT would sit *after* CUSTODIED-equivalent dispatch confirmation in the new
proposed flow). This is a gap rather than a conflict — flagging so a human reviewer can decide
whether new failure-mode entries should be authored as part of locking these amendments.

## §13 — Version History (key entries, condensed but faithful)

v1.0–v1.11.1: see Agent 1.1's full version history (condensed v1.0–v1.5 as superseded
scaffolding; v1.6 removed the Payment-OS-deposit read dependency on write-off — see
**[FOR HUMAN REVIEW — see #7]** above; v1.7–v1.9 documentation/canonicalization fixes; v1.10
added device binding/swap mechanics; v1.11 added CUSTOMER_RECOVERY_PENDING; v1.11.1
"OS Reconciliation fix phase," 2026-04-14, current LOCKED version). No amendment content in
this document changes past version-history entries; new entries for any amendment(s) approved
out of this draft would be added here at lock time (not authored by this agent).

**Also noted (locked-doc self-inconsistency, not a merge conflict):** the §13 "Cross-OS
Dependencies" sub-table in the source still labels every row "Asset Custody v1.8" despite the
document itself being v1.11.1 — a stale self-reference the source never updated through
v1.9–v1.11.1. Carried forward for awareness only.

## Appendix A — CSP Dashboard: Custody View

Level 1 (overview): Total Devices Assigned, Deployed, Idle (with idle-days range), Retrieval
Pending. Level 2 (per-device drill-down): NetBox ID, Current State, Idle Days counter,
Carry-Fee Accrual (capped at `P_ACO_MAX_CARRY_CAP`), Customer ID/location (if DEPLOYED), Last
State Change (date + trigger).

No amendment source read by Agent 2.1 proposes a dashboard-view change.

---

## For human review (every item this agent could not resolve from source content alone)

1. The CSP Bounded Agent amendment restates ACS's own Objective (§1) to explicitly include
   field-reality evidence, not just system-initiated transitions. Confirm whether the
   Objective statement itself should be reworded on merge, or whether CRS is meant to stay a
   pure input channel that doesn't change the Objective's own wording. — §1
2. The Faulty Device Replacement Amendment assumes fault reporting can flow through CRS
   (introduced by the separate, also-unapproved CSP Bounded Agent amendment). No fallback
   channel is stated if CRS does not land. — §4.2
3. The Faulty Device Replacement Amendment's 48-month age-based auto-approve threshold is an
   obvious pairing with the SD Architecture Amendment's new `device_commissioned_at` field,
   but neither amendment states the dependency, and the field doesn't exist in the locked doc
   yet. Confirm the intended source timestamp for the 48-month clock. — §4.2
4. The locked doc's existing DEVICE_SWAP `FAULTY_DEVICE` swap_reason (gated on an open SR OS
   complaint with diagnosis complete) and the PENDING Faulty Device Replacement Amendment's
   FAULTY_RETURN_PENDING / T_FAULT_01–03 mechanism (gated on "verified fault," no stated
   complaint requirement) address the same real-world scenario with different gates.
   Determine whether the new mechanism supersedes, extends, or is meant to coexist with the
   existing swap_reason path. — §4.3, §10
5. The CSP Bounded Agent amendment's production go-live depends on a separate, also-unmerged
   CAEO companion amendment in a different OS (precondition for Connection Lifecycle OS's
   `T_CL_REACTIVATE`). This cross-OS sequencing needs confirmation from outside this OS's own
   Part A agents. — §4.4
6. The SD Architecture Amendment's CUSTODY_TRANSFERRED transition and the CSP Bounded Agent
   amendment's T_AGENT_01–07 / T_OPS_RET_01–06 transitions were authored independently but
   both touch custody-of-record changes and RETURNED-adjacent reconciliation. Agent 2.1
   flagged this as needing a consistency check if both merge; that check has not been done.
   — §4.4
7. CUSTODY_TRANSFERRED's gate on a Payment OS security-deposit adequacy check would be a new
   ACS→Payment read-dependency. The locked doc's own v1.6 version history records deliberately
   *removing* a Payment-OS-deposit read dependency from the write-off path, and states the
   no-read-dependency posture as a design principle in two places (§4.4 T_WRITEOFF, §6.5).
   Confirm whether this amendment's gate is an intentional, narrow exception or should be
   redesigned to preserve that principle. — §4.4, §6, §13
8. `INV-SD-REPLACEMENT-01` (from the Faulty Device Replacement Amendment) governs
   Payment/SD-side behavior, not ACS behavior — the amendment's own text says it technically
   belongs to SD/Payment OS. Decide whether it should be homed in this document at all. — §8
9. "Decision 12 / the ₹200 non-recovery charge reversal," referenced by the CSP Bounded
   Agent amendment as being revised by its forward-only reconciliation rule, does not match
   any ID or entry in Agent 1.1's now-complete read of the locked doc's invariants,
   parameters, or trade-offs. Locate the reference or replace it. — §8
10. None of the 16 locked failure-mode entries (`FM-ACO-*`/`FM-ACO-REC-*`) cover the three
    PENDING amendments' new failure paths (failed CRS adjudication, undecidable FAULT vs.
    DAMAGE/LOSS beyond "default to FAULT," a PENDING_CSP_RECEIPT that never resolves). Decide
    whether new failure-mode entries should be authored as part of locking these amendments.
    — §12
11. TRD-ACO-03 (binary damage classification) is stale relative to the Faulty Device
    Amendment's FAULT/DAMAGE/LOSS three-way split, and five new trade-offs implied by the
    amendments have no formal `TRD-ACO-` code yet. Rewrite TRD-ACO-03 and decide whether to
    assign codes to the five new ones at merge time. — §9
12. **INV-ACO-07** ("Classification Factuality — no auto-classification") is in tension with
    the Faulty Device Replacement Amendment's age-based auto-approve path (48 months, no field
    inspection). Human Reviewer 1's own working draft proposes a reading reconciling the two,
    but flags it as still awaiting a named reviewer's ("Dhruv's") formal sign-off before it can
    be treated as settled. — §4.2, §8
13. **INV-ACO-11** (Custody Confirmation Completeness — fires only when ALL devices are
    terminal) is not reconciled against the CRS Amendment's LOST-can-reverse-to-IDLE/DEPLOYED
    mechanism: if a device counted as terminal for a prior CUSTODY_CONFIRMED evaluation is
    later resurrected out of LOST, the amendment doesn't say what happens to that
    already-fired confirmation signal. — §8
14. **INV-ACO-REC-04** ("not considered CSP-held" during CUSTOMER_RECOVERY_PENDING) may
    conflict with the SD Architecture Amendment's exposure table, which counts
    CUSTOMER_RECOVERY_PENDING as "in exposure" for CSP risk purposes. These are likely two
    different concepts (custody-held vs. risk-exposed) but are not explicitly reconciled as
    such anywhere in source. — §8
15. Six of the nine Primitives listed in §3 (P5, E1, E2, E3, F1, F4) reuse a company-wide
    primitive code for a meaning specific to this OS, rather than a locally-scoped code.
    Decide whether to repoint to unused codes or formally rename. — §3
16. `INV-ACO-SD-01`–`06` (SD Architecture Amendment's new invariants, IDs/topics only in this
    draft — full text out of Agent 1.1/2.1 scope): `INV-ACO-SD-05` ("Zero Monetary Constants")
    appears to duplicate the locked `INV-ACO-03`. Recommend consolidating under one ID rather
    than keeping both once merged. — §8
17. The CSP Dashboard (Appendix A) has no surface today for the new "exposure" concept (SD
    Amendment), the new PENDING_CSP_RECEIPT / FAULTY_RETURN_PENDING states, or the new CRS
    correction-submission flow — none of the three amendments proposes a dashboard change, but
    all three make today's dashboard incomplete if adopted. Decide whether dashboard scope
    belongs in this merge or a separate follow-up. — Appendix A
18. "PUT creation" — the term the amendment source uses for what triggers the 21-day payout
    window (CUSTOMER_RECOVERY_PENDING → RETURNED) — is not defined in either the locked doc or
    any amendment. Needs a plain-language definition from source before it can be written into
    a locked document as settled fact.
19. Structural gaps unaffected by any pending amendment, carried forward for awareness: no
    Message Block Hooks section exists for several new notification-worthy events this draft
    introduces (DEVICE_RECALL_INITIATED, DEVICE_REPLACEMENT_ISSUED, CRS correction
    approvals/rejections), and no Determinism Certification exists despite the source being
    marked LOCKED — neither gap is created or closed by any amendment here.

**Also carried forward, not a merge conflict but worth the reviewer's attention:** the SD
Architecture Amendment is dated 2026-05-14 — a month after the locked doc's own v1.11.1 lock
date (2026-04-14) — yet it amends against v1.9/v1.10/v1.11 base text rather than against
v1.11.1 itself. Agent 2.1 confirmed none of its 8 patches appear in the locked doc's state
list, so it is genuinely unmerged rather than stale, but the version-base mismatch was not
independently resolved by either source agent and is worth a quick sanity check before this
amendment is acted on.

## Rerun changelog — disposition of the 11 prior review items

| # (old) | Topic | Disposition this rerun |
|---|---|---|
| 1 | Objective restatement (CRS field-reality evidence) | **Kept** — genuine editorial call. Now item #1. |
| 2 | RETURNED trigger redefinition / classification decoupling | **Resolved, folded into prose** — full text shows the locked doc already tolerates RETURNED with inspection pending and already treats DAMAGED as a separately-triggered state; the amendment reads as terminology clarification, not a structural conflict. No longer a numbered item. |
| 3 | Faulty amendment's CRS dependency, no fallback | **Kept.** Now item #2. |
| 4 | 48-month clock / `device_commissioned_at` pairing | **Kept**, confirmed against full v1.10/v1.11 field list that the field genuinely doesn't exist yet. Now item #3. |
| 5 | FAULTY_DEVICE swap_reason vs. new T_FAULT mechanism | **Kept**, sharpened with the actual G1–G8 guard text (SR-complaint requirement vs. none). Now item #4. |
| 6 | CAEO cross-OS dependency | **Kept**, unaffected by the 1.1 rerun (genuinely cross-OS). Now item #5. |
| 7 | CUSTODY_TRANSFERRED vs. T_AGENT/T_OPS_RET consistency | **Kept**, unaffected (Agent 2.1's own scope note, not resolvable here). Now item #6. |
| 8 | CRS write-back prohibition compliance | **Resolved** — full §7.4 text is a specific five-item list that CRS's design doesn't touch; folded into prose in §7, no longer flagged. |
| 9 | `INV-ACO-REPLACEMENT-01` (renamed from INV-SD-REPLACEMENT-01) homing | **Kept.** Now item #8. |
| 10 | "Decision 12" dangling reference | **Kept**, now explicitly checked against the complete invariant/parameter/trade-off lists and still unresolvable. Now item #9. |
| 11 | Missing FM-ACO-* entries for amendment failure paths | **Kept**, confirmed against the complete 16-entry failure-mode list. Now item #10. |
| — | (new) | CUSTODY_TRANSFERRED's Payment-OS-deposit read-dependency vs. the locked doc's v1.6 removal of exactly that kind of dependency — **surfaced for the first time** by having full §4.4/§6.5/§13 text available. New item #7. |

**Net: 11 → 10 numbered review items** (2 resolved and folded into prose, 1 new item
surfaced by the fuller text, 8 carried forward unchanged in substance). The one
non-merge-conflict "carried forward" dating-anomaly note is unchanged and not counted in
either total.
