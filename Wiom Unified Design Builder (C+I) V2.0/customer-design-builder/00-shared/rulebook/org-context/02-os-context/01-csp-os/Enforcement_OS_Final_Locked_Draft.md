# WIOM Enforcement & FPV Operating System — v1.10.1 (Locked) + Amendments Merged
### Draft for human review and locking — prepared by Agent 12.8 (rerun 2026-09-10)

> **What this document is:** the current locked Enforcement (& FPV) OS document (v1.10.1),
> merged with the amendment content that bears on Enforcement OS found in
> `working_amendments/` (principally the `QUALITYAMENDMENTS_1605` package and the
> onboarding/ACS touchpoints), reproduced in the document's own OSTF 13-section house
> format — not a review report and not an OSTF-rubric scored verdict. Every place where the
> locked text and an amendment don't cleanly combine, or where this agent cannot determine
> the right call from source content alone, is marked inline with **[FOR HUMAN REVIEW — see
> #N]** and listed at the end. Nothing ambiguous has been silently resolved.
>
> **Sources:** Agent 1.8 (locked-doc read, re-read complete 2026-09-10 — full section-by-section
> transcription of all 13 OSTF sections, the Parameter Table, Version History, and Document
> Certification, 431 lines, no truncation) and Agent 2.8 (amendment mapping, complete
> 2026-09-07, content-verified — corrected from an earlier "no amendment" finding after a full
> content re-check). This agent does not re-read `wiom-os-docs` or `csp-os-yaml` itself, and
> does not take anything from Agent 4.8's OSTF-rubric review — only 1.8 + 2.8 feed this draft.
>
> **Rerun note (2026-09-10):** the prior version of this draft (2026-09-07) carried a disclosed
> gap: most of the OS's own sections were not transcribed verbatim because Agent 1.8's original
> read captured only document-hygiene findings, not section content. Agent 1.8 has since been
> re-read in full and this draft has been rebuilt against that complete transcription. The old
> item #12 ("multiple sections not transcribed verbatim — whole document") is retired; every
> other previously flagged item is preserved below, renumbered, with its full surrounding
> content now present instead of a placeholder.

---

## Parameter Table (Calibration Mode)

All parameters use symbolic IDs; numeric values are set during calibration, not hardcoded in
the OS document. Enforcement's own evaluation cadence is **not independently set** — it is
derived from Quality OS parameters (Enforcement never evaluates faster than Quality; it reads
new Quality state only when Quality publishes one).

| Param ID | Name | Description | Value |
|---|---|---|---|
| E01 | Pattern Watch Entry | PATTERN_WATCH enters immediately on the first QUAL_STATE_AT_RISK evaluation window. Structural, not tunable. | 1 (fixed) |
| E02 | Restriction Entry | Number of consecutive evaluation windows at QUAL_STATE_NON_COMPLIANT before escalation from PATTERN_WATCH to RESTRICTED. | `[___]` windows (calibration-set) |
| E03 | Pre-Exit Entry | Number of consecutive evaluation windows at QUAL_STATE_NON_COMPLIANT beyond RESTRICTED before the PRE_EXIT signal fires. | `[___]` windows (calibration-set) |
| E04 | FPV Investigation Window | Maximum duration an FPV investigation may run before resolution is required (days). | `[___]` days (calibration-set) |
| E05 | FPV Suspension Auto-Trigger | Whether FPV_FLAGGED auto-escalates to SUSPENDED once E04 expires without resolution. | `true` (mandatory, non-configurable) — FPV investigations must always terminate; auto-escalation on E04 expiry is unconditional |
| E06 | Recovery Freeze Behavior | On QUAL_STATE_RECOVERY: Enforcement holds current posture, no further escalation, no rollback. | HOLD (structural) |
| E07 | Recovery Clear Behavior | On QUAL_STATE_COMPLIANT: Enforcement auto-clears to ENF_STATE_CLEAR, no manual reset, no probation. | AUTO_CLEAR (structural) |
| P_FPV_EVIDENCE_WINDOW | FPV Evidence Window | Time window for collecting evidence per the FPV Classification Rules (§3.2) before an FPV determination is made. | TBD |
| P_FPV_APPEAL_WINDOW | FPV Appeal Window | Time window for a CSP to submit new evidence for re-evaluation (one appeal only). | TBD |

**OS-local vs. canonical IDs:** E01–E07 and P_FPV_* are OS-local shorthand keys used only
inside this document's prose. The canonical SPR-registered parameter IDs are **P06–P08, P15,
P162–P163** — code and any cross-OS reference must use the SPR canonical P-numbers, not the
local E/P_FPV labels. Confirmed unchanged by the current SPR v1.22 amendment (Quality OS
v1.16.3 + Compensation OS v2.6 scope, 24 new params / 8 retirements, none touching this range).

**Parameter Constraint:** Enforcement evaluation cadence is not independent of Quality. When
Quality updates state per QUAL P01 (Quality's own evaluation-cycle parameter), Enforcement
reads the new state on that same cycle boundary. Enforcement never evaluates faster than
Quality — there is no separate Enforcement polling clock.

---

## Section 1 — Objective

The Enforcement & FPV OS determines a CSP's eligibility posture based on two independent
inputs: sustained quality states (the **performance track**) and integrity events (the **FPV
track**, "FPV" = Fraud / Pattern Violation). It converts Quality's truth-telling into
participation consequences — it is the OS that turns "Quality says this CSP is
non-compliant" into "this CSP is now restricted."

| Dimension | Specification |
|---|---|
| Single failure prevented | CSPs with sustained quality degradation or integrity violations continuing to operate without consequences. |
| System role | Eligibility posture determination only. Enforcement does NOT compute SLA, routing, bonuses, or exit decisions itself — it emits triggers that downstream OSes consume and act on. |
| Architecture position | Directly downstream of Quality OS. Reads Quality's composite states. Emits triggers to Compensation OS, Demand & Allocation OS, Exit OS. Also emits CAPABILITY_RESET_TRIGGERED to CI OS (Capability Intervention OS). |

**Design Principle (division of labor across the cluster):** Quality produces truth.
Enforcement decides eligibility posture. CI OS governs recovery. Allocation decides exposure.
Compensation decides payout. Exit decides participation end. Each OS owns exactly one
dimension — this is the separation-of-concerns backbone the rest of the document enforces.

## Section 2 — Primitive Mapping

| Primitive ID | Primitive Name | Enforcement Application |
|---|---|---|
| P6 | Pattern-Based Enforcement | Core primitive for this OS. Enforcement evaluates *sustained* Quality states, not individual events — escalation is purely pattern-based (consecutive-window counting), never single-incident-triggered on the performance track. |
| P8 | Role-Appropriate Visibility | PATTERN_WATCH is internal (CSP never sees it). RESTRICTED is visible to the CSP. PRE_EXIT is internal to Enforcement — Exit OS, not Enforcement, owns communication about it. |
| P10 | Exit Easier Than Violation | Pre-exit signal logic is deliberately non-punitive. PRE_EXIT triggers a B1 viability assessment via Exit OS, and PRE_EXIT *requires* CI_EXIT_RECOMMENDED — a CSP must have already gone through capability intervention before Enforcement will move them toward exit. |
| P11 | Replaceability | Both the termination path (FPV/integrity) and the pre-exit path (performance) implement replaceability — the system can remove any CSP through a deterministic process, with no permanent-CSP exception. |
| OSTF §4.9 | System-Wide Invariant: Visibility Before Consequence (VBC) | Not a PCA primitive but an OSTF system-wide invariant. Performance-track consequences are delayed by Quality's P15 (a visibility/notice-period parameter). The FPV/integrity track explicitly bypasses P15 — integrity violations get no notice delay. |
| P5 | Deterministic Governance | All transitions in both tracks are deterministic: same Quality-state sequence plus same parameters always produces the same outcome. No human discretion is exercised inside the state machine. |

## Section 3 — State Definitions

Enforcement runs **two parallel state machines that never merge** — a CSP can be in exactly
one state per track simultaneously (e.g., RESTRICTED on the performance track AND FPV_FLAGGED
on the integrity track at the same time; §7.1 governs which one's consequences win when both
are active). The Demand & Allocation OS's Gate3i serviceability patch
(`SERVICEABILITYAMENDMENTS_1704/Patch_DA_v1_10_Gate3i.md`) reads the resulting `SUSPENDED` and
`FPV_FLAGGED` posture values as pass/fail gate inputs — pure downstream consumption of these
already-locked values, proposing no change to the state set itself.

### 3.1 Performance Track

Purely reactive to Quality OS composite states. Enforcement never independently detects
performance degradation — it has no telemetry input of its own for this track.

| State ID | Label | Meaning | Entry Condition |
|---|---|---|---|
| ENF_STATE_CLEAR | Clear | No enforcement posture. Good standing. | Default state. OR reached via QUAL_STATE_COMPLIANT (auto-reset from any performance state). |
| ENF_STATE_PATTERN_WATCH | Pattern Watch | Monitoring mode. No consequences applied. Internal only — not shown to the CSP. | QUAL_STATE_AT_RISK, entered immediately (E01 = 1, i.e. on the very first AT_RISK window). |
| ENF_STATE_RESTRICTED | Restricted | Active consequence posture: routing taper + bonus pause. | QUAL_STATE_NON_COMPLIANT sustained for >= [E02] consecutive evaluation windows. |
| ENF_STATE_PRE_EXIT | Pre-Exit | Triggers Exit OS's B1 viability assessment. Requires CI_EXIT_RECOMMENDED as a precondition. | QUAL_STATE_NON_COMPLIANT sustained for >= [E03] windows *beyond* RESTRICTED, AND CI_EXIT_RECOMMENDED has been received from CI OS. |

**PRE_EXIT entry gate:** PRE_EXIT strictly requires CI_EXIT_RECOMMENDED — there is no bypass.
Every CSP that reaches PRE_EXIT has necessarily already been through CI (Capability
Intervention). If CI was never triggered for a CSP, that CSP cannot reach PRE_EXIT — the
degradation path must pass through CI first. This gate applies to the performance track only;
the integrity track's B2 exit path bypasses CI entirely (see §3.2/§9 INV-ENF-15).

**Architectural invariant (cross-OS, bilateral):** P101 <= E02. CI OS's intervention threshold
(P101) must be set at or below Enforcement's own exit-trigger threshold (E02). This guarantees
CI always fires before exit becomes possible for a given CSP — if P101 were ever set above E02,
a CSP could reach RESTRICTED-then-PRE_EXIT eligibility before CI had a chance to intervene.

### 3.2 Integrity Track (FPV)

An independent detection path. It does **not** consume Quality states at all. It is triggered
directly by fraud, asset damage, safety violations, and other integrity events reported via
telemetry, audit, field inspection, or customer complaint. It bypasses Quality's P15 notice
delay and bypasses the performance ladder entirely — an integrity event can jump a CSP straight
to FPV_FLAGGED regardless of where they sit on the performance track.

FPV determination is deterministic and rule-governed, not case-by-case discretionary. A
document called "EVS v1.0" was referenced in earlier drafts but never actually existed as a
separate document — the classification rules are now canonically defined **inline, in this
section**, per decision B-EN-1. Evidence for a determination must be collected within
P_FPV_EVIDENCE_WINDOW. Exactly one appeal is allowed, with new evidence, within
P_FPV_APPEAL_WINDOW — this is a deterministic re-evaluation against the same rules, not a
negotiation.

**FPV Classification Rules (inlined, formerly "EVS v1.0"):**

| FPV Type | Detection Source | Classification Criteria | Severity |
|---|---|---|---|
| DEVICE_DAMAGE | Field inspection report, telemetry anomaly | Physical damage confirmed by ops inspection; requires damage report + photo evidence. | SERIOUS (default); CRITICAL if a repeat pattern. |
| DISINTERMEDIATION | Telemetry, audit trail | CSP bypassing the Wiom platform for service delivery; evidence = traffic routing outside Wiom, or credential sharing with a third party. | SERIOUS |
| FRAUD | Audit, telemetry, financial reconciliation | Billing manipulation, fake installations (no customer at the stated location), credential misuse; evidence = audit-trail discrepancy + field verification. | CRITICAL |
| SAFETY | Field inspection, customer complaint | Unsafe electrical installation, fire hazard, structural risk; evidence = inspection report. | CRITICAL |
| DATA_MISUSE | Audit, customer complaint | Customer PII accessed or shared outside authorized use; evidence = access logs + complaint correlation. | CRITICAL |

**Concurrent FPV Rule (B-EN-2):** Exactly one investigation per CSP at a time — single-track.
If multiple FPV events arrive for the same CSP concurrently (e.g. DEVICE_DAMAGE + FRAUD both
land), the higher-severity event wins and becomes the active investigation; the lower-severity
event is queued and only processed after the active investigation resolves. Severity ordering:
CRITICAL > SERIOUS > WARNING.

**Investigation replacement (EN-J1):** If a *higher*-severity FPV event arrives while an
investigation is already active (CSP is FPV_FLAGGED), the current investigation is closed as
SUPERSEDED and a new investigation starts for the higher-severity event. The state itself stays
FPV_FLAGGED — only the investigation subject changes. The superseded investigation is logged
with `fpv_event_id`, `superseded_by`, `superseded_at`.

**FPV during SUSPENDED (EN-J2):** If a new FPV event arrives while the CSP is already
SUSPENDED: if the new event's severity is below CRITICAL, it is merely absorbed into the
existing suspension context (logged, no state change). If the new event is CRITICAL severity,
it forces an immediate SUSPENDED → TERMINATED transition.

| State ID | Label | Meaning | Entry Condition |
|---|---|---|---|
| ENF_STATE_FPV_CLEAR | FPV Clear | No active integrity investigation. Default state. | Default. OR an investigation resolved with no violation found. |
| ENF_STATE_FPV_FLAGGED | FPV Flagged | Integrity event detected; investigation active. Fires immediately (bypasses P15). | An FPV event is detected via telemetry, audit, field report, or customer complaint AND it meets the FPV Classification Rules (§3.2). |
| ENF_STATE_SUSPENDED | Suspended | Full operational suspension — CSP cannot receive new connections; existing ones are maintained. | Investigation confirms a violation per the Classification Rules. OR E04 (investigation window) expires without resolution — since E05 is always true, this escalation is mandatory. |
| ENF_STATE_TERMINATED | Terminated | Permanent exit from the network. Irreversible. Triggers the B2 exit path. | FPV confirmed at CRITICAL severity. OR suspension has exceeded [E04] x 2 without resolution. |

**Architectural Rule:** Where both tracks are active for the same CSP, §7.1's precedence rules
apply — integrity consequences always override performance consequences; there is no
redundant stacking of both sets of consequences.

## Section 4 — Risk / Overlay Dimensions

### 4.1 FPV Damage Classification Overlay

Maps each FPV type to where financial recovery is drawn from and who executes it (Enforcement
itself never executes recovery — see the Separation Rule below).

| Damage Type | Examples | Recovery Source | Financial Recovery Path | Receiving OS |
|---|---|---|---|---|
| DEVICE_DAMAGE | NetBox breakage, tampering, water damage, theft | NETBOX_DEPOSIT | Claim against the deposit; overflow to wallet if the deposit doesn't cover it. | Compensation OS, Exit OS |
| DISINTERMEDIATION | CSP bypassing Wiom, credential sharing | WALLET | Deduction from wallet. | Compensation OS, Exit OS |
| FRAUD | Billing manipulation, fake installations, credential misuse | WALLET | Wallet freeze + full audit + recovery. | Compensation OS, Exit OS |
| SAFETY | Unsafe installations, electrical hazards | WALLET | Remediation-cost deduction. | Compensation OS |
| DATA_MISUSE | Customer data misuse, privacy violations | WALLET | Regulatory-liability offset deduction. | Compensation OS, Exit OS |

**Separation Rule:** Enforcement only classifies the damage type. It does NOT execute the
financial recovery itself — Compensation OS applies the actual deductions, and Exit OS folds
any outstanding claims into settlement.

### 4.2 FPV Trigger Payload

The payload fields carried on every FPV trigger emission:

| Field | Type | Purpose |
|---|---|---|
| fpv_event_id | Unique ID | Traceability |
| csp_id | CSP identifier | Target |
| fpv_type | DEVICE_DAMAGE / DISINTERMEDIATION / FRAUD / SAFETY / DATA_MISUSE | Damage classification |
| recovery_source | NETBOX_DEPOSIT / WALLET | Which financial instrument to claim against |
| severity | WARNING / SERIOUS / CRITICAL | Determines escalation speed |
| damage_quantifiable | Boolean | Whether a financial amount can be estimated |
| estimated_amount | Number (INR) or null | Estimated loss, if quantifiable |
| evidence_reference | Document/photo/telemetry ID | Audit trail |
| integrity_bypass | true (always) | Confirms this event bypasses P15 |
| timestamp | ISO datetime | Event time |

## Section 5 — System Lever Inventory

Ten total levers, split across the two tracks:

| Lever ID | Name | Type | Track | Description |
|---|---|---|---|---|
| ENF_LEVER_PERF_EVAL | Performance Evaluation | Scheduled | Performance | Reads Quality state at each cycle; updates enforcement state. |
| ENF_LEVER_PATTERN_ENTRY | Pattern Watch Entry | Automatic | Performance | Enters PATTERN_WATCH on AT_RISK. Structural (E01=1). |
| ENF_LEVER_RESTRICT | Restriction Activation | Automatic | Performance | Enters RESTRICTED; emits ENFORCE_TRIGGER_RESTRICTION. |
| ENF_LEVER_PRE_EXIT | Pre-Exit Signal | Automatic | Performance | Enters PRE_EXIT; emits ENFORCE_TRIGGER_PRE_EXIT; requires CI_EXIT_RECOMMENDED. |
| ENF_LEVER_RECOVERY_HOLD | Recovery Hold | Automatic | Performance | Freezes posture on RECOVERY — no escalation, no rollback. |
| ENF_LEVER_AUTO_CLEAR | Auto-Clear | Automatic | Performance | Resets to CLEAR on COMPLIANT — full reset, no probation. |
| ENF_LEVER_FPV_FLAG | FPV Flag | Event-driven | Integrity | Fires on an FPV event per §3.2; enters FPV_FLAGGED immediately (P15 bypass). |
| ENF_LEVER_SUSPEND | Suspension | Automatic | Integrity | Enters SUSPENDED; evidence verification is input only, the outcome itself is automatic once confirmed. |
| ENF_LEVER_TERMINATE | Termination | Automatic | Integrity | Enters TERMINATED; irreversible; triggers the B2 exit path. |
| ENF_LEVER_FPV_CLEAR | FPV Resolution | Manual (Calibration mode) / Automatic (Autonomous mode) | Integrity | Investigation resolved; returns to FPV_CLEAR if no action warranted. |

Lever count: 10 (matches the Document Certification's <=10 lever check).

*Forward-looking, not-yet-actionable:* Asset Custody OS's own pending CRS amendment
(`ACSAMENDMENT_0307.md`) proposes that Enforcement OS eventually gain **4 new pattern
triggers**, **2 new Enforcement-OS-emitted events** (`ENFORCEMENT_BEHAVIOURAL_REVIEW_FLAG`,
`ENFORCEMENT_INTEGRITY_FLAG`), and **7 new Tier-3 SPR parameters** (all thresholds/defaults
**TBD**) to police CRS-abuse patterns (e.g. repeated LOST→resurrection corrections). This is
Asset Custody OS's amendment, not Enforcement OS's own — it is not merged into the lever
inventory above, only noted here as a contingent future obligation. **[FOR HUMAN REVIEW — see
#10]**

## Section 6 — State Transition Logic

### 6.1 Performance Track Transitions

| From | To | Condition | Window | Trigger Emitted |
|---|---|---|---|---|
| CLEAR | PATTERN_WATCH | QUAL_STATE_AT_RISK detected. Immediate (E01=1). | 1 x QUAL P01 | None — internal only |
| PATTERN_WATCH | RESTRICTED | QUAL_STATE_NON_COMPLIANT for >= [E02] consecutive windows. | [E02] x QUAL P01 | ENFORCE_TRIGGER_RESTRICTION -> Compensation (bonus pause) + Allocation (routing taper) |
| PATTERN_WATCH | CLEAR | QUAL_STATE_COMPLIANT. Auto-clear. | Immediate | None — internal auto-clear |
| RESTRICTED | PRE_EXIT | QUAL_STATE_NON_COMPLIANT for >= [E03] additional consecutive windows beyond RESTRICTED, AND CI_EXIT_RECOMMENDED received. | [E03] x QUAL P01 | ENFORCE_TRIGGER_PRE_EXIT -> Exit OS (B1 assessment) |
| RESTRICTED | CLEAR | QUAL_STATE_COMPLIANT. Auto-clear, full reset. | Immediate | ENFORCE_TRIGGER_RESTRICTION_LIFTED |
| PRE_EXIT | CLEAR | QUAL_STATE_COMPLIANT. Auto-clear, full reset. | Immediate | ENFORCE_TRIGGER_RESTRICTION_LIFTED + ENFORCE_TRIGGER_PRE_EXIT_RESOLVED_VIABLE |
| ANY perf state | HOLD (no transition) | QUAL_STATE_RECOVERY. Holds current posture — no escalation, no rollback. PRE_EXIT persists through RECOVERY; the B1 assessment keeps running. | Duration of RECOVERY | None |

**Enforcement Never Rule:** Enforcement never independently measures wall-clock time. It counts
Quality evaluation windows only — "3 windows" means 3 Quality evaluation cycles, not 3 days.

**Counter Reset Rule:** The consecutive-window counters (E02, E03) reset to zero on COMPLIANT
only. RECOVERY *freezes* the count — it neither increments nor resets it. A pre-recovery window
count does not carry across a RECOVERY -> AT_RISK cycle (i.e. if a CSP goes AT_RISK, then
RECOVERY, then back to AT_RISK, the counter restarts rather than resuming from where it froze).

**CAPABILITY_RESET_TRIGGERED emission:** When Quality's state meets CI's own trigger rule
(AT_RISK sustained for P101 consecutive cycles, OR NON_COMPLIANT), Enforcement OS emits
CAPABILITY_RESET_TRIGGERED to CI OS, carrying `trigger_source_state` and `trigger_reason`.

### 6.2 Integrity Track (FPV) Transitions

| From | To | Condition | Trigger Emitted |
|---|---|---|---|
| FPV_CLEAR | FPV_FLAGGED | FPV event detected per the Classification Rules (§3.2). | ENFORCE_TRIGGER_FPV (immediate, P15 bypass, includes the damage payload) |
| FPV_FLAGGED | SUSPENDED | Investigation confirms a violation per §3.2. OR E04 expires (E05 always true — mandatory escalation). | ENFORCE_TRIGGER_SUSPENSION -> Allocation (routing=0) + Compensation (payout freeze) |
| FPV_FLAGGED | FPV_CLEAR | Investigation resolves; no violation confirmed. | ENFORCE_TRIGGER_FPV_CLEARED |
| FPV_FLAGGED | FPV_FLAGGED (self-transition) | EN-J1 investigation replacement: a new investigation_subject differs from the current one AND replacement is approved (i.e. the new event is higher severity per the Concurrent FPV Rule). | Update `investigation_subject`; reset the evidence-collection window; emit ENFORCEMENT_POSTURE_UPDATED with `reason_code = "FPV_SUBJECT_REPLACED"`. The event name for this self-transition itself is tagged `FPV_REPLACEMENT_TRIGGERED` in the document, but is **`[REQUIRES HUMAN DECISION]`** — see below. |
| SUSPENDED | TERMINATED | Severity = CRITICAL. OR suspension duration exceeds [E04] x 2. Irreversible. | ENFORCE_TRIGGER_TERMINATION -> Exit OS (B2), Compensation (settlement), Asset Recovery |
| SUSPENDED | FPV_CLEAR | Suspension reviewed; violation downgraded; CSP reinstated. | ENFORCE_TRIGGER_REINSTATEMENT |

**FPV Bypass Rule:** Every FPV trigger carries `integrity_bypass = true`. Emission is immediate
— there is no P15 notice delay on the integrity track, ever.

**`[REQUIRES HUMAN DECISION]` (RECON FIX-CRIT-013) — verbatim from the source:** "The
FPV_FLAGGED self-transition row added above models EN-J1 investigation replacement. Confirm
event name (FPV_REPLACEMENT_TRIGGERED vs. alternative). Confirm whether evidence collection
window resets on subject replacement." This is a pre-existing open item in the locked
document itself, not introduced by this merge. **[FOR HUMAN REVIEW — see #4]**

## Section 7 — Consequence Mapping

Enforcement's own role stops at emitting triggers — downstream OSes execute all actual
consequences (routing changes, payout freezes, exits, recovery).

| Trigger ID | Emitted When | Target OS | Expected Action |
|---|---|---|---|
| ENFORCE_TRIGGER_RESTRICTION | PATTERN_WATCH -> RESTRICTED | Compensation + Allocation | Bonus pause; routing taper. |
| ENFORCE_TRIGGER_RESTRICTION_LIFTED | RESTRICTED/PRE_EXIT -> CLEAR | Compensation + Allocation | Bonus resume; routing restore. |
| ENFORCE_TRIGGER_PRE_EXIT | RESTRICTED -> PRE_EXIT | Exit OS | B1 viability assessment. |
| ENFORCE_TRIGGER_PRE_EXIT_RESOLVED_VIABLE | PRE_EXIT -> CLEAR | Exit OS | Close B1 as viable. |
| ENFORCE_TRIGGER_FPV | FPV_CLEAR -> FPV_FLAGGED | Compensation + Investigation | Financial hold per damage type. |
| ENFORCE_TRIGGER_SUSPENSION | FPV_FLAGGED -> SUSPENDED | Allocation + Compensation | Routing = 0; payout freeze. |
| ENFORCE_TRIGGER_FPV_CLEARED | FPV_FLAGGED -> FPV_CLEAR | Compensation | Release hold. |
| ENFORCE_TRIGGER_REINSTATEMENT | SUSPENDED -> FPV_CLEAR | Allocation + Compensation | Routing restore; release freeze. |
| ENFORCE_TRIGGER_TERMINATION | SUSPENDED -> TERMINATED | Exit + Compensation + Asset Recovery | B2 exit; settlement; device recovery. |
| CAPABILITY_RESET_TRIGGERED | Quality meets the CI trigger rule | CI OS | Starts the capability-intervention lifecycle. |

**Consequence Separation:** Enforcement emits triggers and executes zero consequences itself.

**Signal-to-Event Mapping (ESR clarification):** the ten ENFORCE_TRIGGER_* names above are
OS-level *behavioral contracts* — labels for the semantic trigger, not literal event-bus
message types. On the actual event bus, all of them are delivered as a single canonical event,
`ENFORCEMENT_POSTURE_UPDATED` (per ESR §3.8). Downstream services consume that one event type
and derive which trigger fired from its `posture_state`, `dominant_track`, and `reason_code`
fields. The ENFORCE_TRIGGER_* names never appear as standalone ESR event types on the bus.
Compensation OS's own pending v2.6 amendment is built entirely around consuming this existing
`ENFORCE_TRIGGER_*` vocabulary and the §7.1 precedence rules below — it proposes no change to
either.

### 7.1 Downstream Precedence Requirements

Governs what happens when a performance-track state and an integrity-track state are active
for the same CSP at once and their consequences would otherwise conflict:

| Downstream OS | If Active Simultaneously | Precedence Rule |
|---|---|---|
| Allocation OS | RESTRICTION (taper) + SUSPENSION (routing=0) | SUSPENSION overrides. |
| Compensation OS | RESTRICTION (bonus pause) + SUSPENSION (payout freeze) | PAYOUT FREEZE overrides. |
| Exit OS | PRE_EXIT (B1) + TERMINATION (B2) | TERMINATION overrides. |

This is explicitly stated as not optional — downstream OSes must implement this precedence
logic themselves as an invariant, not merely as a convention.

## Section 8 — Cross-OS Interfaces

### 8.1 Reads-From (Inputs) — locked, current

| Source OS | What Is Read | Interface Type | Frequency |
|---|---|---|---|
| Quality OS | QUAL_STATE_COMPLIANT, AT_RISK, NON_COMPLIANT, RECOVERY, INSUFFICIENT_DATA | State subscription | Per cycle |
| Quality OS v1.15 | EVALUATION_CYCLE_CLOSED | Cycle-boundary event | Per evaluation cycle — a cycle-boundary summary carrying the composite plus domain states. |
| Telemetry / Audit | FPV events per the FPV Classification Rules (§3.2) | Event-driven | As detected |
| Quality OS (mediated) | Verified complaints flagged as integrity violations. Enforcement no longer reads Support OS directly for this — Quality OS now mediates, per INV-SR-18 / decision B-SR-6 (this superseded a prior direct Support-OS read). | Event-driven | As flagged |
| CI OS | CI_RECOVERY_CONFIRMED | Event-driven | On CI recovery |
| D&A OS | LOW_CONVERSION_PATTERN_DETECTED | Event-driven | On detection |
| CI OS v1.6 | CI_TERMINATED_BY_EXIT | Event-driven | Per event — triggers cleanup of active enforcement state on CSP exit: close any open FPV investigation, emit ENFORCEMENT_POSTURE_UPDATED with `reason_code = "CI_TERMINATED_BY_EXIT"`. |

**QUAL_STATE_INSUFFICIENT_DATA handling:** treated as a measurement gap, not a quality state.
Enforcement excludes an INSUFFICIENT_DATA window entirely from the E02/E03 consecutive
counters — no escalation, no de-escalation, no counter increment; the window is simply skipped.

**Explicit exclusion — COMPLAINT_VOLUME_ANOMALY_FLAG:** Enforcement OS must NOT consume this
event. It is visibility-only per INV-QU-19 (a Quality OS invariant). Full complaint-suppression
detection is deferred to a future "V2-01" scope. This exclusion is itself codified as
INV-ENF-18 (see §9). Corroborated, not contradicted, by the pending Quality OS v1.16.3
amendment (see below). `INVALID_RATING_PAYLOAD` is diagnostic-only and not consumed by
Enforcement — also confirmed unchanged.

**Pending additions (Quality OS v1.16.3 amendment, dated 2026-05-15, "Pending parallel lock
with: Enforcement & FPV OS" — not yet locked):** resolvable in content — nothing here is
ambiguous in what it asks Enforcement OS to adopt — but **not yet reflected** in the Reads-From
table above and not to be treated as live until Quality OS v1.16.3 itself locks:

- New invariant **QU-M-INV-04** (Quality OS's own invariant, imposed on downstream consumers
  including Enforcement): "Quality OS owns tier derivation end-to-end. ... Enforcement OS ...
  must NOT re-derive tier from raw OOR/Speed values." Confirmatory for Enforcement — the locked
  doc doesn't re-derive tier today — but should be adopted formally once Quality OS v1.16.3
  locks.
- New event `TELEMETRY_RELIABILITY_BREACH`: "INSUFFICIENT_DATA windows are excluded from
  Enforcement posture computation ... P17 counters must not increment." Extends the existing
  QUAL_STATE_INSUFFICIENT_DATA handling above; the specific new event name does not currently
  appear in Enforcement's own Reads-From table.
- New event `NOT_EVALUABLE_ZERO_BASE`: "Enforcement OS must ignore ... windows. No posture
  change. No pattern progression."
- New structural requirement, build-spec guardrail: "Enforcement OS must deterministically
  collapse simultaneous domain signals to a single posture. Within performance track, most
  severe domain state wins. No order-of-arrival dependence. Canonical severity ordering:
  NON_COMPLIANT > AT_RISK > COMPLIANT > INSUFFICIENT_DATA." Enforcement's own locked text does
  not currently state a multi-domain-signal collapse rule of its own — this would be new
  information Enforcement OS needs to formally adopt into this section.

**[FOR HUMAN REVIEW — see #8]** these four items are content-resolvable but adoption-timing is
not: should they be merged into Enforcement OS's own §8.1 now (as forward-declared / pending
text) or only at the point Quality OS v1.16.3 actually locks, given the parallel-lock
convention this OS pair already operates under?

**Also pending (CSP-lifecycle bundle, `ONBOARDINGCHANGES_1604/`):** Enforcement OS is to become
a required consumer of two new CSP-lifecycle events: `CSP_REGISTERED` (initializes "Enforcement
tracking") and `CSP_ACTIVATED` (begins "Enforcement posture monitoring"). Purely additive — no
logic change to Enforcement OS's own state machine, just two new upstream signals marking that
a CSP now exists / is now routable. `CSP_Lifecycle_1_ONB_Amendment.md` §INV-ONB-10 also
explicitly cites `ENFORCEMENT_POSTURE_UPDATED` as one of the existing mechanisms governing
reversible CSP pause — consistent with, not contradicting, this document. Not yet reflected in
the table above. **[FOR HUMAN REVIEW — see #9]**

D&A OS's own amendment (`DASAMENDMENT_0805/Amendment_DA_OS_v1_9_1_to_v1_10_0_Install_Failure_
Cooloff.md`) explicitly states "No Enforcement OS change — LOW_CONVERSION_PATTERN_DETECTED
consumption unchanged" — confirmed no-op, nothing to merge here.

### 8.2 Writes-To (Outputs) — locked, current

| Target OS | ESR Event | Delay |
|---|---|---|
| Compensation OS | ENFORCEMENT_POSTURE_UPDATED | Performance: per P15. Integrity: immediate. Downstream derives trigger semantics from `posture_state`, `dominant_track`, `prior_posture_state`, `reason_code`. |
| Allocation OS | ENFORCEMENT_POSTURE_UPDATED | Same as above. Downstream derives the routing action from `posture_state` + `dominant_track`. |
| Exit OS | ENFORCEMENT_POSTURE_UPDATED | Performance: delayed. Integrity: immediate. Downstream derives B1/B2 from `posture_state` (PRE_EXIT -> B1; TERMINATED -> B2) + `reason_code`. |
| Asset Recovery OS | ENFORCEMENT_POSTURE_UPDATED | Immediate. Downstream derives the recovery trigger from `posture_state = TERMINATED` + `reason_code`. |
| Data Access OS | ENFORCEMENT_POSTURE_UPDATED | On state change. |
| CI OS | CAPABILITY_RESET_TRIGGERED | On trigger rule met |
| CI OS | RESET_CLEARED | On CI recovery confirmed |
| RMS | ENFORCEMENT_POSTURE_UPDATED | On posture change |
| CS (Compensation Service) | ENFORCEMENT_POSTURE_UPDATED | On posture change |
| DAS (Demand & Allocation Service) | ENFORCEMENT_POSTURE_UPDATED | On posture change |
| CS (Compensation Service) | ES_HEALTHY_CYCLE_CONFIRMED | Per evaluation cycle — CS's health gate on posture-dependent economics. |

That is seven distinct target OSes/services for ENFORCEMENT_POSTURE_UPDATED alone, which the
Document Certification table (below) notes required a "founder exception approved" for the
cross-OS write-fan-out.

**`ENFORCEMENT_POSTURE_UPDATED` event detail:**
- Class: FACT. Emitter: ES (Enforcement Service). Entity scope: csp. Partition key: csp_id.
- Payload: `csp_id`, `posture_state` (ACTIVE/RESTRICTED/SUSPENDED/TERMINATED), `dominant_track`
  (PERFORMANCE/INTEGRITY), `reason_code`, `posture_changed_at`, `prior_posture_state`.
- **`[REQUIRES HUMAN DECISION]` (verbatim):** "NOTE: reason_code values should be enumerated.
  Known values from cross-OS analysis: QUALITY_VIOLATION, CI_INTERVENTION_ACTIVE,
  CI_INTERVENTION_CLOSED, FPV_FLAGGED, FPV_CLEARED, FPV_SUBJECT_REPLACED, MANUAL_OVERRIDE,
  RECOVERY_CONFIRMED, CI_TERMINATED_BY_EXIT. Confirm complete enum list from the 10
  ENFORCE_TRIGGER_* mappings." This is the second pre-existing `[REQUIRES HUMAN DECISION]` in
  the source (the first is the §6.2 FPV_FLAGGED self-transition item above). **[FOR HUMAN
  REVIEW — see #5]**
- ES resolves precedence internally (per §7.1) before emission — RMS never sees competing
  signals; only the single resolved posture is exported.
- **R1 suppression:** threshold values (E02, E03, etc.) are suppressed from external visibility.
  R1 (a downstream visibility role) sees only `posture_state`, `reason_code`, `timestamp`.

**Internal -> External Posture Mapping (B-EN-3):** the 4 performance states x 4 integrity
states collapse down to just 4 external `posture_state` values — this is how the two internal
tracks get flattened into the single value that ENFORCEMENT_POSTURE_UPDATED actually carries:

| Internal State (Performance Track) | Internal State (Integrity Track) | External posture_state |
|---|---|---|
| ENF_STATE_CLEAR | ENF_STATE_FPV_CLEAR | ACTIVE |
| ENF_STATE_PATTERN_WATCH | ENF_STATE_FPV_CLEAR | ACTIVE |
| ENF_STATE_RESTRICTED | ENF_STATE_FPV_CLEAR | RESTRICTED |
| ENF_STATE_PRE_EXIT | ENF_STATE_FPV_CLEAR | RESTRICTED |
| ENF_STATE_CLEAR | ENF_STATE_FPV_FLAGGED | RESTRICTED |
| ENF_STATE_PATTERN_WATCH | ENF_STATE_FPV_FLAGGED | RESTRICTED |
| ENF_STATE_RESTRICTED | ENF_STATE_FPV_FLAGGED | RESTRICTED |
| ENF_STATE_PRE_EXIT | ENF_STATE_FPV_FLAGGED | RESTRICTED |
| ENF_STATE_CLEAR | ENF_STATE_SUSPENDED | SUSPENDED |
| ANY | ENF_STATE_SUSPENDED | SUSPENDED |
| ANY | ENF_STATE_TERMINATED | TERMINATED |

PATTERN_WATCH never surfaces externally (stays internal per P8). PRE_EXIT maps to RESTRICTED
externally — Exit OS, not Enforcement, owns communicating the pre-exit fact itself. FPV_FLAGGED
maps to RESTRICTED (investigation active, consequences already applied). Integrity always wins
the mapping wherever both tracks are non-CLEAR, consistent with §7.1 precedence.

**CI_RECOVERY_CONFIRMED -> RESET_CLEARED translation:** when Enforcement OS receives
CI_RECOVERY_CONFIRMED from CIS (the CI Service), it emits RESET_CLEARED carrying `csp_id`,
`intervention_id`, `cleared_at`, `recovery_evidence_cycles`. RESET_CLEARED is Enforcement OS's
own domain event (a posture change) — CIS emits the underlying recovery fact, and Enforcement
is the one that translates it into a posture-relevant signal. Idempotency: a duplicate
CI_RECOVERY_CONFIRMED for the same `intervention_id` produces no duplicate RESET_CLEARED.

**`ES_HEALTHY_CYCLE_CONFIRMED` payload (inlined from ESR v2.27, authoritative):**

| Field | Type | Required | Description |
|---|---|---|---|
| `cycle_id` | UUID | Required | Unique identifier of the evaluation cycle |
| `evaluation_window_start` | ISO-8601 UTC | Required | Start of the evaluation window |
| `evaluation_window_end` | ISO-8601 UTC | Required | End of the evaluation window |
| `posture_computations_completed` | Integer | Required | Number of posture computations completed in this cycle |
| `confirmed_at` | ISO-8601 UTC | Required | Timestamp when the healthy cycle was confirmed |

ESR v2.27: entity scope = system, partition key = event_id. Consumer: CS (Compensation
Service), which uses it as a health gate on posture-dependent economics — CS checks for this
event every eval cycle; if it's missing, CS flags **POSTURE_UNVERIFIED** settlement. On ES
failure: a missing event causes Compensation OS to flag POSTURE_UNVERIFIED; on restore,
Enforcement recomputes posture, emits the current posture, and the resolution is
forward-effective only (no retroactive correction).

**`CAPABILITY_RESET_TRIGGERED` payload (inlined from ESR v2.26):**

| Field | Type | Required | Description |
|---|---|---|---|
| `csp_id` | UUID | Required | CSP for whom capability reset is triggered |
| `trigger_reason` | Enum: INSTALLATION_DEFECT_PATTERN / SERVICE_RESOLUTION_PATTERN / INFRASTRUCTURE_FAILURE_PATTERN / MULTIPLE_DOMAIN_FAILURE / AT_RISK_PERSISTENT | Required | Domain-specific reason for the trigger |
| `trigger_source_state` | Enum: AT_RISK_PERSISTENT / NON_COMPLIANT | Required | Quality OS state that caused the trigger |
| `is_relapse` | Boolean | Required | True if the trigger occurs within P108 cycles of a prior RECOVERY_CONFIRMED |
| `evaluation_window` | Integer | Required | Number of Quality OS cycles evaluated before the trigger |
| `effective_at` | ISO-8601 UTC | Required | Timestamp of trigger emission |

ESR alignment note: this schema is sourced from ESR v2.26 §3.8 and replaces a prior
prose-only description that used to live in §6.1. Confirmed against the pending ESR v2.28
amendment's own §3.8 "Enforcement OS (ES)" section — both `CAPABILITY_RESET_TRIGGERED` and
`ES_HEALTHY_CYCLE_CONFIRMED` payload schemas there match this document's inlined schemas
closely, no discrepancy.

**Schema-vs-doc discrepancies found against the pending ESR v2.28 amendment (§3.8 "Enforcement
OS (ES)", proposed supersede of the locked doc's cited-as-authoritative ESR v2.27) — not
resolvable from either document alone:**

- `RESET_CLEARED`: ESR v2.28 declares its only consumer as "projection layer (non-required)
  ONLY." This document's own table above lists **CI OS** as a target ("on CI recovery
  confirmed"). The two sources disagree on who actually consumes this event. **[FOR HUMAN
  REVIEW — see #6]**
- `ENFORCEMENT_POSTURE_UPDATED`: ESR v2.28 lists consumers as "CS (required), DAS (required),
  **XS** (required), **CCS** (required), projection layer (non-required)" — a service-level
  framing. This document's own table above lists OS-level targets. The two framings don't
  cleanly map onto each other, and the identities of "XS" and "CCS" as named in ESR v2.28 could
  not be resolved from the fetched excerpts (no glossary/abbreviation section was located in
  the portions read). **[FOR HUMAN REVIEW — see #7]**

**Version-reference drift, noted but not itself substantive:** the Compensation OS v2.6
amendment's own header cites "Enforcement OS v1.10" (not the current v1.10.1) as its parallel-
lock partner. **[FOR HUMAN REVIEW — see #8 note]** — see item #8 in the review list below,
which folds this drift note in alongside the §8.1 adoption-timing question since both trace to
the same amendment package.

## Section 9 — Invariants

Fourteen invariants total (matching the Document Certification's count):

| ID | Statement | Enforcement Mechanism |
|---|---|---|
| INV-ENF-01 | Enforcement never independently detects performance degradation — only reacts to Quality OS states. | No telemetry input exists for the performance track. |
| INV-ENF-02 | Performance consequences are delayed by Quality's P15; FPV bypasses P15. | Trigger scheduler distinguishes delayed vs. immediate emission. |
| INV-ENF-03 | Enforcement never executes routing, bonus, or exit actions — only emits triggers. | No write access to routing, compensation, or exit state. |
| INV-ENF-04 | Performance and integrity tracks never merge — independent state machines. | Separate state stores per track. |
| INV-ENF-05 | On RECOVERY: posture freezes; no escalation; existing consequences remain in force. | Recovery-hold logic blocks all escalation transitions. |
| INV-ENF-06 | On COMPLIANT: auto-clears to CLEAR; no probation period. | Auto-clear lever fires unconditionally on COMPLIANT. |
| INV-ENF-07 | Counts Quality evaluation windows, never independent wall-clock time. | Window counter only increments on Quality state publication. |
| INV-ENF-08 | FPV TERMINATED is irreversible. | State machine rejects every transition out of TERMINATED. |
| INV-ENF-09 | Integrity consequences supersede performance consequences — no redundant stacking. | Precedence rule enforced per §7.1. |
| INV-ENF-10 | ENFORCEMENT_POSTURE_UPDATED carries a single posture_state after precedence resolution — ES never emits competing states. | Dual-track internal structure is not exported; `dominant_track` provides traceability only, not a second state. |
| INV-ENF-15 | CI exhaustion is required before exit. PRE_EXIT requires CI_EXIT_RECOMMENDED — no CSP enters the exit path without CI having attempted rehabilitation first. P101 <= E02 is itself an architectural (constitutional) invariant, not a tunable calibration parameter. | Constitutional — not a calibration parameter. |
| INV-ENF-16 | Health self-proof: ES must emit ES_HEALTHY_CYCLE_CONFIRMED every cycle; absence signals stale posture to downstream consumers. | Downstream must refuse to apply posture-dependent logic against stale data. |
| INV-ENF-17 | FPV is classification-rule-governed: no FPV determination may occur outside the FPV Classification Rules in §3.2 — no discretionary FPV. If the rules don't cover a case, FPV cannot be issued; the rules themselves must be amended via an OS version bump first. (Formerly "EVS v1.0," inlined per B-EN-1.) | The Classification Rules table in §3.2 is the sole standard — no side-channel judgment calls. |
| INV-ENF-19 | Single FPV investigation: at most one active FPV investigation per CSP at any time; higher severity wins; lower-severity events are queued until the active investigation resolves. (Decision B-EN-2.) | Single-track enforcement keyed per csp_id. |
| INV-ENF-18 | No enforcement from visibility-only signals: Enforcement must not consume signals marked visibility-only. COMPLAINT_VOLUME_ANOMALY_FLAG is the first such signal. | Acts as a firewall against enforcement consuming visibility-only events. |

(Note: the source table lists INV-ENF-19 before INV-ENF-18 in its row order — preserved above
as in the original; this is a cosmetic ordering quirk, not a numbering gap.)

**Confirmed unchanged by the current amendment round:** INV-ENF-18 is corroborated, not
contradicted, by the pending Quality OS v1.16.3 amendment's own restatement that
`COMPLAINT_VOLUME_ANOMALY_FLAG` "must NOT influence Enforcement."

## Section 10 — Message Block Hooks

Governs what a CSP is told (and how) at each posture-changing event — all copy is required to
be factual, non-threatening, and non-accusatory before a violation is confirmed:

| State Change | Block ID | Channel | Content Principle |
|---|---|---|---|
| RESTRICTED entry | MB-ENF-001 | Dashboard banner + 1 push | Factual: what changed, what the CSP can do, an enablement link. No threat language. |
| PRE_EXIT entry | — | — | Internal to Enforcement only — Exit OS owns the communication for this state. |
| RESTRICTED lifted | MB-ENF-003 | Dashboard banner | Factual: restriction removed. |
| FPV_FLAGGED entry | MB-ENF-004 | Dashboard + direct contact | Factual: investigation initiated, CSP's rights stated, no accusation before confirmation. |
| SUSPENDED entry | MB-ENF-005 | Dashboard + direct contact | Factual: operations suspended, reason given, appeal process explained. |
| TERMINATED | MB-ENF-006 | Direct contact only (not dashboard) | Factual: participation ended, settlement terms stated. |
| FPV_CLEARED | MB-ENF-007 | Dashboard + direct contact | Factual: investigation resolved, holds released. |
| REINSTATED | MB-ENF-008 | Dashboard + direct contact | Factual: suspension lifted, operations resumed. |

Seven active message blocks (matches Document Certification's "7 active blocks" count; PRE_EXIT
has no block ID of its own since Exit OS owns that communication).

## Section 11 — Partner-Facing Policy Surface

### 11.1 What the CSP Sees
Current enforcement posture, current integrity status, restriction details, enablement
resources, investigation status.

### 11.2 What the CSP Does NOT See
PATTERN_WATCH state, E02/E03 window counts, PRE_EXIT status, other CSPs' states, FPV trigger
payload details, FPV Classification Rules threshold values.

## Section 12 — Non-Goals

Enforcement OS explicitly does NOT: compute SLA, determine routing math, calculate bonuses,
execute exit, recover assets, produce training content, detect performance independently,
provide warning stages, implement probation, negotiate enforcement outcomes, compare CSPs
against each other, or calculate financial recovery amounts.

## Section 13 — Trade-offs Accepted

Six trade-offs, each with a numeric guardrail metric and an explicit flip trigger:

| ID | We Choose | We Give Up | Guardrail | Flip Trigger |
|---|---|---|---|---|
| T-ENF-1 | Reactive to Quality (performance track) | Can't detect what Quality itself misses | Detection gap metric | If gap > 5% for 3+ cycles, fix Quality thresholds |
| T-ENF-2 | No warning stage | No enforcement-layer preview before consequence | CSP surprise rate | If > 10%, fix Quality dashboard |
| T-ENF-3 | Auto-clear, no probation | Recidivists get a full reset | Recidivism rate | If > 15%, add Quality oscillation detection |
| T-ENF-4 | FPV binary (flag/investigate/resolve) | No second chance on integrity violations | FPV false-positive rate | If > 20%, review detection criteria |
| T-ENF-5 | Trigger emission, never execution | No guarantee downstream actually acts | Trigger-to-action latency | If > 1 window consistently, fix the interface |
| T-ENF-6 | Recovery freeze (hold posture) | Consequences persist during recovery | Recovery completion rate | If < 50%, review the Allocation routing mechanism |

---

## Version History (full table)

| Version | Date | Status | Changes |
|---|---|---|---|
| v1.0-v1.3 | Feb 2026 | SUPERSEDED | Initial drafts through calibration. |
| v1.4 | Feb 2026 | LOCKED | P3 VBC corrected. Counter Reset Rule added. B1 assessment continues during RECOVERY. PRE_EXIT persists through RECOVERY. |
| v1.5 | March 7, 2026 | LOCKED | ENFORCEMENT_POSTURE_UPDATED canonical event added. INV-ENF-10 (single posture after precedence) added. Resolves OI-RMS-02. |
| v1.6 | March 15, 2026 | LOCKED | CAPABILITY_RESET_TRIGGERED added as an outbound event (CI OS trigger). CI_RECOVERY_CONFIRMED consumption rule added -> RESET_CLEARED gains a new trigger path. |
| v1.6 (BDN pass) | March 19, 2026 | LOCKED | BDN amendments: (1) PRE_EXIT gate strengthened per BDN-ENF-01 — CI_EXIT_RECOMMENDED required, CI_NOT_APPLICABLE removed, P101<=E02 bilateral invariant, INV-ENF-15 added. (2) ES health proof per BDN-ENF-02 — ES_HEALTHY_CYCLE_CONFIRMED, INV-ENF-16 added. (3) FPV via EVS per BDN-ENF-03 — deterministic, P_FPV_EVIDENCE_WINDOW, P_FPV_APPEAL_WINDOW, INV-ENF-17 added. (4) LOW_CONVERSION_PATTERN_DETECTED consumption added per BDN-DA-01. (5) COMPLAINT_VOLUME_ANOMALY_FLAG explicitly excluded per BDN-QU-03, INV-ENF-18 added. **This is the lock recorded in the document header's "Effective: March 19, 2026" line.** |
| v1.7 | April 6, 2026 | LOCKED | Amendment pass (Round 2 reconciliation). (B-EN-1) FPV Classification Rules inlined into §3.2 — EVS v1.0 never existed as a separate doc; classification table + criteria defined canonically. (B-EN-2) Concurrent FPV rule added: one investigation per CSP, higher severity wins, single-track; INV-ENF-19 added. (B-EN-3) Internal->External posture mapping table added to §8.2 (8 internal states -> 4 external). (B-SR-6) "Support OS" removed from reads-from — Quality OS now mediates per INV-SR-18. |
| v1.8 | April 6, 2026 | LOCKED | Amendment pass (judgment + finding resolution). (EN-J1) Investigation replacement rule added. (EN-J2) FPV-during-SUSPENDED rule added. (EN-F1) FPV_FLAGGED entry condition wording fixed: "meets EVS criteria" -> "meets FPV Classification Rules (§3.2)." (EN-F2) §11.2 wording fixed similarly. (EN-F3) Document Certification wording fixed similarly. (EN-F6) §8.2 posture mapping table completed with the PATTERN_WATCH/RESTRICTED/PRE_EXIT + FPV_FLAGGED rows (all -> RESTRICTED). (EN-F7) RESET_CLEARED added to §8.2 writes-to table. |
| v1.9 | April 6, 2026 | LOCKED | Cross-OS audit fixes (LOCKED decisions). (S1-A) QUAL_STATE_INSUFFICIENT_DATA added to §8.1 — excluded from E02/E03 counters, window skipped. (S2-1) EVALUATION_CYCLE_CLOSED added to §8.1 from Quality OS v1.12. (S2-3) CS and DAS added as consumers of ENFORCEMENT_POSTURE_UPDATED in §8.2. (S2-4) E05 changed from a configurable boolean to mandatory true — auto-escalation to SUSPENDED on E04 expiry is now unconditional. |
| v1.10 | April 8, 2026 | LOCKED | §8.2 canonicalized: ENFORCE_TRIGGER_* signal names replaced by ENFORCEMENT_POSTURE_UPDATED per RC-08; Signal-to-Event Mapping note retained in §7. RC-08/RC-09 pass. |
| v1.10.1 | 2026-04-14 | LOCKED | OS Reconciliation fix phase: event payload schemas added/corrected (ESR v2.27 made authoritative), cross-OS event registrations fixed, parameter fixes, version-reference sweep, type standardizations. See SESSION_SUMMARY.md. **This is the lock date the Version History's own last row records — distinct from the header's stale "Effective: March 19, 2026" line.** |

**[FOR HUMAN REVIEW — see #1]** — the header's "Effective" date does not match this table's own
last-row lock date; see the header note below.

## Document Certification (as found in source)

| Check | Status |
|---|---|
| OSTF §1-13 complete | Yes |
| <=7 states per track | Yes (4 performance + 4 integrity) |
| <=10 levers | Yes (10) |
| Cross-OS writes declared | Yes (7 target OSes, founder exception approved) |
| Invariants defined and testable | Yes (14 invariants) |
| Message Blocks assigned | Yes (7 active blocks) |
| Trade-offs with flip triggers | Yes (6 trade-offs) |
| Parameters symbolic | Yes |
| VBC enforced | Yes |
| Separation of concerns | Yes |
| FPV via Classification Rules (§3.2) | Yes |
| CI gate on PRE_EXIT | Yes |
| Health self-proof | Yes |

No separately labeled, signed OSTF §11.1 "Determinism Certification" block follows this table —
the document ends immediately after it with "*End of Enforcement & FPV OS v1.10.1 — LOCKED*."
OSTF v1.0 §11.1 requires every OS document to end with a signed Determinism Certification
(Signed / Date / Mode). **[FOR HUMAN REVIEW — see #3]**

---

## Header / metadata notes carried into this draft

- **Document title / self-naming:** the source document's own title and running prose (title,
  Version History, Document Certification) call it **"Enforcement & FPV Operating System" /
  "Enforcement & FPV OS"** throughout. The canonical company-wide name for this OS (per the
  shared glossary) is **"Enforcement OS"** — no ampersand, no "FPV" suffix. **[FOR HUMAN REVIEW
  — see #2]**
- **Header "Effective" date:** the header states `Effective: March 19, 2026`, which is the lock
  date of an earlier version (v1.6, the BDN-amendment pass), not of the current v1.10.1. The
  "Effective" line appears to have been carried forward without being updated across the
  v1.7–v1.10.1 point releases. The Version History table's own last row gives the actual
  v1.10.1 lock date as 2026-04-14 (see Version History, above). **[FOR HUMAN REVIEW — see #1]**
- **Parallel lock declaration:** header states `Parallel lock with: Quality OS v1.15`. OSTF
  v1.0 §6.2 (Parallel Drafting Rule) requires Quality OS and Enforcement OS to "share a single
  lock date. Neither is authoritative until both are locked." Quality OS's own pending amendment
  package is now at v1.16.3, i.e. Quality OS has moved on since this parallel-lock declaration
  was written. This is consistent with normal point-release drift and is not itself flagged as a
  conflict, but is noted here since it's the backdrop for the pending §8.1 additions above.

---

## For human review (every item this agent could not resolve from source content alone)

1. Header `Effective: March 19, 2026` is stale — it appears carried forward from the v1.6 lock
   rather than updated through v1.7–v1.10.1. The Version History table's own last row gives the
   actual v1.10.1 lock date as 2026-04-14. Confirm which date should stand as "Effective" going
   forward, and correct the header. — Header / Version History
2. The document's own title and running prose call it "Enforcement & FPV Operating System" /
   "Enforcement & FPV OS," but the canonical company-wide glossary name is "Enforcement OS."
   Confirm whether to rename the document at this lock, or whether "& FPV" is intentional,
   distinct branding to retain. — Header
3. No signed OSTF §11.1 "Determinism Certification" block appears after the Document
   Certification table, as OSTF v1.0 requires. Confirm whether this was an omission at the last
   lock, or was certified elsewhere and not carried into this file, and add the missing block
   before re-locking. — Document Certification
4. §6.2 `FPV_FLAGGED` self-transition event-naming carries a pre-existing
   `[REQUIRES HUMAN DECISION]` tag in the locked source itself (RECON FIX-CRIT-013) — needs a
   human decision on the event name (`FPV_REPLACEMENT_TRIGGERED` vs. an alternative) and on
   whether the evidence-collection window resets on subject replacement, before it can be
   resolved. — Section 6.2
5. §8.2 `reason_code` enum completeness carries a pre-existing `[REQUIRES HUMAN DECISION]` tag
   in the locked source itself — needs a human decision on whether the nine known values
   (QUALITY_VIOLATION, CI_INTERVENTION_ACTIVE, CI_INTERVENTION_CLOSED, FPV_FLAGGED, FPV_CLEARED,
   FPV_SUBJECT_REPLACED, MANUAL_OVERRIDE, RECOVERY_CONFIRMED, CI_TERMINATED_BY_EXIT) form a
   complete enum against the 10 ENFORCE_TRIGGER_* mappings. — Section 8.2
6. `RESET_CLEARED` consumer discrepancy: this document's own §8.2 lists CI OS as a target ("on
   CI recovery confirmed"); the pending ESR v2.28 §3.8 amendment declares the only consumer as
   "projection layer (non-required) ONLY." These two sources disagree on who actually consumes
   this event — resolve which is correct before either document locks further. — Section 8.2
7. `ENFORCEMENT_POSTURE_UPDATED` downstream framing mismatch: this document's own §8.2 lists
   OS-level targets (Compensation, Allocation, Exit, Asset Recovery, Data Access, CI, RMS, CS,
   DAS); the pending ESR v2.28 §3.8 amendment lists service-level consumers including "XS" and
   "CCS," whose identities could not be resolved from the fetched ESR material (no glossary
   section located). Confirm what XS and CCS refer to and whether the two framings describe the
   same consumer set. — Section 8.2
8. The Quality OS v1.16.3 amendment's obligations on Enforcement's §8.1 (two new excluded-event
   types — `TELEMETRY_RELIABILITY_BREACH`, `NOT_EVALUABLE_ZERO_BASE` — plus the domain-signal
   collapse/severity-ordering rule) are resolvable in content, but this agent cannot determine
   from source alone whether they should be written into Enforcement's own §8.1 now (as
   forward-declared pending text) or only once Quality OS v1.16.3 itself locks, consistent with
   this OS pair's parallel-lock convention. Note in passing: the Compensation OS v2.6 amendment
   in the same package cites "Enforcement OS v1.10" (not v1.10.1) as its parallel-lock partner —
   confirm this is simple version-reference drift and not a sign the amendment was drafted
   against stale content. — Section 8.1
9. The CSP-lifecycle bundle's addition of Enforcement OS as a required consumer of
   `CSP_REGISTERED` and `CSP_ACTIVATED` is purely additive and low-risk, but is not yet
   reflected in this document's own §8.1 Reads-From table. Confirm timing/ownership for
   formally adding these two rows. — Section 8.1
10. Asset Custody OS's own pending CRS amendment proposes 4 new Enforcement-OS pattern triggers,
    2 new Enforcement-OS-emitted events (`ENFORCEMENT_BEHAVIOURAL_REVIEW_FLAG`,
    `ENFORCEMENT_INTEGRITY_FLAG`), and 7 new Tier-3 SPR parameters for Enforcement OS — all
    thresholds/defaults TBD, and contingent on Asset Custody OS's own amendment being adopted
    first. Confirm whether Enforcement OS should carry this as a forward-looking placeholder in
    its own document now, or wait until ACS's amendment is itself further along. — Section 5
