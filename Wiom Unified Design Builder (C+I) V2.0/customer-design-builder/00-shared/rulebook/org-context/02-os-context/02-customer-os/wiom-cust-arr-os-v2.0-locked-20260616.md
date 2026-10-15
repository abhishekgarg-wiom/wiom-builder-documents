# WIOM CUSTOMER SYSTEM
# AT-RISK RESOLUTION OS
## Version 2.0 — LOCKED

**Date:** June 16, 2026
**Locked by:** Satyam (architecture authority)
**Category:** Stock-Flow OS — governs evidence-backed deterioration resolution between Medium+ AT_RISK classification and either restored ACTIVE_ENTITLED or Closure OS handoff.
**Identity:** Act on the problem, never on the decision.
**Tagline:** At-Risk Resolution, not churn prevention.

**Formerly:** Retention OS (renamed May 27, 2026). See §18 Rename Notice.

**v1.0 (May 28, 2026):** Initial §1–§19 spec. 29 doctrines, 34 sub-clauses. 27 invariants. 7 semantic event contracts. 8-tool enumerated toolkit (T1–T8). 4-code failure taxonomy (F1–F4). 11 operating parameters (CP-ARR-01 to CP-ARR-11). 3 Constitution-level items.

**v1.1 amendments (June 8, 2026 — Roll-in, Gate A GO):**
1. §4.1 — Four-tier entity context added (AMD-EH).
2. §2.2 — "Trigger on AT_WATCH observation signal alone" added to prohibited list (AMD-RS-09).
3. §6.1 — P1 RELATIONSHIP_STATE_WATCH_SIGNAL added as consumed event — PASSIVE MONITORING ONLY (AMD-RS-09).
4. §8.1 — P1 read contract formalized.
5. §12 — INV-ARR-28, INV-ARR-29 added.
6. §18 — Version history and cross-OS dependencies updated.

**v1.2 amendments (June 8, 2026 — Phase 1D gap close):**
1. §4.1 — CASE_VACATED_BY_SERVICE_TRANSFER added as formal 4th terminal state (AMD-ARR-01).
2. §4.3 — Contradiction trigger state machine transition added: RESOLVING_ACTIVE → CROSS_OS_FLAG_EMITTED → (RS corrects) CASE_VACATED (AMD-ARR-10).
3. §5.2.1 NEW — Internal Validation Gate before T1 and T5 customer-facing actions (AMD-ARR-02).
4. §5.3 — Contradiction trigger rule: sustained healthy signals → CROSS_OS_FLAG_EMITTED to RS OS (AMD-ARR-10).
5. §12 — INV-ARR-30 added.
6. §18 — Version history updated.
7. §19 — CP-ARR-CONTRADICTION-WINDOW added.

**v1.3 amendments (June 11, 2026 — Phase 2 roll-in):**
1. §2.1 — Item 11 added: AT_WATCH passive monitoring mode (AMD-ARR-11).
2. §3.2 — D26 Payload Schema formally enumerated (AMD-ARR-12): f_code, obligations, evidence_summary, tool_log, communication_reference_id, recovery_reference_id, case_duration_days, case_id, emitted_at. D26 Minimality Principle and Immutability rule added.
3. §4.5 NEW — AT_WATCH Passive Monitoring Mode: documentation, pre-staging, readiness, fast-intake on AT_RISK escalation, watch expiry handling (AMD-ARR-11).
4. §5.2 T5 — T5 Rate Card computation rule added per D-P05: binary unusability test, daily_rate × harm_days formula, authorization tiers, non-contingency invariant (AMD-ARR-15). Launch blocker removed from §17.2.
5. §8.2 — RESOLVING_STATE_CHANGED updated: f_code changed from single-value to object (primary_cause + supporting_causes array) with routing rules per primary_cause (AMD-ARR-14). ESR sync: single resolving_state field (A3), CROSS_OS_FLAG_SLA_BREACH explicit contract with merged payload (A4), RESTORATIVE_COMPENSATION_DETERMINED rate_card_version field (A5).
6. §12 — INV-ARR-14 updated (F1 now requires Path A or Path B evidence per D-P04). INV-ARR-31/32 added.
7. §15.1 — F1 row replaced with probabilistic evidence standard (D-P04 Path A + Path B). Header updated to reflect f_code object structure. (AMD-ARR-13 + AMD-ARR-14).
8. §17.2 — D8 rate-card launch blocker removed (resolved by AMD-ARR-15).
9. §18 — Version history and cross-OS dependencies updated.
10. §19 — 7 new parameters: CP-ARR-WATCH-FAST-INTAKE, CP-ARR-F1-RECURRENCE-COUNT, CP-ARR-F1-RECURRENCE-WINDOW, CP-ARR-T5-UNUSABLE-THRESHOLD, CP-ARR-T5-UNUSABLE-DURATION, CP-ARR-T5-OPERATOR-TIER, CP-ARR-T5-SUPERVISOR-TIER.

**v1.4 amendments (June 12, 2026 — Exit→Closure rename cascade):**
Exit→Closure rename cascade applied throughout. All "Exit OS" references replaced with "Closure OS." `exit_initiation_reason` → `closure_initiation_reason`. `exit_attribution` → `closure_attribution`. F4 code renamed `EXPLICIT_CLOSURE_DETERIORATION_LINKED`. Footer version label corrected (was erroneously left as v1.3 — authoring gap). **LOCKED.**

**v2.0 (June 16, 2026 — Consolidation):**
Full consolidation of v1.0–v1.4 into single authoritative document. v1.0 verbatim body with all v1.1–v1.4 additions inserted in place. All "*(Unchanged from v1.0)*" shorthands expanded to full text. 32 invariants (INV-ARR-01–32). Step 4A registry cross-check: 2 §8.2 contracts added (CASE_VACATED_BY_SERVICE_TRANSFER A5 + ARR_D26_CORRECTION_EMITTED Event 40 — in ESR v2.3 + RR v2.3 but absent from §8.2). Step 4B registry cross-check: §6.1 reads-from updated — A4 SERVICE_TRANSFER_REQUESTED, CLOSURE_INITIATED (Closure OS row), P6 RECOVERY_CASE_HOLD_FLAG (Recovery OS row), A10 IDENTITY_RESOLUTION_COMPLETED (CM OS row EXPECTED), A1 CONNECTION_CHANGED (MANDATORY), A2 COMMUNICATION_DELIVERY_STATUS_UPDATED (MANDATORY), A15 NPS_SCORE_RECEIVED (MANDATORY CANCELLATION_INTENT only + §6.2 clarification), W1 WORK_ORDER_CANCELLED (MANDATORY). All per ESR v2.3 explicit obligation levels. 8 total §8.2 formal event contracts. Step 4C param canonicalization: §19 local IDs cross-referenced to SPR canonical IDs; CP-ARR-27–36 registered in SPR v2.10 for 10 OS-spec local concepts without SPR equivalents. Step 4D inline body corrections: local IDs replaced with SPR canonical IDs throughout. Version history complete: v1.0–v2.0. **LOCKED.**

---

## §1 — OBJECTIVE

At-Risk Resolution OS owns the space between AT_RISK and EXITED — resolving evidence-backed relationship deterioration so the customer's next decision is a free one.

It is a resolution system — not an intervention system, not a facilitation system, not a save desk. It resolves the deterioration; it never persuades continuation. A customer who exits with their deterioration fully resolved is a success.

**One-line lock:** Act on the problem, never on the decision.

**OS type:** Stock-Flow. Open resolution cases flow in (from RS OS AT_RISK), resolved or failed cases flow out (to ACTIVE_ENTITLED or Closure OS).

**Unique authority:** The ONLY OS that may author the `RESOLVING` state on a service_instance. RS OS reflects it. The ONLY OS with a bounded toolkit (T1–T8) for direct customer-facing deterioration resolution. Recovery OS fixes service incidents; this OS addresses the accumulated relationship damage that persists after individual incidents close.

**Architectural identity:** The highest corruption-risk OS in the customer system. Every anti-coercion firewall built by CM OS, RS OS, and Closure OS gets tested here in production. The 29 doctrines, 8 tools, and 4 failure codes are the architecture's commitment that this OS will not become a save desk.

**Business outcome metric:** None. The OS carries no outcome-keyed KRA — it does not optimize retention, save rate, recharge rate, NPS, LTV, or any downstream result. (D2, D18)

**Governing OS integrity metric:** Resolution-completeness rate (primary) — % of AT_RISK cases that received governed intervention through T1–T8 with substantive application per D18. Paired with: doctrine-violation rate, time-to-first-meaningful-action, cross-OS flag-response compliance. (D18)

**Kill test (D20):** Architectural review triggered by either (a) multiple independent signals in steady state after one operating cycle, or (b) one catastrophic doctrine breach. Seven signals defined. Response is architectural review, not parameter tuning.

---

## §2 — SCOPE & BOUNDARY

### 2.1 What This OS Does

1. Consumes Medium+ AT_RISK from RS OS as sole automatic trigger (D11)
2. Authors `RESOLVING` state with semantic disclaimer — governed work active, not success assertion (D10)
3. Applies bounded toolkit (T1–T8) to resolve evidence-backed deterioration (D16)
4. Pays non-contingent restorative compensation for accumulated damage Recovery couldn't see (D8, T5)
5. Flags upstream OSes (SQ, Recovery) for priority investigation — flag, not command (D17)
6. Manages communication that resolves, clarifies, or discharges obligations — never persuades (D28)
7. Authors success outcome: deterioration resolved → ACTIVE_ENTITLED (D1)
8. Authors failure outcome: deterioration unresolved → Closure OS handoff with structured payload (D19, D26)
9. Handles non-Wiom AT_RISK cases: verify → discharge → clean handoff (D7, T7)
10. Closes vacated cases when upstream RS correction invalidates the trigger (D29)
11. *(v1.3 — AMD-ARR-11)* Enters AT_WATCH passive observation mode on RELATIONSHIP_STATE_WATCH_SIGNAL — pre-stages intake prerequisites without opening RESOLVING case (D11 preserved)

### 2.2 What This OS Does NOT Do

- Classify relationship-state (→ RS OS)
- Fix service quality issues (→ SQ Driver)
- Fix individual service incidents (→ Recovery OS)
- Manage recharge lifecycle or posture (→ Continuity OS)
- Finalize custody or process refunds (→ Closure OS)
- Store person-level identity or memory (→ CM OS)
- Score, segment, or rank customers by value (D5)
- Optimize any outcome — retention, save rate, recharge, NPS, LTV (D2, D18)
- Trigger on Fragile alone (D12), non-recharge alone (D11), low usage, app inactivity, "likely churn," or growth team request
- Contact CUSTOMER_PAUSED customers except necessary obligation discharge (D4, RS #24)
- Run campaigns, loyalty programmes, win-back messaging, or save offers (D16 prohibited list)
- Extend its own duration caps (D27 — founder ruling)
- Command another OS to act (D17 — flag only)
- Produce customer-value metrics or feed growth/marketing targeting (D22)
- ***(v1.1 — AMD-RS-09)* Trigger on AT_WATCH observation signal alone. AT_WATCH (RELATIONSHIP_STATE_WATCH_SIGNAL P1) is an RS OS observation signal, not an AT_RISK classification. It does NOT reach Medium+ AT_RISK threshold (D11, D12). No case file, no watchlist entry, no action queue, no "AT_WATCH candidate" surface. P1 is passive observation context only (§4.5).**

### 2.3 Boundary Model

**Entry boundary:** Medium+ AT_RISK classification from RS OS (D11). Manual intake permitted as bounded V1 bridge per D15.

**Success boundary:** Three conditions met → ACTIVE_ENTITLED:
1. Evidence that created AT_RISK is resolved or invalidated
2. Obligations Wiom owed are discharged
3. 30-day sustained positive trajectory (RS OS clears AT_RISK per B5a Path 2, or OS closes with documented evidence)

Two equally valid success forms: customer continues OR customer exits with deterioration fully resolved. Both are success. (D1)

**Failure boundary:** `at-risk-resolution-failed` → Closure OS with structured payload (D26). Four failure codes (D19): F1 ROOT_CAUSE_UNFIXABLE, F2 CUSTOMER_UNREACHABLE, F3 DURATION_CAP_EXCEEDED, F4 EXPLICIT_CLOSURE_DETERIORATION_LINKED, plus UNKNOWN.

**Vacancy boundary:** Upstream RS correction invalidates trigger → case vacated, no failure attribution (D29).

---

## §3 — CONSTITUTION / DOCTRINE

### 3.1 The 29 Constitutional Doctrines

Full text locked in At-Risk Resolution OS Scoping Questionnaire Answers v1.0 (LOCKED, May 27, 2026). Constitution Steward enforces.

**Three load-bearing doctrines:**

| # | Doctrine | Protects |
|---|---|---|
| **D1** | Resolution-Not-Saving | The anti-corruption center — every action's object is a problem, never a decision |
| **D3** | Three Prohibition Principles with operational tests | The auditable firewall — P1 outcome-contingent, P2 information-asymmetry, P3 evidence-scope |
| **D16** | Bounded-Enumerated-Toolkit / No-Improvisation | The operational constraint — 8 tools and nothing else |

### 3.2 Doctrine Reference Table

| Doctrine | Name | One-line |
|---|---|---|
| D1 | Resolution-Not-Saving | Resolve deterioration; never persuade continuation. Exit-with-resolution-complete is success. |
| D2 | Outcome-Stake-Is-Resolution-Not-Retention | No outcome-keyed KRA. Save rate observed, never optimized. |
| D3 | Three Prohibition Principles | P1 no outcome-contingent action; P2 no information-asymmetry exploitation; P3 no scope beyond evidence |
| D4 | Proactive-Outreach-Required | Governed proactive outreach is default. Cadence-bounded (CP-ARR-29/CP-ARR-30). CUSTOMER_PAUSED excluded. |
| D5 | Differentiate-By-Problem-And-Stakes-Never-By-Value | Differentiate by deterioration nature + customer circumstance. Never by revenue/ARPU/LTV. |
| D6 | Invisible-As-Category / Event-Referenced Communication | Customer never told they are AT_RISK. Event-referenced only. Language-complete prohibited list. |
| D7 | Fix-What-We-Broke-And-Discharge-What-We-Owe | Only legitimate ground: Wiom failed and hasn't made it right. Non-Wiom → verify + discharge + handoff. |
| D8 | Non-Contingent + Rate-Card-Bounded + Steward-Audited Compensation | Three locks: non-contingent on staying; rate-card-bounded; Steward-audited. Recovery-Truth-Sovereignty preserved. |
| D9 | At-Risk-Caseload-Is-A-Diagnostic | Growing caseload = upstream signal. Scale only with paired upstream corrective action. |
| D10 | RESOLVING-State-Semantics | Coordination signal: governed work active. Not success, not guarantee, not substitute for other OS discipline. |
| D11 | Medium+-AT_RISK-Is-The-Sole-Automatic-Trigger | Low-confidence = monitor-only. No action queue, no intake, no "intervention candidate" framing. |
| D12 | No-Fragile-Trigger | Fragile is damage-memory overlay, never trigger. No case files, watchlists, or "candidate" surfaces. |
| D13 | Watchful-Waiting-Is-Active-Governance | RESOLVING_MONITORING: documented, signed, 30-day capped, three mandatory outcomes, no fourth. |
| D14 | Recurrence-Is-A-Diagnostic-Not-A-Customer-Judgment | Re-entry permitted. Repeat vs same-unresolved distinction. Same-unresolved triggers Steward audit. |
| D15 | Interim-Manual-Intake-Is-A-Bounded-Dangerous-Mechanism | V1 bridge to RS maturity. Same evidence bar. Steward-authored. Active retirement required. |
| D16 | Bounded-Enumerated-Toolkit / No-Improvisation | T1–T8 and nothing else. Improvisation = doctrine violation regardless of intent. |
| D17 | Cross-OS Escalation Is Flag, Not Command | Flag priority; receiving OS owns response. Three-state required response. SLA breach emits audit event. |
| D18 | Integrity-Metric-Architecture | KRAs are integrity-keyed: process-completeness, doctrine-compliance. Outcome rates prohibited as KRAs. |
| D19 | Failure-Reason-Taxonomy-Is-Mandatory-And-Structural | F1–F4 + UNKNOWN. F1 Anti-ROI: never for commercial reasons. Sub-reason is learning substrate, never lever. |
| D20 | Kill-Test-V1-Falsification | Multiple signals or one catastrophic breach → architectural review. Seven defined signals. |
| D21 | Save-Rate-Observation-Engineering-Only | Save rate never in any leadership-visible surface. Not derivable from any leadership-accessible path. |
| D22 | Data-Use-Boundary-Is-Steward-Gated | Default deny. Aggregate analytics constrained by k-anonymity + operational-relevance cohorts only. |
| D23 | Audit-Structure-Three-Layer | Layer 1 Steward, Layer 2 Owner, Layer 3 Quarterly Forum. Replay-not-summary. Dynamic-escalation. |
| D24 | Execution-Model | System-orchestrated, human-applied bounded discretion. Automation assists, never authors judgment. |
| D25 | Cross-OS-Read-Contracts | Enumerated upstream emissions. Change control covers schema AND semantic layers. |
| D26 | At-Risk-Resolution-Failed Payload Schema | Structurally complete handoff to Closure OS. Immutable once emitted. Correction-event-ownership defined. |
| D27 | Timing-Discipline / No-Indefinite-Cases | Hard caps fire automatically. No self-extension. No emergency exception (founder ruling). |
| D28 | Resolution-vs-Persuasion Communication Line | May resolve, clarify, discharge. May not persuade. Structural test beyond word-level. Channel-specific risk profiles. |
| D29 | Upstream-Correction-Closes-Case-Does-Not-Unwind-History | RS correction → case vacated. Actions stand. Obligations still discharge. No failure attribution. |

### 3.2 D26 Payload Schema *(v1.3 — AMD-ARR-12)*

D26 is the at-risk-resolution-failed handoff payload from ARR OS to Closure OS. It is doctrinally established (§3 D26 doctrine — "At-Risk-Resolution-Failed Payload Schema: Structurally complete handoff to Closure OS. Immutable once emitted."). The formal field enumeration is below.

**D26 Payload Schema (AMD-ARR-12) — governed by D-P02 (minimum sufficient truth):**

| Field | Type | Required | Description |
|---|---|---|---|
| `f_code` | Object | REQUIRED | Per AMD-ARR-14: `primary_cause` (F1/F2/F3/F4/UNKNOWN — governs routing) + `supporting_causes` array (zero or more additional codes — truth preservation). |
| `obligations` | Array | REQUIRED | All obligations Wiom owes at case closure: type (FINANCIAL / VALUE_PRESERVATION / RESTORATIVE), amount, status (DISCHARGED / PENDING / CARRIED). Empty array if none. |
| `evidence_summary` | Object | REQUIRED | Structured evidence justifying AT_RISK trigger: deterioration_type, evidence_sources (array), duration_days, harm_classifications (array per D-018B). For composite-scoring cases: individual category scores and composite total per INV-RS-29. |
| `tool_log` | Array | REQUIRED | Chronological log of T1–T8 tools applied: tool_id, applied_at, outcome, operator_reference. Minimum 1 entry (T1 at intake). |
| `communication_reference_id` | String | REQUIRED | Reference ID to communication log in CM OS — NOT full content. Closure OS retrieves from CM OS if needed. D-P02 Minimality Principle: communication content travels as reference only. |
| `recovery_reference_id` | String | CONDITIONAL | Reference ID to Recovery OS case(s) — present if T4 flag was applied. NOT full recovery content. |
| `case_duration_days` | Integer | REQUIRED | Actual case duration in days. |
| `case_id` | String | REQUIRED | ARR case identifier for audit trail. |
| `emitted_at` | Timestamp | REQUIRED | Immutable once set. |

**D26 Minimality Principle (D-P02):** Communication and recovery content travel as reference IDs only — not as full content payloads. Closure OS reads D26 to compose closure_attribution, not to replay case history.

**D26 Immutability:** Once emitted on FAILED, D26 payload is immutable. If a field is found erroneous post-emission → OS Owner + Steward issue ARR_D26_CORRECTION_EMITTED event with diff and correction_reason. Original payload is never altered.

### 3.3 Constitution-Level Items (Steward/Founder layer)

Three items requiring Constitution-level ruling before V1 ship:

1. **No-Parallel-Save-Desks rule** — No team at Wiom may run customer-level save-offer campaigns targeted at individual customers based on continuity, engagement, or exit risk. Pricing decisions are universal, not segmented.
2. **Horizontal-Drivers-See-Never-Intervene** — Horizontal drivers (founder, Steward, cross-OS audit) see cross-cutting leaving trends. They generate universal responses (product, pricing, infrastructure). They never run targeted save campaigns.
3. **Doctrine-Dominance Principle** — When operational considerations collide with doctrine, doctrine wins by default. Operational reframing of a doctrine question is a recognized corruption pattern triggering Steward review.

---

## §4 — GOVERNED ENTITY

### 4.1 Primary Entity: At-Risk Resolution Case *(v1.1: four-tier entity context — AMD-EH; v1.2: terminal outcomes table — AMD-ARR-01)*

The governed entity is the **at-risk resolution case** — a bounded, time-limited engagement with one `service_instance_id` that entered Medium+ AT_RISK.

| Attribute | Value |
|---|---|
| Scope | One `service_instance_id` per case |
| Trigger | Medium+ AT_RISK from RS OS (D11) or manual intake per D15 |
| Duration | Hard-capped at 90 days (CP-ARR-10 — see SPR v2.5). No self-extension (D27). [Layer 1 correction Jun 11 2026: OS-spec local CP-ARR-02 = F3 duration cap 90 days superseded by SPR canonical CP-ARR-10; SPR v2.5 corrects value to 90 days; SPR wins.] |
| Authored state | `RESOLVING` (reflected by RS OS) |

**Terminal outcomes — 4 outcomes, all mutually exclusive (AMD-ARR-01):**

| Terminal outcome | Trigger | Failure attribution | Closure OS handoff |
|---|---|---|---|
| `ACTIVE_ENTITLED` | Deterioration resolved per D1 three-condition test | None (success) | No |
| `at-risk-resolution-failed` (F1/F2/F3/F4/UNKNOWN) | Failure taxonomy per D19 — unresolvable deterioration | f_code object per AMD-ARR-14 | Yes — full D26 payload per AMD-ARR-12 |
| `CASE_VACATED` | Upstream RS correction invalidates the trigger classification (D29) | None — RS corrected its own output | No |
| `CASE_VACATED_BY_SERVICE_TRANSFER` | SERVICE_TRANSFER_REQUESTED received for this `service_instance_id` | None — transfer closure, not resolution failure | No |

**CASE_VACATED semantics (D29 — upstream correction):**
- RS correction invalidates the AT_RISK trigger → case vacated. Actions already taken stand (T1–T8 interventions remain in effect). Obligations already discharged stand. No failure attribution. No Closure OS handoff. Emits RESOLVING_STATE_CHANGED with `resolving_state = VACATED` and `upstream_correction_reference`.

**CASE_VACATED_BY_SERVICE_TRANSFER semantics (new — AMD-ARR-01):**
- SERVICE_TRANSFER_REQUESTED received for this `service_instance_id` → case vacated immediately. No failure attribution. Obligations outstanding are carried to transfer context (not discharged, not forgiven). Emits CASE_VACATED_BY_SERVICE_TRANSFER event (ESR event A5 — new). RS OS updates classification on receipt of A5. CM OS records transfer-closure event.
- **Critical distinction from CASE_VACATED:** CASE_VACATED = RS classification was wrong. CASE_VACATED_BY_SERVICE_TRANSFER = classification may have been correct but the service_instance is transferring — the case closes because the customer relationship is moving, not because the risk was resolved.

**Four-tier entity hierarchy context (AMD-EH):**

```
customer_id (CM OS owns — person-level)
  └── service_instance_id ← ARR OS PRIMARY governed entity
        └── connection_id (SQ Driver monitors quality)
              └── netbox_id (Closure OS custody)
```

ARR OS operates at `service_instance_id` level. The at-risk resolution case is per service_instance. product_id = HOME_INTERNET (V1). No behavioral difference at V1 — doctrine applies uniformly to all product types.

**Person-level context (CM OS):** ARR OS reads person-level obligation history and prior intervention outcomes from CM OS (via explicit query per CM-7). This is read-only context — ARR OS does not write to CM OS.

### 4.2 Case Substates

| Substate | Meaning | Cap |
|---|---|---|
| `RESOLVING_ACTIVE` | Active intervention underway. T1–T8 being applied. | Within 90-day total cap |
| `RESOLVING_MONITORING` | Watchful-waiting per D13. Obligations discharged. Documented, signed. | 30-day cap (CP-ARR-27). Three mandatory outcomes, no fourth. |

### 4.3 State Machine *(v1.2: contradiction trigger transition added — AMD-ARR-10)*

```
ACTIVE_ENTITLED
    │
    ▼ (RS OS emits AT_RISK Medium+)
AT_RISK
    │
    ▼ (OS initiates per D27 — substantive T1/T2/T3/T4/T5/T7 or T8 with prereqs)
RESOLVING
    ├── RESOLVING_ACTIVE (intervention in progress)
    │     ├──▶ RESOLVING_MONITORING (obligations discharged, watching)
    │     ├──▶ ACTIVE_ENTITLED (success — deterioration resolved)
    │     └──▶ at-risk-resolution-failed (F1/F2/F3/F4/UNKNOWN → Closure OS)
    │
    └── RESOLVING_MONITORING (watchful-waiting)
          ├──▶ ACTIVE_ENTITLED (30-day positive trajectory)
          ├──▶ RESOLVING_ACTIVE (signal deterioration → escalate)
          └──▶ at-risk-resolution-failed (30-day cap hit without resolution)

Special terminal: CASE_VACATED_BY_UPSTREAM_CORRECTION (D29 — no failure attribution)
```

**Contradiction trigger transition (AMD-ARR-10):**

```
RESOLVING_ACTIVE → [Emit CROSS_OS_FLAG_EMITTED] → (If RS corrects) CASE_VACATED

Trigger:   No new adverse SQ / Recovery / Continuity signal for CP-ARR-CONTRADICTION-WINDOW days
           while RESOLVING_ACTIVE is the current substate.
Action:    Emit CROSS_OS_FLAG_EMITTED(
             recipient = RS_OS,
             flag_type = CONTRADICTION_CHECK_REQUESTED,
             basis = sustained_healthy_signals,
             window_days = CP-ARR-CONTRADICTION-WINDOW
           )
RS response: RS OS evaluates per D17 three-state contract within standard SLA.
  → If RS issues RELATIONSHIP_STATE_CORRECTED → case VACATED per D29 (CASE_VACATED outcome).
  → If RS maintains AT_RISK classification (with documented evidence) → case continues uninterrupted.
```

**Guard condition:** The contradiction trigger fires ONLY when ALL of the following are true:
- Current substate = RESOLVING_ACTIVE (not RESOLVING_MONITORING or CLEARED)
- No QUALITY_STATE_CHANGED with adverse signal from SQ Driver in last CP-ARR-CONTRADICTION-WINDOW days
- No new Recovery case opened (no RECOVERY_CASE_OPENED from Recovery OS) in last CP-ARR-CONTRADICTION-WINDOW days
- No adverse Continuity posture change (no RESERVATION_POSTURE_CHANGED to adverse posture) in last CP-ARR-CONTRADICTION-WINDOW days

**Single-fire rule:** Contradiction flag fires at most once per RESOLVING_ACTIVE episode. If RS maintains AT_RISK classification, no second flag may be emitted until the case enters a new RESOLVING_ACTIVE episode.

### 4.4 Initiation Requirements (D27)

Initiation = substantive application of at least one of T1, T2, T3, T4, T5, T7. T8 (watchful-waiting) counts as initiation only when obligations are substantively discharged. **T6 alone does NOT constitute initiation** — T6 addresses timing, not deterioration.

**T1 Substantive Threshold (D27):** All four conditions required — (i) event-referenced, (ii) customer-delivered, (iii) states what Wiom is addressing, (iv) gives next concrete step or obligation status. Fewer than four = ceremonial, not substantive.

### 4.5 AT_WATCH Passive Monitoring Mode *(v1.3 — AMD-ARR-11)*

**Trigger:** RELATIONSHIP_STATE_WATCH_SIGNAL (P1) received from RS OS.

**What this mode IS:**
- **Documentation:** ARR OS logs the watch signal with evidence snapshot and RS watch reference
- **Eligibility pre-staging:** ARR OS verifies that all ARR intake prerequisites are met (evidence complete, case_id available, D26 template ready)
- **Passive monitoring:** ARR OS monitors subsequent RS OS emissions during the watch window for AT_RISK escalation
- **Readiness:** if AT_RISK is emitted → ARR OS case opens within CP-ARR-WATCH-FAST-INTAKE SLA (faster than standard intake because pre-staging is complete)

**What this mode IS NOT (D11 preserved):**
- Does NOT open a RESOLVING case
- Does NOT author RESOLVING state
- Does NOT apply T1–T8 (toolkit is not active — no case)
- Does NOT contact the customer (D6 — customer must not know they are being watched)
- Does NOT count toward case duration caps (D27 — no case is open)

**Passive monitoring outputs:**
- Log entry only (internal): watch_start_date, evidence_snapshot, RS_watch_reference
- No ESR event emitted by ARR OS during passive monitoring — observation only

**Escalation on AT_RISK:**
- RS OS emits AT_RISK during watch window → ARR OS opens RESOLVING case within CP-ARR-WATCH-FAST-INTAKE (default: 30 minutes vs. standard CP-ARR-31 fast-engagement SLA)
- Pre-staging complete → T1 (Acknowledgment Communication) can fire within the fast-engagement window without needing to re-verify prerequisites

**Watch window expiry:**
- If RS OS emits WATCH_RESOLVED_WITHOUT_ESCALATION → ARR OS closes passive monitoring log, no action
- If CP-RS-WATCH-MAX-DURATION expires with no AT_RISK → ARR OS passive monitoring ends automatically

**Governance:**
Constitution Steward receives monthly summary of AT_WATCH observations: count, escalation rate (watch → AT_RISK), watch-to-AT_RISK conversion rate. High conversion rate = AT_RISK threshold may be too high; low conversion rate = AT_WATCH threshold may be too low.

---

## §5 — INTERVENTION TOOLKIT (T1–T8)

### 5.1 Governing Discipline

The toolkit is a **closed, Steward-versioned enumeration** (D16). Operators may not improvise outside T1–T8. Two paths when toolkit is insufficient: escalate to Steward for new-tool review, or close as can't-resolve and hand off to Closure OS. Improvisation is doctrine violation regardless of intent.

Per D16 Tool-Specification Sub-Clause, every tool ships with four components: (i) owner, (ii) metrics, (iii) rollback trigger, (iv) kill switch. Per D18, every tool ships with a substantive-application threshold. T1's threshold is doctrinally locked (§4.4). T2–T8 thresholds to be locked by OS Owner per D16/D18; Steward review required at deployment.

### 5.2 Tool Definitions *(v1.2: §5.2.1 Internal Validation Gate added — AMD-ARR-02; v1.3: T5 Rate Card added — AMD-ARR-15)*

**T1 — Acknowledgment Communication**

Event-referenced statement to the customer of the specific deterioration. Default at every active intake. Per D6 (event-referenced) + D28 (resolution structure). Substantive threshold locked: (i) event-referenced — names specific deterioration events, (ii) customer-delivered — receipt confirmed, (iii) states what Wiom is addressing, (iv) gives next step or obligation status. All four required.

Anchor doctrines: D6, D27, D28.

**T2 — Recovery Debt Discharge Escalation**

Push for action on undischarged restorative obligations Wiom already owes. Surfaces an existing obligation Recovery/Payment hasn't yet acted on. **Never creates new obligations; only surfaces what's already owed.** Distinct from T3/T4: T2 acts on known liability; T3/T4 ask another OS to do new work.

Trigger: Open obligation traced in CM OS person-level obligation ledger (CM-9) or Payment domain.
Anchor doctrines: D7, CM-9, Closure OS Doctrine #26.

**T3 — SQ Investigation Flag**

Mark a quality issue for SQ Driver priority investigation. **Flag only, not command** — SQ owns its own response decision. Recipient responds per D17 three-state contract (acknowledged / dispositioned / rejected-with-reason). SLA per CP-ARR-33/CP-ARR-34 (standard) or CP-ARR-35/CP-ARR-36 (verification-window).

Trigger: Active or recurring quality cause traced in SQ evidence.
Anchor doctrines: D17 + Flag-Response-Required Sub-Clause.

**T4 — Recovery Action Flag**

Mark a stuck Recovery case for priority reopen/re-investigation. **Flag only, not command.** Distinct from T2: T2 is for known undischarged obligations; T4 is for cases that closed but evidence suggests nominal resolution (e.g., recurring symptoms, D14 same-unresolved pattern).

Trigger: Recovery case closed clean but evidence suggests resolution was nominal.
Anchor doctrines: D17, D14, D8 Recovery-Truth-Sovereignty Sub-Clause.

**T5 — Non-Contingent Restorative Compensation**

Per D8 — accumulated damage Recovery couldn't see, paid regardless of customer's stay/leave decision. Addresses cumulative customer experience, not incident classification. Rate-card-bounded with five structural invariants: (i) enumerated circumstance-only inputs, (ii) same-circumstance = same-tier, (iii) per-tier authorisation escalation, (iv) published + version-controlled + customer-visible-on-request, (v) same-payout-on-exit test.

**Recovery-Truth-Sovereignty (D8):** May compensate for relationship damage; may NOT reclassify incident severity, dispute Recovery's causality, or substitute its judgment for Recovery's incident truth.

Anchor doctrines: D8, D19 F1 Anti-ROI Sub-Clause.

**T6 — Reservation-Window Extension Request**

OS requests extension of RESERVATION_EXPIRED firing; Continuity OS executes. **Only** with active Wiom-side corrective action with bounded expected completion and traceable operational work — not "investigation uncertainty" or indefinite deferral. Bounded by CP-CON-10 hard cap. Case-by-case documented; never automatic on AT_RISK.

**T6 alone does NOT constitute initiation** (D27) — must pair with another initiating tool. Each invocation emits a structured auditable event with: requester ID, approver, corrective-action reference, expected completion, extension duration, actual outcome.

Anchor doctrines: D27, Continuity OS A3.

**T7 — Confirm-and-Handoff**

The tool for apparently-non-Wiom AT_RISK cases. Verify no hidden Wiom cause exists (RS reason might be wrong; customer verbal claim not constituent evidence per RS OS #20). Discharge any obligations Wiom owes along the way. Clean handoff to Closure OS with appropriate attribution per D26. **Verification IS the work** — confirming non-Wiom is substantive action, not idle waiting.

Trigger: Apparently-non-Wiom case per D7 Non-Wiom verification sub-clause (reason indicates behavioral drift / life change / competitive alternative / area unavailability).
Anchor doctrines: D7, D26, Closure OS Doctrine #19.

**T8 — Documented Watchful-Waiting**

RESOLVING_MONITORING substate per D13. Active documented governance — not inaction. Three preconditions all required: (a) all Wiom-side obligations at intake discharged per D7, (b) decision documented with cited reasoning and signed, (c) time-bounded: 30-day cap (CP-ARR-27). At cap: exactly one of three outcomes — clear, escalate, or fail. No fourth. Signal deterioration during window triggers immediate escalation.

Anchor doctrines: D13, D7, D27.

#### §5.2.1 — Internal Validation Gate (T1 and T5) *(v1.2 — AMD-ARR-02)*

**Rationale:** T1 and T5 are the two customer-facing commitments this OS makes. A T1 acknowledgment sent to the wrong customer, or a T5 compensation triggered on a mis-classified case, are both harder to unwind than to prevent — they create obligation records, customer expectations, and audit entries that cannot simply be reversed. Unlike T3/T4 flags (which the receiving OS can reject) or T6 requests (which Continuity OS may deny), T1 and T5 author durable facts. The gate is mandatory, not advisory.

Before any customer-facing action under **T1 (Acknowledgment Communication)** or **T5 (Non-Contingent Restorative Compensation)**, the following validation gate must complete internally:

| Gate check | Required for T1 | Required for T5 |
|---|---|---|
| Classification confidence tier ≥ MEDIUM | YES | YES |
| Evidence trace is complete (not null) | YES | YES |
| `case_id` and `service_instance_id` match (no merge conflict) | YES | YES |
| Rate-card tier is determined and within bounds | No | YES |
| Operator authorisation level matches rate-card tier | No | YES |

**Emergency bypass:** Operator may bypass with Steward-level authorisation (logged, auditable). Bypass is for time-critical communication (e.g., major outage affecting the customer during active RESOLVING), not for routine omission or convenience.

**Gate failure behaviour:** If any required gate check fails, the tool action is held. The operator receives a gate-failed notification with the specific check that did not pass. Resolution of the failing check re-queues the tool for execution — it does not require full case re-evaluation.

#### T5 — Non-Contingent Restorative Compensation Rate Card *(v1.3 — AMD-ARR-15)*

*(T5 structural definition above unchanged. Below adds the computation rule per D-P05.)*

**T5 Rate Card — Per D-P05 (AMD-ARR-15):**

**Computation rule (binary — D-P05):**

| Question | Answer | Action |
|---|---|---|
| Was service effectively unusable during the harm period? | YES — throughput ≤ CP-ARR-T5-UNUSABLE-THRESHOLD % of plan speed, sustained for ≥ CP-ARR-T5-UNUSABLE-DURATION hours | Compensation = daily_rate × harm_days |
| Was service effectively unusable? | NO — service was degraded but above threshold; or intermittent but usable | T5 does NOT apply. T5 is not a degradation compensator — it is an unusability compensator. Recovery OS handles degradation compensation. |

**Computation formula:**
- `daily_rate` = customer's paid plan amount ÷ plan_duration_days
- `harm_days` = number of days service was effectively unusable per binary test above
- `compensation_amount` = daily_rate × harm_days
- `cap` = pro-rata for the billing period — compensation_amount cannot exceed the amount the customer paid for the affected period

**Form:** Restorative credit only — per D-018A (Wiom caused harm → Wiom-created value → credit form). Not cash.

**Authorization tiers (per D8 five structural invariants):**

| Compensation amount | Authoriser |
|---|---|
| ≤ CP-ARR-T5-OPERATOR-TIER | Operator authorises |
| > CP-ARR-T5-OPERATOR-TIER and ≤ CP-ARR-T5-SUPERVISOR-TIER | Supervisor authorises |
| > CP-ARR-T5-SUPERVISOR-TIER | Steward authorises |

**Non-contingency invariant (INV-ARR-21 reinforcement):** Compensation is determined based on evidence of harm alone. The computation does NOT change based on whether the customer stays or exits. Same evidence → same computation → same payout regardless of customer outcome. T5 compensation computed while customer exits = same amount as if they stayed.

### 5.3 Prohibited Actions & Conflict Resolution *(D16; v1.2: contradiction trigger rule added — AMD-ARR-10)*

**Prohibited Actions (D16):**

Discounts on recharge pricing. Loyalty/reward programmes. Save coupons/offers. "Stay and get X" framing. Dedicated retention-team contact (D6 Embedded-Specialist violation). "Save budget" — discretionary spending aimed at preventing exit. Win-back campaigns / "come back" messaging. Operator improvisation outside T1–T8.

**Existing rule (D29 — RS upstream correction):**
RS corrects AT_RISK during active case → Case vacated (D29). Actions stand. Obligations still discharge. No failure attribution.

**Contradiction trigger rule (AMD-ARR-10 — v1.2):**
Sustained healthy signals during RESOLVING (no new adverse SQ, Recovery, or Continuity signal for CP-ARR-CONTRADICTION-WINDOW days) → ARR OS emits CROSS_OS_FLAG_EMITTED to RS OS requesting contradiction assessment (see §4.3 for full transition specification).

- If RS evaluates and issues RELATIONSHIP_STATE_CORRECTED → case VACATED per D29.
- If RS maintains AT_RISK classification (with documented evidence basis) → case continues without change.

---

## §6 — FACTS, SIGNALS & DECISION INPUTS

### 6.1 Evidence Sources (D25 — enumerated read-contracts)

| Source | What OS receives | Use |
|---|---|---|
| RS OS | Classification + confidence tier; reason classification (7-category taxonomy); evidence summary; overlay (Fragile/Stable/Deep Active); historical trajectory | Trigger (Medium+ AT_RISK), effort calibration, reason-aware tool selection |
| CM OS | Person-level prior history (explicit query only); carried-forward obligations; prior intervention outcomes (descriptive); A10 IDENTITY_RESOLUTION_COMPLETED *(Step 4B — ESR EXPECTED SLA <1 hr, added here)* | Cross-instance context, obligation status; A10: identity for this SI confirmed → update person-level context within 1 hr |
| Recovery OS | Recovery case state; Recovery Debt status; closure evidence; P6 RECOVERY_CASE_HOLD_FLAG *(Step 4B — in §9.2 and RR MANDATORY, added here)* | T2 escalation, T4 flagging, accumulated-damage context; hold flag: informs active-case handling when Recovery has placed a hold |
| Continuity OS | Reservation-state machine state; posture state (read-only) | T6 extension context, timing awareness |
| Closure OS | `closure_initiation_reason`, `closure_attribution` (for re-entry context post-handoff); CLOSURE_INITIATED event *(Step 4B — RR MANDATORY, added here)* | Post-handoff learning; CLOSURE_INITIATED during active RESOLVING → F4 EXPLICIT_CLOSURE_DETERIORATION_LINKED if deterioration-linked (§2.3 failure boundary) |
| SQ Driver | Quality state, fault domain, investigation status: QUALITY_STATE_CHANGED (INFORMATIONAL — quality evidence for case strategy and T5 unusability assessment); QUALITY_INVESTIGATION_TRIGGERED (INFORMATIONAL — note investigation_id; await QUALITY_INVESTIGATION_COMPLETED); **QUALITY_INVESTIGATION_COMPLETED (SQ4) *(Step 6B — RR MANDATORY, named here explicitly; AMD-ARR-13)*** — governed T3 investigation disposition (cannot_resolve / can_resolve / inconclusive); cannot_resolve with disposition_confidence ≥ MEDIUM = F1 Path A evidence satisfied. inconclusive does NOT satisfy F1 Path A. ARR OS must NOT act on QUALITY_INVESTIGATION_TRIGGERED alone — await QUALITY_INVESTIGATION_COMPLETED; match via investigation_id. | T3 flagging; quality-cause verification; F1 Path A determination (SQ4 MANDATORY); T5 unusability assessment |
| **RS OS** | **RELATIONSHIP_STATE_WATCH_SIGNAL (P1 — AMD-RS-09)** | ***(v1.1)* PASSIVE MONITORING ONLY. Triggers §4.5 AT_WATCH Passive Monitoring Mode — pre-staging only. MUST NOT trigger case opening. *(v1.3 — AMD-ARR-11)* Formal §4.5 protocol applies.** |
| A4 SERVICE_TRANSFER_REQUESTED (ESR) *(Step 4B — RR MANDATORY, added here)* | Transfer request received for this `service_instance_id` | Immediate trigger: CASE_VACATED_BY_SERVICE_TRANSFER (§4.1 — AMD-ARR-01). Outstanding obligations carried to transfer context. No failure attribution. |
| A1 CONNECTION_CHANGED (ESR — CL OS) *(Step 4B — ESR MANDATORY, added here)* | Physical connection serving this `service_instance_id` has changed: old_connection_id → new_connection_id, change_reason (DEVICE_REPLACEMENT \| CSP_REASSIGNMENT \| UPGRADE \| FAULT_REPLACEMENT \| ADDRESS_CORRECTION) | Update connection context within the active case. No auto-vacate — connection change ≠ case close. Evidence context must reflect new connection_id going forward. |
| A2 COMMUNICATION_DELIVERY_STATUS_UPDATED (ESR — Communications layer) *(Step 4B — ESR MANDATORY, added here)* | Delivery status for a Wiom-sent message: SENT \| DELIVERED \| EXPOSED \| ACKNOWLEDGED \| FAILED \| UNKNOWN | MANDATORY for T1 substantive threshold (D27): T1 requires "customer-delivered — receipt confirmed." ARR OS must consume A2 to verify T1 communication obligation is met. FAILED or UNKNOWN = obligation not satisfied. |
| A15 NPS_SCORE_RECEIVED (ESR — NPS/CRM layer) *(Step 4B — ESR MANDATORY for CANCELLATION_INTENT only, added here)* | NPS survey response with verbatim_sentiment_flag | Consume ONLY when `verbatim_sentiment_flag = CANCELLATION_INTENT`. Customer-declared cancellation-intent: ARR OS checks for unresolved harm. If unresolved harm found → case remains open. If no unresolved harm → respects P5. **NPS score value is NOT consumed** — see §6.2 prohibition on NPS scores as inputs. CANCELLATION_INTENT is a stated customer intent signal, not a satisfaction score. |
| W1 WORK_ORDER_CANCELLED (ESR — B2I OS) *(Step 4B — ESR MANDATORY, added here)* | Work order cancelled before installation completed. `service_instance_id` minted at work order raise is now void. | Remove SI if flagged in AT_WATCH passive monitoring log. Architecture v2.2 §1E.11 principle: all OSes that became SI-aware at mint must hear the unwind. No active RESOLVING case will exist for a pre-installation SI (AT_RISK requires active service), but AT_WATCH log entries must be cleared. |
| **REASON_CLASSIFICATION_EMITTED (ESR Event 22 — RS OS)** *(Step 4B — RR MANDATORY)* | RS OS has completed reason classification for this `service_instance_id`: primary reason category (7-category taxonomy), confidence tier, evidence references. | **MANDATORY.** Consume to update the case reason classification context used in tool selection (T3 SQ path vs T4 Recovery path vs T7 Confirm-and-Handoff), effort calibration, and F-code determination. Reason classification can arrive mid-case as RS refines its evidence — ARR OS must update its working reason context on receipt. |

### 6.2 Prohibited Inputs

- Customer value, LTV, predicted LTV, ARPU, revenue, recharge size, tenure-as-value (D5, D22)
- Predicted churn probability or propensity scores (D5)
- NPS, satisfaction scores (D2, D18). **Clarification (Step 4B):** This prohibits using NPS score values as relationship-quality inputs or treatment-differentiation signals. It does NOT prohibit consuming `verbatim_sentiment_flag = CANCELLATION_INTENT` from A15 NPS_SCORE_RECEIVED — CANCELLATION_INTENT is a stated customer intent signal routed directly to ARR OS (ESR INV-RS-13 excludes RS OS; ARR OS is MANDATORY consumer per §6.1). The score itself is never read.
- Customer-scoring or segmentation outputs from any source (D22)
- Demographic cohorts, psychographic cohorts (D22)
- ***(v1.1 — AMD-RS-09)* AT_WATCH signal as a trigger, intake criterion, or watchlist input. P1 RELATIONSHIP_STATE_WATCH_SIGNAL is passive context for pre-staging only — never a trigger for new cases. (INV-ARR-28/29)**

---

## §7 — EXECUTION MODEL (D24)

### 7.1 Operating Model

**System-orchestrated, human-applied bounded discretion.** The system orchestrates workflow, routing, timeouts, and audit. Embedded specialists apply T1–T8 within bounded discretion. Automation assists execution; automation never authors judgment.

### 7.2 Automation Boundary

| Automation MAY (assist) | Automation MAY NOT (judgment) |
|---|---|
| Workflow orchestration, case routing, substate transitions | Causal judgment (Wiom-fault vs not) |
| Obligation verification, evidence collation | Compensation discretion within a tier |
| D8 rate-card tier bounds calculation from circumstance inputs | Relationship-state interpretation |
| Timeout tracking and alerts | Persuasion-vs-resolution wording calls |
| Audit-trail capture, communications delivery infrastructure | D13 watchful-waiting decision |
| D17 flag generation from traced evidence | D7 non-Wiom verification conclusions |
| | Tool selection within T1–T8 |
| | Same-cause matching adjudication (D14) |

**Test:** Does the system present, compute, log, or remind (assist) — or does it decide (judgment)? Only assist at V1.

### 7.3 Embedded Specialist Model (D6)

Specialists embedded within existing customer support — not a dedicated team with its own identity, branding, KRAs, or internal language. Dual reporting: operational axis (support manager — scheduling, staffing) and functional axis (OS Owner — doctrine compliance, audit, tool application). On any decision materially affecting doctrine compliance, the functional axis dominates.

### 7.4 Capacity Model (D9)

Caseload growth is a diagnostic of upstream SQ/Recovery/system debt. Scaling responses:
- **Permanent staffing:** Requires upstream corrective action complete and caseload still growing.
- **Temporary staffing:** OK with upstream corrective plan + deadline; sunset matched to upstream timeline.
- **Pure staffing increase without upstream commitment:** Denied.

---

## §8 — INTERFACE CONTRACT

### 8.1 Reads-From

Per §6.1. All read-contracts are enumerated in D25. Change control covers both schema and semantic layers (D25 Semantic-Stability Sub-Clause). Read-only — OS never writes to upstream OS state.

**SQ4 read contract (QUALITY_INVESTIGATION_COMPLETED — Step 6B; AMD-ARR-13 F1 Path A):**

> ARR OS consumes QUALITY_INVESTIGATION_COMPLETED (SQ4) from SQ Driver as **MANDATORY — F1 Path A evidence per RR v2.3**. When ARR OS has emitted CROSS_OS_FLAG_EMITTED (T3) or a T3 investigation is independently triggered, ARR OS must await SQ4 for the linked investigation_id before determining F1 ROOT_CAUSE_UNFIXABLE. Disposition rules: `cannot_resolve` with disposition_confidence ≥ MEDIUM → F1 Path A satisfied (apply F1 determination protocol per AMD-ARR-14). `can_resolve` → resolution path continues; case does not close. `inconclusive` → does NOT qualify as F1 Path A evidence; ARR OS may wait for a second investigation within T3 SLA before treating as inconclusive. ARR OS MUST NOT act on QUALITY_INVESTIGATION_TRIGGERED alone — wait for QUALITY_INVESTIGATION_COMPLETED. Match via investigation_id linking SQ-12 and SQ4.

**P1 read contract (AMD-RS-09; v1.3 extended by AMD-ARR-11):**

> ARR OS consumes RELATIONSHIP_STATE_WATCH_SIGNAL (P1) from RS OS as **informational pre-staging context only**. Protocol: §4.5 AT_WATCH Passive Monitoring Mode. When P1 arrives for a service_instance with no active ARR OS case: triggers §4.5 passive monitoring — log, pre-stage prerequisites, monitor. When P1 arrives for a service_instance with an active ARR OS case: used as supporting context within the existing case only — does not change substate or timing. P1 NEVER constitutes initiation of RESOLVING under D27.

### 8.2 Writes-To (Semantic Event Contracts)

**ESR taxonomy note:** This OS introduces REQUEST and SYSTEM_ALERT event classes not present in ESR v1.0 (which uses FACT primarily). These are legitimate architectural additions — a flag IS a request, not a fact; an SLA breach IS an alert, not a fact. Event classes used below are authoritative for this OS; ESR v2.3 is aligned.

**ARR_CASE_OPENED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance_id |
| Partition key | service_instance_id |
| Semantic guarantee | An at-risk resolution case has been opened. Intake is audit-critical and emits as a dedicated event with full intake context, distinct from subsequent state changes. |
| Idempotency key | service_instance_id + case_id |
| Schema version | 1.0 |
| Required payload | service_instance_id, case_id, customer_id, intake_trigger (AUTOMATIC_MEDIUM_PLUS / AUTOMATIC_HIGH / MANUAL_D15), rs_classification_reference (AT_RISK event ID), rs_reason_classification, rs_confidence_tier, evidence_snapshot_at_intake, opened_at |
| Additional on MANUAL_D15 | steward_authorisation_reference, evidence_trace, escalation_record_id |
| Consumers | RS OS (MANDATORY — reflect RESOLVING), Continuity OS (MANDATORY — posture), CM OS (EXPECTED — person-level history), Constitution Steward (INFORMATIONAL — audit), Support tools (EXPECTED), Analytics (INFORMATIONAL) |

**RESOLVING_STATE_CHANGED** *(v1.3: f_code field updated — AMD-ARR-14; ESR sync Jun 11: single resolving_state field — Satyam A3)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance_id |
| Partition key | service_instance_id |
| Semantic guarantee | The at-risk resolution case changed state. `RESOLVING` authored by this OS; RS OS reflects. |
| Idempotency key | service_instance_id + resolving_state + changed_at |
| Schema version | 1.3 |
| Required payload | service_instance_id, case_id, resolving_state (RESOLVING_ACTIVE / RESOLVING_MONITORING / CLEARED / FAILED / VACATED), changed_at |
| Optional payload | prior_substate (audit convenience — consumers that need history may also derive from event sequence) |
| Additional on CLEARED | success_evidence (three conditions per §2.3). **Note:** CLEARED emits resolution evidence to RS OS. RS OS evaluates the evidence and authors the AT_RISK → ACTIVE_ENTITLED classification change per its own doctrine. This OS does NOT command RS to clear AT_RISK — it provides the evidence; RS makes the classification decision. This follows the reflected-not-authored pattern: this OS authors RESOLVING; RS reflects it. RS authors classification changes; this OS does not. |
| Additional on FAILED | `f_code` (object — AMD-ARR-14: `primary_cause` F1/F2/F3/F4/UNKNOWN + `supporting_causes` array), `evidence_trace`, `D26_payload` per AMD-ARR-12 schema |
| Additional on VACATED | upstream_correction_reference, RS correction event ID |
| Consumers | RS OS (MANDATORY — reflect state), Continuity OS (MANDATORY — posture decision), Closure OS (MANDATORY on FAILED — handoff), CM OS (EXPECTED — person-level history), Support tools (EXPECTED), Analytics (INFORMATIONAL) |

*(A3 ruling Jun 11 2026: single resolving_state field is the ESR pattern — consistency across all \*_STATE_CHANGED events wins. prior_substate added as optional for audit convenience.)*

**Additional on FAILED *(v1.3 — AMD-ARR-14)* — updated from v1.0 single-value subreason:**

| Field | Value |
|---|---|
| `f_code` | **Object (AMD-ARR-14):** `primary_cause` (F1 / F2 / F3 / F4 / UNKNOWN) + `supporting_causes` (array — zero or more additional F-codes). Primary_cause governs routing to Closure OS and closure_initiation_reason. Supporting_causes preserved for audit and learning. |
| `evidence_trace` | Per D1 three-condition failure test |
| `D26 payload` | Per AMD-ARR-12 schema: f_code (object), obligations (array), evidence_summary, tool_log, communication_reference_id, recovery_reference_id (conditional), case_duration_days, case_id, emitted_at |

**Primary cause routing rules:**

| Primary cause | Closure OS closure_initiation_reason |
|---|---|
| F1 (ROOT_CAUSE_UNFIXABLE) | `deterioration-unresolved` with wiom_service_failure attribution |
| F2 (CUSTOMER_UNREACHABLE) | `deterioration-unresolved` with unknown attribution (contact failure, not causal failure) |
| F3 (DURATION_CAP_EXCEEDED) | `deterioration-unresolved` with attribution from evidence_summary |
| F4 (EXPLICIT_CLOSURE_DETERIORATION_LINKED) | `deterioration-unresolved` with customer-choice + wiom_service_failure attribution |
| UNKNOWN | `deterioration-unresolved` with unknown attribution |

**Supporting causes:** Not used for routing — stored in D26 payload for audit trail, failure taxonomy analysis, and quarterly Steward review of multi-cause distribution.

**Primary cause selection constraint:** Primary_cause must be the cause that is most direct cause of case closure (the reason the case is ENDING). If F4 fired today and F1 was also true → primary=F4 (what ended it), supporting=F1. If 90-day cap hit but F1 was also true → primary=F3 (cap ended it), supporting=F1.

**CROSS_OS_FLAG_EMITTED**

| Field | Value |
|---|---|
| Event class | REQUEST |
| Entity scope | service_instance_id |
| Partition key | service_instance_id |
| Semantic guarantee | A priority flag has been sent to a recipient OS. Flag, not command (D17). |
| Idempotency key | service_instance_id + case_id + recipient_os + flag_type + emitted_at |
| Schema version | 1.0 |
| Required payload | service_instance_id, case_id, recipient_os (SQ_DRIVER / RECOVERY_OS / RS_OS), flag_type (T3_SQ_INVESTIGATION / T4_RECOVERY_REOPEN / CONTRADICTION_CHECK_REQUESTED), evidence_reference, SLA_tier (STANDARD / VERIFICATION_WINDOW), emitted_at |
| Consumers | Recipient OS (MANDATORY per D17 three-state response), Constitution Steward (MANDATORY — SLA timer start; required to detect breach and emit CROSS_OS_FLAG_SLA_BREACH per D17), Analytics (INFORMATIONAL) |

**CROSS_OS_FLAG_SLA_BREACH** *(ESR sync Jun 11 2026 — explicit contract added per ESR v2.2 A4 ruling; Satyam A4)*

| Field | Value |
|---|---|
| Event class | SYSTEM_ALERT |
| Entity scope | service_instance_id |
| Partition key | service_instance_id |
| Semantic guarantee | A priority flag SLA has been breached per D17 SLA-Escalation-Audit-Event Sub-Clause. |
| Required payload | service_instance_id, case_id, flag_id, originating_os, recipient_os, flag_type, sla_type, breach_at, escalation_path |
| Consumers | Constitution Steward (MANDATORY — escalation), originating_os (MANDATORY — audit trail), recipient_os (MANDATORY — escalation response), Analytics (INFORMATIONAL) |

*(A4 ruling Jun 11 2026: both halves needed — service_instance_id/case_id for routing; originating_os/recipient_os for audit trail of which OS failed to respond. Merged payload is canonical.)*

**RESTORATIVE_COMPENSATION_DETERMINED** *(ESR sync Jun 11 2026 — explicit contract corrected per ESR v2.2 A5 ruling; Satyam A5)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance_id |
| Partition key | service_instance_id |
| Semantic guarantee | Non-contingent restorative compensation (T5) has been determined per D8. Determination and execution are separate acts — this OS determines; Payment OS / Credit Ledger executes. Execution confirmation is Payment OS's event, not this OS's. Naming aligns with Recovery OS pattern (RECOVERY_COMPENSATION_DETERMINED). |
| Required payload | service_instance_id, case_id, compensation_type, amount, rate_card_version, authorization_tier, circumstance_inputs (enumerated), non_contingent_confirmation (boolean — same-payout-on-exit validated), determined_at |
| Consumers | Payment OS / Credit Ledger (MANDATORY — process per Payment OS execution rules; may return execution status including rejection), CM OS (EXPECTED — obligation ledger), Constitution Steward (MANDATORY — D8 structural lock "Steward-audited"; every T5 determination must reach Steward), Analytics (INFORMATIONAL) |

*(A5 founder ruling Jun 11 2026: rate_card_version not rate_card_tier. Per D-P05, T5 compensation is BINARY — no tiers by classification level. A field named rate_card_tier architecturally implies tiered compensation, contradicting D-P05. We version policy; we do not encode policy into event names.)*

**RESERVATION_EXTENSION_REQUESTED**

| Field | Value |
|---|---|
| Event class | REQUEST |
| Entity scope | service_instance_id |
| Partition key | service_instance_id |
| Semantic guarantee | T6 reservation-window extension requested from Continuity OS. |
| Required payload | service_instance_id, case_id, requester_id, approver_id, corrective_action_reference, expected_completion, extension_days_requested, justification, requested_at |
| Consumers | Continuity OS (MANDATORY — execute or deny), Constitution Steward (INFORMATIONAL — audit) |

**CASE_VACATED_BY_SERVICE_TRANSFER** *(ESR v2.3 A5 — AMD-ARR-01; Step 4A — in ESR + RR, contract added here)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance_id |
| Partition key | service_instance_id |
| Semantic guarantee | An active at-risk resolution case has been vacated because SERVICE_TRANSFER_REQUESTED was received for this `service_instance_id`. No failure attribution. Case closes immediately. Outstanding obligations are carried to transfer context — not discharged, not forgiven. Distinct from CASE_VACATED (D29 upstream correction): the AT_RISK classification may have been correct; the case closes because the service_instance is transferring, not because the risk was resolved. |
| Idempotency key | service_instance_id + case_id + vacated_at |
| Schema version | 1.0 |
| Required payload | service_instance_id, case_id, customer_id, case_type (fixed value: AT_RISK_RESOLUTION — Step 6A: field added to align with ESR A5 canonical schema), vacated_reason (fixed value: SERVICE_TRANSFER), transfer_request_reference (A4 event ID that triggered vacate — audit linkage), outstanding_obligations (array — carried to transfer context, not discharged, not forgiven; empty array if none), vacated_at |
| Consumers | RS OS (MANDATORY — service transfer vacate ≠ churn signal; RS updates classification on receipt), CM OS (MANDATORY — exclude from ARR performance metrics; record transfer-closure event) |

**ARR_D26_CORRECTION_EMITTED** *(ESR v2.3 Event 40 — AMD-ARR-12; Step 4A — in ESR + RR, contract added here; Step 6A — schema aligned to ESR canonical structure Jun 16 2026)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance_id |
| Partition key | service_instance_id |
| Semantic guarantee | A field in a previously emitted D26 at-risk-resolution-failed payload was found erroneous post-emission. The original D26 payload is immutable and unaltered (INV-ARR-25). This event carries the correction diff and authorisation record. Consumers update their downstream processing using the corrected field value. |
| Idempotency key | service_instance_id + case_id + correction_id |
| Schema version | 1.1 (Step 6A — schema aligned to ESR: corrected_fields object + diff object; field renames: original_case_id→case_id, corrected_field/original_value/corrected_value→corrected_fields+diff objects, authorised_by→authorised_by_os_owner, steward_authorisation_reference→authorised_by_steward; optional supporting_evidence_reference added per ESR AMD-ARR-12 canonical design) |
| Required payload | service_instance_id, case_id (original ARR case that emitted the D26 payload), original_d26_emitted_at, correction_id, corrected_fields (object: field_name → corrected_value — one entry per erroneous field being corrected), diff (object: field_name → {from: original_value, to: corrected_value} — explicit before/after for each corrected field; audit trail), correction_reason, authorised_by_os_owner (OS Owner authorisation reference), authorised_by_steward (Steward authorisation reference), corrected_at |
| Optional payload | supporting_evidence_reference (reference to supporting evidence for the correction — audit trail supplement) |
| Consumers | Closure OS (MANDATORY — update closure_attribution composition with corrected D26 field value), Constitution Steward (MANDATORY — audit trail; D26 correction is audit-critical), Analytics (INFORMATIONAL) |

### 8.3 Write-Back Prohibition

At-Risk Resolution OS never writes to:
- RS OS classifications (RS authors, this OS reflects `RESOLVING` only)
- SQ Driver quality truth
- Recovery OS incident truth or causality (D8 Recovery-Truth-Sovereignty)
- Continuity OS posture decisions (T6 is a request, not a command)
- Closure OS custody states
- CM OS identity or memory (CM OS receives events per standard consumer pattern)
- Any customer-facing treatment surface outside T1–T8 toolkit

---

## §9 — REQUIRED OUTPUTS & DEPENDENCIES

### 9.1 Required Outputs

| Output | Consumer(s) | Purpose |
|---|---|---|
| `RESOLVING` state authoring | RS OS (reflect), Continuity OS (posture), Support tools | Coordination signal |
| Failure payload (D26) | Closure OS | Complete handoff for `deterioration-unresolved` closure |
| Priority flags (T3/T4) | SQ Driver, Recovery OS | Upstream investigation |
| Compensation awards (T5) | Payment OS, CM OS obligation ledger | Payout execution, obligation tracking |
| Reservation extension requests (T6) | Continuity OS | Timing management |
| Case audit trail | Constitution Steward, Quarterly Audit Forum | Governance |
| Upstream false-positive signals (D29) | RS OS classification audit | Classification quality feedback |

### 9.2 Dependencies

| Dependency | Status | Why needed |
|---|---|---|
| RS OS v1.3 | Locked (Jun 11 2026) | Emits AT_RISK (trigger) + P1 RELATIONSHIP_STATE_WATCH_SIGNAL (passive monitoring) + RELATIONSHIP_STATE_CORRECTED v1.2 (vacates cases per D29, with named mandatory consumers); must handle CONTRADICTION_CHECK_REQUESTED flag type (AMD-ARR-10) |
| Continuity OS v1.1 | Locked (Gate A GO) | CP-CON-10 initiation timeout; T6 interface |
| Closure OS v1.3 | Locked (Jun 12 2026) | Receives `at-risk-resolution-failed` handoff with D26 payload per AMD-ARR-12 schema |
| Recovery OS v1.2 | Locked (Jun 11 2026) | T4 flag recipient; Recovery Debt context; P6 RECOVERY_CASE_HOLD_FLAG (informational for active cases). T3 investigation disposition field needed for F1 Path A (AMD-ARR-13) |
| CM OS v1.2 | Locked (Jun 11 2026) | Person-level obligation ledger; prior history; A10 identity confirmation |
| SQ Driver v1.1 | Locked (Gate A GO) | T3 flag target; quality-cause verification. *(v1.3)* T3 investigation must emit disposition (cannot_resolve / can_resolve / inconclusive) for F1 Path A |

### 9.3 External Dependencies and Blockers

*(Note: D8 rate-card ₹ values launch blocker RESOLVED by AMD-ARR-15. Removed from §17.2.)*

Full classification of lock blockers and launch blockers in §17.1 and §17.2. Key remaining external dependencies:

| Dependency | Owner | Classification |
|---|---|---|
| RS OS 7-category reason taxonomy | RS OS spec team | Launch blocker |
| CP-CON-10 numeric value | Continuity OS spec | Launch blocker |
| Closure OS `external-life-event` closure reason | Closure OS spec | ✅ Resolved — Closure OS v2.0 (locked Jun 16 2026) defines `external-life-event` as one of 10 `closure_initiation_reason` codes (§3a) |
| ESR taxonomy update (REQUEST, SYSTEM_ALERT classes) | Architecture | Resolved — ESR v2.3 aligned |
| Rename cascade across 6 interface specs | Architecture | Resolved — v1.4 |

---

## §10 — CONFLICT RESOLUTION

| Conflict | Resolution |
|---|---|
| OS wants to continue but 90-day cap reached | Cap fires (D27). Closure OS handoff with F3. No extension. |
| OS believes Wiom is at fault but Recovery closed clean | OS may flag (T4) but cannot overrule Recovery's incident truth (D8 Recovery-Truth-Sovereignty). May compensate for cumulative damage (T5). |
| RS corrects AT_RISK during active case | Case vacated (D29). Actions stand. Obligations still discharge. No failure attribution. |
| Customer declares exit during RESOLVING | F4 if deterioration-linked. Obligations discharge regardless. Clean handoff to Closure OS with full D26 payload. |
| T3/T4 flag rejected by recipient OS | Rejection stands. Recipient OS owns its decision (D17). Logged for Steward audit. |
| Operator believes case needs action outside T1–T8 | Escalate to OS Owner → Steward for toolkit-extension review (D16). Or close as can't-resolve. Never improvise. |
| Automation suggests different tool than operator selects | Operator's judgment governs (D24). Automation assists, never decides. |
| D8 rate-card produces zero compensation for genuine damage | Escalate to Steward for rate-card review. Never improvise off-card amount. |

---

## §11 — METRICS & FALSIFICATION

### 11.1 Integrity Metrics (D18)

| Metric | What it measures | Anti-Goodhart |
|---|---|---|
| **Resolution-completeness rate** (primary) | % of AT_RISK cases receiving governed intervention through T1–T8 with substantive application | Paired with doctrine-violation rate (high completeness + high violations = gaming) |
| **Doctrine-violation rate** | % of audited cases with detected D1–D29 violations | Paired with audit sample size (low violations at low sample = blind, not clean) |
| **Time-to-first-meaningful-action** | Time from AT_RISK to substantive T1–T8 application per D18 | Paired with T1 substantive threshold (fast but ceremonial = gaming) |
| **Watchful-waiting documentation completeness** | % of D13 cases with all three preconditions documented + signed | — |
| **Cross-OS flag-response compliance** | % of flags receiving three-state response within SLA | — |
| **Off-toolkit-action detection** | Count of detected actions outside T1–T8 | Zero is the target |

### 11.2 Diagnostic-Only Metrics (NOT KRAs)

| Metric | Purpose | Governance |
|---|---|---|
| Caseload growth rate | D9 upstream signal | Triggers upstream root-cause review |
| Same-unresolved recurrence rate | D14 diagnostic | Triggers Steward audit of prior closures |
| Save rate / retention rate | System learning only | Engineering-only. Never leadership-visible or derivable (D21). |

### 11.3 Kill Test (D20)

**Trigger:** Multiple independent signals in steady state OR one catastrophic breach.

| # | Signal | Catastrophic alone? |
|---|---|---|
| 1 | Doctrine violations accumulating, not declining | No |
| 2 | Save-rate as de facto leadership metric | YES |
| 3 | Caseload growing on same root causes | No (diagnostic) |
| 4 | Most RESOLVING_MONITORING cases hit cap without resolution | No |
| 5 | No upstream audit feedback from `at-risk-resolution-failed` Closure emissions | No |
| 6 | Rate-card top-tier creep | YES |
| 7 | In-conversation operator improvisation pattern | YES |

**Secondary kill test:** D15 interim manual intake has not actively retired by RS OS V2 operational maturity.

**Response:** Architectural review, not parameter tuning.

---

## §12 — INVARIANTS

| Code | Name | Rule |
|---|---|---|
| INV-ARR-01 | Problem Not Decision | Every action's object is a problem (deterioration, obligation, classification, handoff), never the customer's stay/leave decision. (D1) |
| INV-ARR-02 | No Outcome KRA | Save rate, retention rate, and all outcome rates are prohibited as KRAs. (D2, D18) |
| INV-ARR-03 | Same Payout On Exit | Every T5 compensation passes: "Would the customer receive the same payout if they exited tomorrow?" (D3 P1, D8) |
| INV-ARR-04 | Medium+ Only | Sole automatic trigger is Medium+ AT_RISK from RS OS. Low-confidence = monitor-only, no intake. (D11) |
| INV-ARR-05 | No Fragile Trigger | Fragile alone or combined with any pre-AT_RISK signal never triggers intake, case file, watchlist, or "candidate" surface. (D12) |
| INV-ARR-06 | Eight Tools Only | T1–T8 exhausts the toolkit. Operator improvisation is doctrine violation regardless of intent. (D16) |
| INV-ARR-07 | Flag Not Command | Cross-OS escalation flags priority; receiving OS owns response. No queue-jumping. (D17) |
| INV-ARR-08 | Hard Caps Fire | Duration caps (CP-ARR-27, CP-ARR-10, CP-CON-10) fire automatically. No self-extension. No emergency exception. (D27) |
| INV-ARR-09 | Resolution-Not-Persuasion | Communication may resolve, clarify, or discharge. May not persuade. Structural test per D28. |
| INV-ARR-10 | Customer Invisible | Customer never told they are AT_RISK or "in resolution." Classification-revealing vocabulary prohibited. (D6) |
| INV-ARR-11 | Recovery Truth Sovereign | OS may compensate cumulative damage; may NOT reclassify incidents, dispute causality, or substitute for Recovery's truth. (D8) |
| INV-ARR-12 | Caseload Is Diagnostic | Growing caseload triggers upstream root-cause review, not downstream scaling without upstream commitment. (D9) |
| INV-ARR-13 | Failure Taxonomy Mandatory | Every `at-risk-resolution-failed` carries structured F1/F2/F3/F4/UNKNOWN sub-reason with evidence trace. (D19) |
| **INV-ARR-14** *(updated v1.3 — AMD-ARR-13 + D-P04)* | **F1 Anti-ROI + Evidence Standard** | **F1 (ROOT_CAUSE_UNFIXABLE) requires either: Path A — SQ Driver T3 investigation completed with cannot_resolve disposition (investigation ruled out fixable causes with governed confidence); OR Path B — Repeated recurrence: same root cause appears ≥ CP-ARR-F1-RECURRENCE-COUNT times within CP-ARR-F1-RECURRENCE-WINDOW days, with Recovery attempts between each recurrence and no durable resolution. Commercial-judgment grounds (cost, ARPU, infrastructure investment priority) are NEVER valid F1 evidence — categorical doctrine violation regardless of operational context. (D-P04, D19)** |
| INV-ARR-15 | Save Rate Engineering Only | Save rate never appears in any leadership-visible surface or derivable path. (D21) |
| INV-ARR-16 | Data Default Deny | Cross-team access to OS data requires Steward authorisation with explicit purpose. Default is denial. (D22) |
| INV-ARR-17 | Replay Not Summary | Audit includes evidence replay — call recordings, tool logs, actual communications. Not summary review. (D23) |
| INV-ARR-18 | Automation Assists Not Decides | Automation may present, compute, log, remind. May not author causal judgment, tool selection, or wording decisions. (D24) |
| INV-ARR-19 | Upstream Correction Closes Not Unwinds | RS correction vacates the case. Actions already taken stand. No failure attribution. (D29) |
| INV-ARR-20 | Value Differentiation Prohibited | Differentiation by revenue, ARPU, LTV, recharge size, tenure-as-value, "VIP," "priority," "key account" prohibited in any surface. (D5) |
| INV-ARR-21 | Non-Contingent Compensation | T5 compensation is non-contingent on staying, rate-card-bounded, Steward-audited. Three locks simultaneously. (D8) |
| INV-ARR-22 | Proactive Required But Bounded | Governed proactive outreach is default, not optional. But bounded by CP-ARR-29 cadence and CP-ARR-30 cap. (D4) |
| INV-ARR-23 | Watchful-Waiting Is Active | RESOLVING_MONITORING requires obligations discharged + documented decision + 30-day cap + three outcomes only. (D13) |
| INV-ARR-24 | Manual Intake Must Retire | D15 interim manual path must actively retire when RS OS achieves operational coverage and classification fidelity. Retirement is Steward action with date. (D15) |
| INV-ARR-25 | D26 Payload Immutable | Failure payload to Closure OS is structurally complete and immutable once emitted. Corrections only by OS Owner with Steward authorisation. (D26) |
| INV-ARR-26 | Doctrine Dominates Operations | When operational considerations collide with doctrine, doctrine wins by default. Burden of proof on operational claim. (Constitution-level) |
| INV-ARR-27 | No Outcome-Continuation Joins | No data join between OS case outcomes and recharge-continuation / payment tables in any leadership-accessible analytics surface, BI workbook, dashboard, or exported data set. Enforces D21 derivation prohibition at the data-infrastructure layer. |
| INV-ARR-28 *(v1.1 — AMD-RS-09)* | AT_WATCH Is Not A Trigger | RELATIONSHIP_STATE_WATCH_SIGNAL (P1) MUST NOT trigger a new at-risk resolution case, create a watchlist entry, flag a service_instance as "AT_WATCH candidate," or populate any queue that implies pending intake. AT_WATCH is an observation signal — it triggers §4.5 passive monitoring (pre-staging) only. No case. No RESOLVING. No customer contact. Consumption outside §4.5 passive-monitoring protocol = doctrine violation. |
| INV-ARR-29 *(v1.1 — AMD-RS-09)* | AT_WATCH Passive Monitoring Only | When P1 arrives for a service_instance with an existing active ARR OS case, it may be used as passive supporting context only — confirming the emotional state visible from RS OS. It does not change case substate, duration, tool selection, or initiation timeline. AT_WATCH cannot substitute for, accelerate, or shortcut any D27 initiation requirement. |
| INV-ARR-30 *(v1.2 — AMD-ARR-01)* | CASE_VACATED_BY_SERVICE_TRANSFER — No Failure Attribution | When SERVICE_TRANSFER_REQUESTED is received for this `service_instance_id`, the at-risk resolution case MUST close as CASE_VACATED_BY_SERVICE_TRANSFER. MUST NOT be recorded as at-risk-resolution-failed. MUST NOT trigger Closure OS handoff via failure path. Outstanding obligations MUST be carried to transfer context — not discharged and not forgiven. CASE_VACATED_BY_SERVICE_TRANSFER event (A5) MUST be emitted. |
| INV-ARR-31 *(v1.3 — AMD-ARR-12)* | D26 Payload Completeness | Every at-risk-resolution-failed RESOLVING_STATE_CHANGED emission MUST include all REQUIRED D26 fields per AMD-ARR-12 schema: f_code (object), obligations (array), evidence_summary (object), tool_log (array, min 1 entry), communication_reference_id, case_duration_days, case_id, emitted_at. Missing REQUIRED field = INV-ARR violation. D26 is immutable once emitted — correction via ARR_D26_CORRECTION_EMITTED event only. |
| INV-ARR-32 *(v1.3 — AMD-ARR-13)* | F1 Requires Evidence Path | F1 (ROOT_CAUSE_UNFIXABLE) classification MUST be supported by one of two evidence paths per D-P04: (a) SQ T3 investigation with cannot_resolve disposition, OR (b) recurrence pattern meeting CP-ARR-F1-RECURRENCE-COUNT + WINDOW thresholds. F1 without a documented evidence path = invalid failure classification. Commercial grounds = categorical doctrine violation (INV-ARR-14). |

---

## §13 — TRADE-OFFS

| Trade-off | Chosen side | Why |
|---|---|---|
| Saving customers vs resolving problems | Resolving problems (accept that some "saveable" customers exit) | Save optimization corrupts the OS into a CRM. (D1, D2) |
| Broad toolkit vs bounded toolkit | Bounded (8 tools, accept some cases are unsolvable) | Operator improvisation is the primary corruption vector. (D16) |
| Flexible compensation vs rate-card-bounded | Rate-card-bounded (accept some cases feel under-compensated) | Discretionary compensation becomes a save budget within months. (D8) |
| Fast scaling vs upstream-paired scaling | Upstream-paired (accept slower case throughput during root-cause fixes) | Downstream scaling without upstream correction feeds the inflow. (D9) |
| Long intervention window vs hard caps | Hard caps with Closure OS reversal fallback | Indefinite cases become de facto save holds. (D27) |
| Perfect audit vs practical operations | Replay-based audit with legal fallback for recordings | Summary-only audit enables compliant-looking notes over non-compliant actions. (D23) |
| Automation efficiency vs human judgment | Human judgment at V1 (accept slower case processing) | Automation authoring causal judgment is premature and unauditable. (D24) |

---

## §14 — STRUCTURAL ASSUMPTIONS

| Assumption | Consequence if wrong |
|---|---|
| RS OS can reliably emit Medium+ AT_RISK for genuine deterioration | D15 manual intake remains necessary longer; kill test secondary signal activates |
| Accumulated damage exceeds sum of per-incident Recovery compensation in meaningful cases | T5 compensation rarely warranted; OS intervention surface thinner than designed |
| Embedded specialists can maintain dual reporting (operational + functional) | Doctrine compliance degrades to operational convenience; D6 Embedded-Specialist violated |
| 90-day total case duration is sufficient for most resolvable deterioration | F3 cases accumulate; consider whether upstream fix timelines exceed 90 days |
| Closure OS Late-Response-Reversal (Doctrine #18) handles edge cases where resolution arrives just after cap | If reversal is friction-heavy, D27 no-self-extension creates worse customer experience than intended |
| Constitution Steward role can be occupied by Founder at V1 scale | D23 Founder-As-Steward time-bound enforces separation; if not executed, audit independence degrades |
| Operator improvisation is detectable through replay audit | If audit infrastructure is delayed, D16 is unenforceable; D23 Legal-Fallback sunset applies |
| System-level force majeure (payment rail outage, mass outage, legal hold) is architecture-level, not OS-level | D27 no-self-extension applies to individual case caps. System-wide events affecting all customers require architecture-level response (system-wide pause), not OS-level cap extensions. Customer death/hospital handled by `external-life-event` closure reason + T7. |

---

## §15 — FAILURE MODES & ROLLBACK

### 15.1 Case-Level Failure Taxonomy (D19) — f_code object structure: Primary Cause (routing) + Supporting Causes array (truth preservation). Both use F1/F2/F3/F4/UNKNOWN codes. *(v1.3: f_code object per AMD-ARR-14; F1 evidence standard per AMD-ARR-13)*

| Code | Name | Standard of Evidence | Governing Rule |
|---|---|---|---|
| **F1** *(v1.3 — AMD-ARR-13)* | **ROOT_CAUSE_UNFIXABLE** | **Root cause of deterioration is technically unaddressable within Wiom's operational authority. Per D-P04: evidence-based standard applies — technical impossibility does NOT require certainty proof. Two qualifying evidence paths (either suffices): Path A: SQ Driver T3 investigation completed + SQ disposition = cannot_resolve (investigation ruled out fixable causes with governed confidence). Path B: Repeated recurrence — same root cause appears ≥ CP-ARR-F1-RECURRENCE-COUNT times within CP-ARR-F1-RECURRENCE-WINDOW days with Recovery attempts between each recurrence and no durable resolution.** | **Anti-ROI invariant (INV-ARR-14): commercial grounds (cost, ARPU, infrastructure investment priority) are NEVER valid F1 evidence — categorical doctrine violation. (D-P04, D19)** |
| F2 | CUSTOMER_UNREACHABLE | Contact exhausted (max attempts per CP-ARR-30), no response across channels | D4 cap; D9 "last known truth" rule applies |
| F3 | DURATION_CAP_EXCEEDED | Case duration ≥ CP-ARR-10 (SPR v2.5 — 90 days) without successful resolution | D27 hard cap; no self-extension [Layer 1 correction Jun 11 2026: OS-spec local CP-ARR-02 superseded by SPR canonical CP-ARR-10] |
| F4 | EXPLICIT_CLOSURE_DETERIORATION_LINKED | Customer declared closure with explicit link to unresolved deterioration | D26; must carry closure_initiation_reason attribution |
| UNKNOWN | UNKNOWN | Failure cause cannot be determined from available evidence | Audit-only; root-cause investigation required |

All failures emit `at-risk-resolution-failed` → Closure OS via `deterioration-unresolved` with full D26 payload.

### 15.2 System-Level Failure Modes

| Failure mode | Detection | Response |
|---|---|---|
| Save-rate becomes leadership metric | D21 derivation-path audit; dashboard review | Catastrophic-alone kill signal. Immediate Steward intervention. |
| Operator improvisation pattern | D23 replay audit; complaint analysis | Catastrophic-alone kill signal. Retraining or removal. |
| Rate-card top-tier creep | D8 quarterly audit; tier-distribution analysis | Catastrophic-alone kill signal. Rate-card review. |
| Toolkit expansion without anti-corruption analysis | D16 change-control audit | Steward review; revert if analysis missing. |
| D15 manual intake not retiring | Quarterly comparison of manual vs RS-emitted intake | Secondary kill signal. Active retirement action. |
| Upstream flag SLA breaches accumulating | D17 SLA-Escalation-Audit-Event monitoring | Cross-OS Audit Forum escalation. |
| T6 used as sole initiation | D27 initiation audit | Case invalidated; re-initiate with substantive tool. |
| AT_WATCH signal used as case trigger (INV-ARR-28 violated) *(v1.1)* | Audit detects case opened without Medium+ AT_RISK classification in intake record; P1 found as intake reference | Vacate the improperly opened case (no failure attribution to customer). Root-cause: intake filter failure. Re-configure to reject P1 as case-open trigger. §4.5 passive monitoring remains permitted. Steward audit of affected cases. |
| F1 set without documented evidence path (INV-ARR-32 violated) *(v1.3)* | Audit: F1 case without T3 cannot_resolve disposition OR recurrence record meeting thresholds | Reclassify under correct F-code. Retroactive D26 correction event (ARR_D26_CORRECTION_EMITTED). Root-cause: operator applied commercial judgment. Steward investigation. |
| D26 missing REQUIRED fields on FAILED emission (INV-ARR-31 violated) *(v1.3)* | Closure OS validation of incoming D26 payload — missing required field | Immediate ARR_D26_CORRECTION_EMITTED with corrected field. Closure OS holds closure_attribution composition until corrected D26 received. |

---

## §16 — FEEDBACK LOOPS

### 16.1 Internal Feedback

| Loop | Mechanism | Cadence |
|---|---|---|
| Resolution quality → toolkit calibration | Audit sampled cases for substantive application; adjust T1–T8 thresholds | Quarterly |
| Failure-code distribution → upstream signal | F1 rate → SQ/Recovery infrastructure review; F2 rate → communication channel review | Quarterly |
| Caseload growth → D9 upstream diagnostic | Track caseload against upstream SQ/Recovery resolution rates | Monthly |
| Rate-card tier distribution → compensation calibration | Monitor tier-application patterns for creep or suppression | Quarterly |

### 16.2 Cross-OS Feedback

| Loop | Mechanism |
|---|---|
| AT_RISK → OS → ACTIVE_ENTITLED / Closure OS | RS OS emits trigger; OS authors outcome; RS reflects |
| T3 flag → SQ Driver → disposition | Flag emitted; SQ responds per D17; outcome feeds case |
| T4 flag → Recovery OS → disposition | Flag emitted; Recovery responds per D17; outcome feeds case |
| `at-risk-resolution-failed` → Closure OS → attribution | D26 payload; Closure OS composes closure_attribution |
| CASE_VACATED → RS OS audit | False-positive signal feeds RS classification quality review |
| D14 same-unresolved → Recovery/SQ audit | Prior-closure quality signal to authoring OS |

### 16.3 Audit Loops (D23)

| Layer | Scope | Cadence |
|---|---|---|
| Layer 1 — Steward | Doctrinal audit, sample-based case replay, D8/D16/D20/D21/D22 reviews | Quarterly; dynamic-escalation on kill signals |
| Layer 2 — OS Owner | Operational audit: pipeline integrity, parameter drift, consumer compliance | Monthly |
| Layer 3 — Audit Forum | Steward + Owner + consumer OS Owners | Quarterly |

---

## §17 — DEFERRED DECISIONS

### 17.1 Registry Cascade Items (ecosystem consistency — do not block this spec's lock; block registry batch update)

| Item | Status |
|---|---|
| Rename cascade across 6 interface specs (RS, Closure OS, Continuity, CM, Architecture, Routing Registry) | Resolved — v1.4 rename pass complete |
| ESR taxonomy update: add REQUEST and SYSTEM_ALERT event classes | Resolved — ESR v2.3 aligned |
| CP-ARR parameter prefix alignment in SPR | Resolved — SPR v2.5 Section 8 canonical; see §19 reconciliation note |

### 17.2 Launch Blockers (must complete before V1 ship)

| Item | Status |
|---|---|
| T5 Rate Card values and computation rule | ✅ RESOLVED — AMD-ARR-15 (D-P05): binary unusability test, daily_rate × harm_days, cap = pro-rata, authorization tiers. |
| D26 Payload Schema | ✅ RESOLVED — AMD-ARR-12: full field enumeration, minimality principle, immutability rule. |
| F1 Evidence Standard | ✅ RESOLVED — AMD-ARR-13 (D-P04): Path A (T3 cannot_resolve) + Path B (recurrence pattern). |
| f_code single vs. multi-cause | ✅ RESOLVED — AMD-ARR-14 (D-P03): primary + supporting_causes array. |
| CP-CON-10 numeric value (initiation timeout) | ⬜ OPEN — D27 | Continuity OS spec team |
| T2–T8 substantive-application thresholds | ⬜ OPEN — D18 Meaningful-Action Sub-Clause | OS Owner + Steward |
| Per-tool owner/metrics/rollback/kill-switch (T1–T8) | ⬜ OPEN — D16 Tool-Specification Sub-Clause | OS Owner + Steward |
| Per-language prohibited vocabulary lists (Hindi primary, Hinglish, regional) | ⬜ OPEN — D6 Language-Completeness Sub-Clause | OS Owner + Steward |
| Audit replay infrastructure (or approved D23 Legal-Fallback with sunset) | ⬜ OPEN — D23 Replay-Not-Summary Sub-Clause | Engineering + Legal |
| RS OS 7-category reason taxonomy (production) | ⬜ OPEN — D25 | RS OS spec team |
| Closure OS `external-life-event` closure reason | ✅ RESOLVED — Closure OS v2.0 (locked Jun 16 2026) §3a | Closure OS spec team |
| D15 retirement quantitative threshold (parameterize) | ⬜ OPEN — D15 Active-Retirement Sub-Clause | Steward |

### 17.3 Deferred to V1.5+

| Item | Why deferred |
|---|---|
| ML-assisted evidence collation | D24 permits assist; operating data needed first |
| Adjacent/structurally-related cause matching (D14 expansion) | Operating data required |
| Frequency-as-soft-value watchpoint instrumentation | G5 carry; D23 quarterly check for now |
| ARR_RESOLVING_STATE_CORRECTED event (correction for wrong state emissions) | Priority V1.1; state corrections will occur earlier than expected. D26 Correction-Event-Ownership handles payload corrections in interim. |

### 17.4 Cascade Work (post-lock)

Rename cascade across 6 interface specs: "Retention OS" → "At-Risk Resolution OS"; `RETENTION_ACTIVE` → `RESOLVING`; `RECOVERING` → `RESOLVING` (RS OS B5c). Full vocabulary cascade table in answers v1.0 §8. Parameter rename: CP-RET → CP-ARR.

---

## §18 — VERSION HISTORY

### Rename Notice

The OS formerly known as "Retention OS" is renamed to "At-Risk Resolution OS" as of May 27, 2026. The relationship-state previously placeheld as `RECOVERING` (RS OS B5c) / `RETENTION_ACTIVE` is renamed to `RESOLVING`.

**Reason:** "Retention" imports the subscription-company mental model — holding onto customers who would otherwise leave. PayG doctrine treats pause, episodic behavior, and customer-chosen exit as legitimate. The architecture's anti-corruption work is doctrinal, but the name argues against the doctrine every day.

**Conversational use:** "Retention" and "RECOVERING" / "RETENTION_ACTIVE" may appear only as historical context — never as architectural primitive.

### Version History

| Version | Date | Key Changes |
|---|---|---|
| v1.0 | May 28, 2026 | Initial §1–§19 spec. Built from At-Risk Resolution OS Scoping Questionnaire Answers v1.0 (29 doctrines, 34 sub-clauses, independently verified). 27 invariants. 7 semantic event contracts. 8-tool enumerated toolkit (T1–T8). 4-code failure taxonomy (F1–F4). 11 operating parameters (CP-ARR-01 to CP-ARR-11). 3 Constitution-level items. Consultant review: 6 fixes applied (event-class ESR note, compensation event rename, force-majeure structural assumption, T2–T8 as launch blocker, lock/launch-blocker classification, CP-RET→CP-ARR rename). Medium improvements: ARR_CASE_OPENED event added, CLEARED→RS re-evaluation clarified, INV-ARR-27 outcome-join prohibition added, correction event deferred to V1.5. **LOCKED.** |
| v1.1 | June 8, 2026 | Roll-in — Gate A GO. §4.1: four-tier entity context (AMD-EH). §2.2: AT_WATCH prohibition bullet. §6.1: P1 RELATIONSHIP_STATE_WATCH_SIGNAL passive monitoring read contract. §6.2: AT_WATCH input prohibition. §8.1: P1 read contract formalized. §12: INV-ARR-28 (AT_WATCH Is Not A Trigger), INV-ARR-29 (AT_WATCH Passive Monitoring Only) added. **LOCKED.** |
| v1.2 | June 8, 2026 | Phase 1D gap close (1D.1, 1D.2, 1D.10). §4.1: CASE_VACATED_BY_SERVICE_TRANSFER formal 4th terminal state + VACATED vs VACATED_BY_TRANSFER semantics distinction (AMD-ARR-01). §4.3: Contradiction trigger transition — RESOLVING_ACTIVE → CROSS_OS_FLAG_EMITTED → (RS corrects) CASE_VACATED (AMD-ARR-10). §5.2.1 NEW: Internal Validation Gate for T1 and T5 customer-facing actions (AMD-ARR-02). §5.3: Contradiction trigger rule — sustained healthy signals → RS OS contradiction assessment. §12: INV-ARR-30 (CASE_VACATED_BY_SERVICE_TRANSFER No Failure Attribution) added. §19: CP-ARR-CONTRADICTION-WINDOW (21 days) added. **LOCKED.** |
| v1.3 | June 11, 2026 | Phase 2 roll-in. §2.1: Item 11 — AT_WATCH passive monitoring mode (AMD-ARR-11). §3.2: D26 Payload Schema formally enumerated — f_code object, obligations array, evidence_summary, tool_log, communication_reference_id, recovery_reference_id (conditional), case_duration_days, case_id, emitted_at; D26 Minimality Principle + Immutability rule (AMD-ARR-12). §4.5 NEW: AT_WATCH Passive Monitoring Mode full section — log, pre-stage, monitor, fast-intake on AT_RISK, watch expiry handling; D11 preserved (AMD-ARR-11). §5.2 T5: Rate Card computation rule — binary unusability test (≤ CP-ARR-T5-UNUSABLE-THRESHOLD for ≥ CP-ARR-T5-UNUSABLE-DURATION), daily_rate × harm_days, cap = pro-rata, credit form, authorization tiers; D8 launch blocker resolved (AMD-ARR-15). §8.1: P1 read contract extended — dual-condition behaviour (no active case → passive monitoring; active case → supporting context only). §8.2: RESOLVING_STATE_CHANGED — f_code updated to object (primary_cause + supporting_causes array); primary_cause routing rules (F1→wiom_service_failure; F2→unknown; F3→attribution-from-evidence; F4→customer-choice+wiom; UNKNOWN→unknown); single resolving_state field (A3 ruling); CROSS_OS_FLAG_SLA_BREACH explicit contract with merged payload (A4 ruling); RESTORATIVE_COMPENSATION_DETERMINED rate_card_version field (A5 ruling). §12: INV-ARR-14 updated — F1 now requires Path A (T3 cannot_resolve) or Path B (recurrence count/window); INV-ARR-31 (D26 completeness) + INV-ARR-32 (F1 evidence path) added. §15.1: F1 row replaced with probabilistic standard (D-P04); taxonomy header updated to f_code object structure (AMD-ARR-13/14). §15.2: Two additional failure modes (INV-ARR-31 and INV-ARR-32 violations). §17.2: D8 rate-card + D26 + F1 + f_code launch blockers resolved and removed. §19: 7 new params (WATCH-FAST-INTAKE, F1-RECURRENCE-COUNT/WINDOW, T5-UNUSABLE-THRESHOLD/DURATION, T5-OPERATOR/SUPERVISOR-TIER). **LOCKED.** |
| v1.4 | June 12, 2026 | Exit→Closure rename cascade. All "Exit OS" references → "Closure OS." `exit_initiation_reason` → `closure_initiation_reason`. `exit_attribution` → `closure_attribution`. F4 code renamed `EXPLICIT_CLOSURE_DETERIORATION_LINKED`. §8.2 primary cause routing table updated with `closure_initiation_reason`. §15.1 F4 row updated. Footer version label corrected from erroneously-left "v1.3" to v1.4 — authoring gap in rename pass. **LOCKED.** |
| v2.0 | June 16, 2026 | Consolidation. v1.0 verbatim body with all v1.1–v1.4 additions inserted in place. All "*(Unchanged from v1.0)*" shorthands expanded to full text. 32 invariants (INV-ARR-01–32). Complete version history (v1.0–v2.0). §19 reconciliation note preserved. Step 4A: 2 §8.2 contracts added (CASE_VACATED_BY_SERVICE_TRANSFER A5 + ARR_D26_CORRECTION_EMITTED Event 40 — present in ESR v2.3 + RR v2.3 but absent from §8.2); total §8.2 contracts = 8. Step 4B: §6.1 reads-from updated — P6 (Recovery OS row), CLOSURE_INITIATED (Closure OS row), A4 SERVICE_TRANSFER_REQUESTED, A1 CONNECTION_CHANGED (ESR MANDATORY), A2 COMMUNICATION_DELIVERY_STATUS_UPDATED (ESR MANDATORY), A15 NPS_SCORE_RECEIVED (ESR MANDATORY CANCELLATION_INTENT only; §6.2 clarification added), W1 WORK_ORDER_CANCELLED (ESR MANDATORY), A10 IDENTITY_RESOLUTION_COMPLETED (ESR EXPECTED, CM OS row). All obligation levels per ESR v2.3. Step 4C: §19 reconciliation note updated; all §19 local param IDs annotated with SPR canonical equivalents; CP-ARR-27–36 registered in SPR v2.10 Section 8.5 for the 10 OS-spec §19 local concepts that previously had no SPR canonical ID; SPR Section 11 alias table updated with 10 new entries; CP-ARR-WATCH-FAST-INTAKE and CP-ARR-T5-UNUSABLE-THRESHOLD/DURATION/OPERATOR-TIER/SUPERVISOR-TIER rows updated to show explicit SPR canonical IDs. Step 4D: All inline body references to OS-spec local param IDs corrected to SPR canonical IDs — CP-ARR-01→CP-ARR-27 (×3: D13 substate table, T8 tool text, INV-ARR-08); CP-ARR-04/05→CP-ARR-29/CP-ARR-30 (×3: D4 doctrine table, INV-ARR-22, F2 failure table); CP-ARR-06→CP-ARR-31 (§4.5 AT_WATCH text); CP-ARR-08/09/10/11→CP-ARR-33/34/35/36 (§5.2 T3 SLA reference). SPR canonical CP-ARR-10 (90-day F3 cap) retained in body — already correct from v1.3 Layer 1 correction. Note: v1.3 was never separately archived — it is embedded in the v1.4 preamble. **Step 6 post-consolidation registry audit (Jun 16 2026 — 9 gaps resolved):** 6A: Event 36 ESR Constitution Steward MANDATORY added; Event 38 ESR Constitution Steward MANDATORY + CM OS EXPECTED added; Event A5 §8.2 case_type added + ESR transfer_request_reference + outstanding_obligations + idempotency key updated; Event 40 §8.2 schema aligned to ESR canonical structure (corrected_fields + diff objects, field renames, optional supporting_evidence_reference, idempotency update); RR CROSS_OS_FLAG_SLA_BREACH originating_os + recipient_os MANDATORY rows added. 6B: QUALITY_INVESTIGATION_COMPLETED (SQ4) named explicitly in §6.1 SQ Driver row + §8.1 formal read contract added; RR §5.1 ARR OS load table corrected (count 9→11, ARR_CASE (self) removed, A2/A4/P6/SQ4 added). 6C: Clean. **LOCKED.** |

### Cross-OS Version Dependencies

| This OS Version | Requires |
|---|---|
| ARR OS v2.0 | RS OS v1.3 (AT_RISK trigger + P1 RELATIONSHIP_STATE_WATCH_SIGNAL + RELATIONSHIP_STATE_CORRECTED v1.2 with named mandatory consumers including ARR OS; CONTRADICTION_CHECK_REQUESTED handling) |
| ARR OS v2.0 | Continuity OS v1.1 (T6 extension interface, CP-CON-10) |
| ARR OS v2.0 | Closure OS v1.3 (at-risk-resolution-failed handoff with D26 payload per AMD-ARR-12 schema; closure_initiation_reason field) |
| ARR OS v2.0 | Recovery OS v1.2 (T4 flag target; T3 investigation disposition field for F1 Path A; RECOVERY_CASE_HOLD_FLAG P6) |
| ARR OS v2.0 | CM OS v1.2 (obligation ledger; prior history; A10 identity confirmation) |
| ARR OS v2.0 | SQ Driver v1.1 (T3 flag target; T3 disposition field — cannot_resolve / can_resolve / inconclusive — for F1 Path A) |

---

## §19 — PARAMETERS & THRESHOLDS

> ⚠️ **RECONCILIATION NOTE (Jun 11 2026 — updated Jun 16 2026 Step 4C):** This table uses OS-spec functional parameter IDs assigned independently of SPR canonical IDs. CP-ARR-01 through CP-ARR-11 in this table have **completely different** content from CP-ARR-01 through CP-ARR-11 in SPR Section 8. **Engineers MUST use SPR v2.10 for canonical IDs and implementation values.** Named params (CP-ARR-WATCH-FAST-INTAKE etc.) map to SPR canonical IDs via the SPR Section 11 alias table. **CRITICAL body references:** CP-ARR-02 in this spec = 90-day F3 cap; SPR canonical = CP-ARR-10 (90 days confirmed). Body references at §4.1 and §15.1 corrected to CP-ARR-10. CP-ARR-05 in this spec = max contact attempts; SPR CP-ARR-05 = T4 SLA — different concepts. CP-ARR-CONTRADICTION-WINDOW = SPR CP-ARR-26. CP-ARR-F1-RECURRENCE-COUNT/WINDOW map to SPR CP-ARR-21/22 (TBD_V1 — SPR defers to calibration, overriding the 3/90-day values in this table). **Step 4C complete (Jun 16 2026 — SPR v2.10):** 10 new SPR canonical IDs registered (CP-ARR-27 through CP-ARR-36) for OS-spec §19 local concepts that previously had no SPR equivalent. Each §19 row below now carries its SPR canonical ID. See SPR v2.10 Section 8.5 + Section 11 alias table. See `os-spr-reconciliation-map.md` Section 2 for full mapping.

| Parameter ID | Name | V1 Default | Tunable Range | Rationale |
|---|---|---|---|---|
| CP-ARR-01 *(→ SPR: CP-ARR-27)* | Max RESOLVING_MONITORING duration | 30 days | 21–45 days | D13 watchful-waiting cap |
| CP-ARR-02 *(→ SPR: CP-ARR-10)* | Max total RESOLVING duration (F3 cap) | 90 days | 60–120 days | D27 hard cap. [Layer 1 correction Jun 11 2026: SPR canonical ID for this concept = CP-ARR-10 (SPR v2.5: 90 days). OS-spec CP-ARR-02 is a local ID only — engineers use CP-ARR-10.] |
| CP-ARR-03 *(→ SPR: CP-ARR-28)* | Same-cause recurrence matching window | 180 days | 90–270 days | D14 same-unresolved detection |
| CP-ARR-04 *(→ SPR: CP-ARR-29)* | Minimum outreach cadence | 7 days | 5–14 days | D4 Cadence-Bounded Sub-Clause |
| CP-ARR-05 *(→ SPR: CP-ARR-30)* | Maximum total outbound contact attempts | 7 per case | 5–10 | D4 cap; prevents chasing |
| CP-ARR-06 *(→ SPR: CP-ARR-31)* | Fast-engagement: operator assignment SLA (verification-window) | 30 minutes | 15–60 min | Block B3 verification-window |
| CP-ARR-07 *(→ SPR: CP-ARR-32)* | Fast-engagement: first meaningful action SLA (verification-window) | 24 hours | 12–48h | D18 + verification-window urgency |
| CP-ARR-08 *(→ SPR: CP-ARR-33)* | Cross-OS flag standard SLA: acknowledge | 24 hours | 12–48h | D17 Flag-Response-Required |
| CP-ARR-09 *(→ SPR: CP-ARR-34)* | Cross-OS flag standard SLA: disposition | 5 business days | 3–10 days | D17 disposition |
| CP-ARR-10 *(→ SPR: CP-ARR-35)* | Cross-OS flag verification-window SLA: acknowledge | 30 minutes | 15–60 min | D17 + verification-window urgency |
| CP-ARR-11 *(→ SPR: CP-ARR-36)* | Cross-OS flag verification-window SLA: disposition | 24 hours | 12–48h | D17 + verification-window |
| **CP-ARR-CONTRADICTION-WINDOW** *(v1.2 — AMD-ARR-10; SPR CP-ARR-26)* | Days of sustained healthy signals required to trigger contradiction check to RS OS | 21 days | 14–30 days | Prevents circular wait in RESOLVING_ACTIVE past evidence basis. |
| **CP-ARR-WATCH-FAST-INTAKE** *(v1.3 — AMD-ARR-11; SPR CP-ARR-20)* | Time from AT_RISK emission (post AT_WATCH pre-staging) to RESOLVING case open | 30 minutes | 15–60 min | Pre-staging complete → faster than standard CP-ARR-31 intake. |
| **CP-ARR-F1-RECURRENCE-COUNT** *(v1.3 — AMD-ARR-13; SPR CP-ARR-21 TBD_V1)* | Minimum recurrence count for F1 Path B evidence | 3 | 2–5 | Probabilistic threshold for "repeatedly investigated, same cause, no durable fix." SPR defers to calibration — TBD_V1 is canonical until calibration complete. |
| **CP-ARR-F1-RECURRENCE-WINDOW** *(v1.3 — AMD-ARR-13; SPR CP-ARR-22 TBD_V1)* | Lookback window for F1 Path B recurrence counting | 90 days | 60–120 days | Window within which recurrences must occur. SPR defers to calibration — TBD_V1 is canonical until calibration complete. |
| **CP-ARR-T5-UNUSABLE-THRESHOLD** *(v1.3 — AMD-ARR-15; SPR CP-ARR-16)* | Throughput % of plan speed below which service = effectively unusable for T5 purposes | 20% | 10–40% | Binary unusability test lower bound. |
| **CP-ARR-T5-UNUSABLE-DURATION** *(v1.3 — AMD-ARR-15; SPR CP-ARR-23)* | Minimum sustained hours below threshold to count as an unusable day | 4 hours | 2–8h | Prevents counting momentary dips as full-day unusable. |
| **CP-ARR-T5-OPERATOR-TIER** *(v1.3 — AMD-ARR-15; SPR CP-ARR-24)* | Max T5 compensation amount operator can authorise | ₹150 | ₹50–₹300 | Operator authorisation ceiling for restorative credit. |
| **CP-ARR-T5-SUPERVISOR-TIER** *(v1.3 — AMD-ARR-15; SPR CP-ARR-25)* | Max T5 compensation amount supervisor can authorise | ₹500 | ₹200–₹1000 | Supervisor authorisation ceiling. Above this → Steward. |

**External dependency:** CP-CON-10 (Continuity OS) — initiation timeout from AT_RISK emission. Numeric value pending.

**AT_WATCH parameters (AMD-RS-09):** CP-RS-16 through CP-RS-19 govern AT_WATCH signal emission thresholds. These are RS OS parameters. ARR OS does not own AT_WATCH parameters — it receives P1 as a passive consumer per §4.5.

**Parameter governance (D27):** Every parameter has a non-null V1 default. Bypass requires Steward-authorised exception with audit trail (for D27 caps: no exception path — founder ruling). Changes require Steward Layer 1 review with operating-data justification. Drift itself is a D23 audit signal — quarterly review flags parameters changed more than once per year.

---

*End of At-Risk Resolution OS v2.0 — LOCKED*
*The space between AT_RISK and EXITED has an owner. The owner acts on the problem, never on the decision.*
