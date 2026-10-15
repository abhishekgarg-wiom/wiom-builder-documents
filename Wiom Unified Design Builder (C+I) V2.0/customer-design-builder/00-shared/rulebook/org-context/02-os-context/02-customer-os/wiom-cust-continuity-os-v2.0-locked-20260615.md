# WIOM CUSTOMER SYSTEM
# CONTINUITY OS
## Version 2.0 — LOCKED

**Date:** June 15, 2026
**Locked by:** Satyam (Phase 1+2 Gate A GO — 8 Jun 2026) | Phase 2 amendments applied — 11 Jun 2026 | v2.0 consolidation — 15 Jun 2026
**Category:** Stock-Flow OS — governed stock is ACTIVE_ENTITLED service instances across funded, unfunded, and reservation continuity until RESERVATION_EXPIRED handoff
**Renamed from:** Recharge OS → Continuity OS (v1.0). Recharge is the mechanism; continuity is the governed outcome.

**v1.0 (May 18, 2026):** Initial spec. Renamed from Recharge OS. 8 doctrines, 8 postures, 15-day reservation window, RESERVATION_EXPIRED, Correct Continuity Handling Rate as governing KRA.
**v1.0.1 (May 28, 2026):** C2 RESOLVED (Scenario A — internet off, relationship alive). Rename cascade: Retention OS → At-Risk Resolution OS; RETENTION_ACTIVE/RECOVERING → RESOLVING. LOCKED.
**v1.1 (June 8, 2026):** Roll-in — Gate A GO (Satyam). §4.1: four-tier entity hierarchy + product_id (AMD-EH). §4.2: trial_entitlement_type + lifecycle_phase (AMD-CON-13). §5.2: Recovery-first dual-condition clearing (AMD-CON-03). §5.3 new: Transfer-Suspended 9th posture (AMD-CON-12). §5.4 new: Trial Framing Variant (AMD-CON-14). §5.5 new: Returning-Customer Framing Variant (AMD-CON-15). §8.1: POST_ACTIVATION_VERIFIED entry trigger (D-011); 6 new consumed events. §8.2: ACTIVATION_WATCHDOG_ALERT P7 new. INV-CON-16–20, FM-CON-10–13 added. LOCKED.
**v1.2 (June 11, 2026):** Phase 2 roll-in. §4.5 new: Entitlement Queue Arithmetic (AMD-CON-17). §5.2: Recovery-Hold sub-variant (AMD-CON-16); Autopay Posture Modifiers (AMD-CON-18). §5.3: Recovery-Hold handoff row. §5.8 new: Payment Activation Watchdog (AMD-CON-19). §8.1: P6 upgraded to MANDATORY; AUTOPAY_STATE_CONFIRMED added. §8.2: ACTIVATION_WATCHDOG_ALERT v1.1 extended. INV-CON-21–23, FM-CON-14–16 added. LOCKED.
**v1.3 (June 12, 2026):** Exit→Closure rename cascade. "Customer Exit OS" → "Customer Closure OS" throughout. LOCKED.
**v2.0 (June 15, 2026):** Consolidation pass. All v1.1–v1.3 content fully expanded (no placeholder text). §19 fully replaced with SPR v2.5 canonical 21-param structure (Step 4C complete). ESR/RR cross-check complete — 16 new §8.1 entries, 5 §8.2 fixes (Steps 4A/4B complete). All body CP-CON refs updated to SPR canonical IDs (Step 4D complete). All authoring errors fixed. LOCKED.

---

## §1 — OBJECTIVE

The Continuity OS maintains the canonical view of continuity-state for each service instance. It governs how the system relates to active customers through successive payment cycles — ensuring correct, non-coercive continuity handling regardless of what the customer chooses.

It is a canonical continuity-state system — not a recharge flow, not a churn-prevention engine, not a retention tool.

**One-line lock:** Continuity OS handles customers correctly. It does not manufacture recharges.

**Category anchors (govern every design choice):**

| Anchor | Principle |
|---|---|
| **A6 — PayG paradigm** | Recharge must feel like voluntary continuity activation, not subscription obligation maintenance. Each recharge is independent continuity reaffirmation, not maintenance obligation. |
| **A2 — Continuity reservation** | The product is continuity reservation over physical infrastructure. Non-recharge ≠ churn. Pause is legitimate. The 15-day boundary exists because of physical asset custody economics, not policy preference. |

**Business outcome metric:** Continuation rate by continuity-state cohort (reported, validates). Observe; never optimize.

**Governing OS integrity metric:** Correct Continuity Handling Rate — % of ACTIVE_ENTITLED service instances where Continuity OS applied correct posture and handoff per authoritative inputs at decision time. Computed by deterministic replay against published posture rules — not human auditor judgment.

**Kill test:** If after one cycle: false-lapse classification rate has not declined AND coercive-contact violations persist AND posture-decision log shows subscription-pressure patterns → Continuity OS has failed to operationalize PayG doctrine. Diagnose.

---

## §2 — SCOPE & BOUNDARY

### 2.1 What This OS Does

1. Maintains canonical continuity-state per service_instance_id (funded/unfunded/reservation continuity)
2. Applies one of 9 categorical postures (v1.1: Transfer-Suspended added) based on consumed signals (SQ, Recovery, Relationship-State OS overlays, payment events)
3. Governs the 15-day reservation window (T+0 acceptance → T+7 pre-verification → T+10-T+15 Continuity Verification Window → T+15 RESERVATION_EXPIRED handoff)
4. Executes handoffs: AT_RISK → At-Risk Resolution OS (signal-driven), RESERVATION_EXPIRED → Customer Closure OS (time-bounded), customer-initiated exit → Customer Closure OS (direct)
5. Emits posture-decision log with full input trace (enables deterministic replay for KRA computation)
6. Consumes SQ quality state for posture decisions (Recovery-first when Unusable, Softened when Degraded)
7. Consumes Recovery case state for posture decisions (Recovery-first when case open — AMD-CON-03 dual-condition clearing rule applies)
8. Consumes Relationship-State OS classifications for posture overlay (Fragile → Softened, CUSTOMER_PAUSED → Passive-only)
9. Emits payment-side signals to Relationship-State OS for reason classification
10. Preserves surface-state accessibility (C4) regardless of posture — customer always sees truthful state and has low-friction recharge availability
11. *(v1.1)* Tracks lifecycle_phase (TRIAL/STEADY_STATE) and applies trial-specific framing (AMD-CON-13/14)
12. *(v1.1)* Applies returning-customer framing variant on PERSON_MEMORY_AVAILABLE signal (AMD-CON-15)
13. *(v1.1)* Emits ACTIVATION_WATCHDOG_ALERT (P7) when POST_ACTIVATION_VERIFIED doesn't arrive within window after INSTALL_COMPLETED (D-011)
14. *(v1.1)* Manages Transfer-Suspended posture — posture hold during TRANSFER_IN_PROGRESS, closure/resume on A17/A18 (AMD-CON-12)
15. *(v1.2 — AMD-CON-16)* Enters Recovery-Hold sub-variant on RECOVERY_CASE_HOLD_FLAG — RESERVATION_EXPIRED suppressed for CP-REC-EXPIRY-HOLD days while Recovery case open
16. *(v1.2 — AMD-CON-17)* Manages pre-emptive recharge queue (queue-not-blend; max 1 queued entitlement V1)
17. *(v1.2 — AMD-CON-18)* Applies autopay mandate posture modifiers per AUTOPAY_STATE_CONFIRMED
18. *(v1.2 — AMD-CON-19)* Emits ACTIVATION_WATCHDOG_ALERT on RECHARGE_CONFIRMED + no POST_ACTIVATION_VERIFIED within path-specific SLA; entitlement clock starts at POST_ACTIVATION_VERIFIED (D-011 extended to recharge path)

### 2.2 What This OS Does NOT Do

- Optimize recharge rate, funded-time, ARPU, or any subscription-flavored metric
- Classify customer relationship-state (→ Relationship-State OS: AT_RISK, CUSTOMER_PAUSED, Fragile/Stable)
- Classify lapse reasons (→ Relationship-State OS: 7-category reason taxonomy, Continuity OS contributes payment-side signals only)
- Execute retention interventions (→ At-Risk Resolution OS, gated on Relationship-State OS AT_RISK classification)
- Manage service quality truth (→ SQ Driver)
- Orchestrate recovery (→ Recovery OS)
- Process refunds or exit mechanics (→ Customer Closure OS)
- Send save-attempts at customer-initiated exit — customer choice honored without persuasion
- Infer customer intent, belief, or psychological state from non-recharge
- Author per-customer propensity scores, churn predictions, or behavioral-targeting models
- Emit synthesized "continuity risk scores" or "recharge propensity scores"
- Issue or author compensation (→ Recovery OS triggers, Credit Ledger executes)
- Own the Issue Classification Layer (→ neutral infrastructure)

### 2.3 Boundary Invariants

- Non-recharge is neutral until evidence suggests otherwise. Default posture under non-recharge with no other signals = Normal (PayG-correct: continuity-aware, low-pressure, neutral)
- Relationship-state transitions (AT_RISK, CUSTOMER_PAUSED) require explicit classification by Relationship-State OS on positive deterioration evidence — never inferred from non-recharge alone
- Reservation-state transition (RESERVATION_EXPIRED at T+15) is time-bounded, anchored to physical asset custody economics — not arbitrary policy
- Customer-initiated exit goes directly to Customer Closure OS — no save-attempts, no win-back offers, no persuasion. Custody-state clarity and reversibility information required (C4); attempts to change customer's decision prohibited

**Exit communication — clarity allowed, persuasion prohibited:**

| Allowed (C4 clarity obligation) | Prohibited (persuasion/save attempt) |
|---|---|
| "Your refund of ₹X will be processed within Y days" | "Are you sure? You'll lose your connection" |
| "Device pickup scheduled for [date]. Please keep the router accessible." | "We can offer you a better plan if you stay" |
| "You can recharge anytime before pickup to continue service" | "Don't miss out — your neighbors are still connected" |
| "Your account history will be preserved if you return" | "We noticed you've been using the service — why leave now?" |

The line: information that helps the customer understand state and exercise options = required. Persuasion attempting to change the customer's decision = prohibited.
- Every posture decision is deterministic, replayable, and traceable to input signals

**Messaging discipline (cross-posture, applies to all 9 postures):**
- No guilt framing
- No urgency pressure
- No abnormalization of pause
- No negative inference from absence
- No retention framing inside Continuity OS communications

---

## §3 — CONSTITUTION / DOCTRINE

### 3.1 Customer Constitution (C1-C4) Implementation

| Constitution Rule | How This OS Implements It |
|---|---|
| C1 — Canonical Customer Truth | Continuity OS is canonical source of continuity-state per service_instance. No other OS may override continuity-state. Payment infrastructure is canonical for payment-event truth; Continuity OS is canonical for continuity-state interpretation built on top. |
| C2 — System-Owned Failure | When SQ attribution is Wiom-side, Continuity OS transitions to Recovery-first posture — no recharge pressure during Wiom-caused degradation. |
| C3 — Restorative Recovery | Continuity OS consumes compensation events from Recovery/Credit Ledger and adjusts recharge cycle per its own logic. Does NOT author or hold compensation issuance authority. |
| C4 — Clarity of State | Passive continuity accessibility (app/UI showing truthful state + recharge availability) holds REGARDLESS of Continuity OS posture. Even under Passive-only, customers see truthful state and have low-friction recharge path. |

### 3.2 Nine Named Doctrines

| # | Doctrine | Defends against |
|---|---|---|
| 1 | **A6 PayG** | Subscription pressure, churn-prevention framing, escalation on inactivity |
| 2 | **A2 Continuity Reservation** | Treating non-recharge as exit, ignoring physical asset economics |
| 3 | **Independent Reaffirmation** | Treating recharges as obligation stream rather than voluntary acts |
| 4 | **C2 Reservation-Mode Degradation** | Turning honest economic reduction into distributed coercion (see §5.7) |
| 5 | **D Reframing** | Subscription-flavored vocabulary ("lapsed customer," "churned," "dormant") |
| 6 | **E Reason Taxonomy** | Failure-loaded categorization; forced single-hypothesis attribution |
| 7 | **H Canonical Authority** | Surface-level truth overriding canonical state; payment-truth ≠ continuity-state-truth |
| 8 | **I Personalization Governance** | Silent drift from "better timing" → "behavioral targeting" → "propensity optimization" |
| 9 | *(v1.1)* **Transfer-Suspended Integrity** | Continuity OS maintaining state correctly during customer service transfer — neither prematurely closing nor ignoring the transition |

### 3.3 Four PayG-Correctness Tests

| Test | Catches |
|---|---|
| Stable non-recharge test — can the system hold "didn't recharge, fine state" without triggering escalation? | Subscription pressure |
| Reason-taxonomy neutrality — does the taxonomy include neutral non-renewal categories (completed-use, planned pause)? | Failure-loaded categorization |
| Default-under-uncertainty — no escalation / no pressure / no negative inference under ambiguity | Pressure-under-ambiguity |
| Continuity-memory test — when Recovery Debt or Fragile flag active, does posture reflect that? | Memoryless oversimplification |

---

## §4 — GOVERNED ENTITY

### 4.1 Four-Tier Entity Hierarchy *(v1.1 — AMD-EH)*

```
customer_id (person — permanent, CM OS owns)
  └── service_instance_id (contract — Continuity OS primary key)
        └── connection_id (physical delivery channel — SQ Driver monitors; Continuity OS reads via SQ emissions)
              └── netbox_id (specific hardware — telemetry source)
```

**Continuity OS role per tier:**

| Identifier | Meaning | Continuity OS Role |
|---|---|---|
| customer_id | Person identity, durable | NOT used directly; PERSON_MEMORY_AVAILABLE signal carries person context |
| **service_instance_id** | **Customer-side stock** | **PRIMARY key. All continuity-state, posture decisions, and handoffs attach to service_instance_id.** |
| connection_id | Physical delivery | Read via SQ emissions for posture decisions |
| netbox_id | Physical device | Indirectly via SQ telemetry |

**product_id (AMD-EH-05):** V1 = HOME_INTERNET. Continuity OS reads product_id for future multi-product posture calibration.

### 4.2 Continuity Attributes and Lifecycle Phase

| Attribute | Definition |
|---|---|
| Funded continuity | Positive current balance |
| Unfunded continuity | Zero current balance (still ACTIVE_ENTITLED) |
| Reservation continuity | In T+0 to T+15 window — unfunded but reservation-protected |
| Reservation continuity (no internet) | C2 RESOLVED — Scenario A. Internet off during reservation window. Connection infrastructure held. Customer retains app access, call center support, and recharge capability. Internet restarts instantly on recharge. |
| **trial_entitlement_type (v1.1)** | **TRIAL or PAID. Set at service_instance creation. Converts TRIAL → PAID on first paid recharge. Immutable after PAID conversion.** |
| **lifecycle_phase (v1.1)** | **TRIAL: from POST_ACTIVATION_VERIFIED to first paid recharge. STEADY_STATE: after first paid recharge.** |
| **QUEUED_ENTITLEMENT (v1.2 — AMD-CON-17)** | **A second recharge accepted but not yet active — queued to activate when current plan ends. Zero blending with current plan (D-005).** |

**Trial period rules (AMD-CON-13):**
- Entitlement clock starts at POST_ACTIVATION_VERIFIED (D-011), not INSTALL_COMPLETED.
- Trial period duration = CP-CON-01 (default: 7 days). Overridable in service plan configuration.
- During TRIAL: Continuity OS applies trial-specific framing (§5.4). Posture logic otherwise identical to STEADY_STATE.
- On first paid recharge: lifecycle_phase = TRIAL → STEADY_STATE. One-way transition.

### 4.3 Stock Categories

| Category | Population | Continuity OS relationship |
|---|---|---|
| Governed stock | ACTIVE_ENTITLED service instances (all attribute values) | Owns flow continuity, accountable for KRAs |
| Observed stock (narrow) | CUSTOMER_PAUSED (classified by Relationship-State OS) | Applies Passive-only posture only |
| Handoff boundary | AT_RISK (classified by Relationship-State OS) → At-Risk Resolution OS | Hand off, no override |
| Out of scope | PRE-ACTIVE, AT_RISK post-handoff, RESOLVING, EXITED, long-dormant | No role |

**Clarification:** ACTIVE_ENTITLED includes service instances in the reservation window (T+0 to T+15). The state transition to RESERVATION_EXPIRED doesn't fire until T+15. So "governed stock = ACTIVE_ENTITLED" covers funded continuity, unfunded continuity, AND reservation continuity. RESERVATION_EXPIRED is Customer Closure OS's territory — Continuity OS surfaces the T+15 trigger but does not govern the post-T+15 state.

### 4.4 V1 Fallback Behavior (when dependencies are unavailable)

| Missing input | V1 fallback | Consequence |
|---|---|---|
| No Relationship-State OS overlays | No AT_RISK / CUSTOMER_PAUSED classification available. Default Normal posture for all. No Fragile/Stable distinction. Handoffs only on RESERVATION_EXPIRED (time-bounded) or customer-initiated exit. | Lower sophistication; still doctrinally compliant. Misses cases where quality-context or fragility-context should soften posture. |
| No SQ Driver emissions | No quality suppression. Cannot trigger Recovery-first or Softened posture from quality state. | Flag dependency gap. Continuity OS may push recharge during quality degradation — worst false-positive case. Priority: SQ Driver operational. |
| No Recovery OS case state | No Recovery-first posture trigger from open cases. Cannot detect Failed Recovery Re-entry. | Flag dependency gap. Continuity OS may push recharge during active recovery — second-worst false-positive case. |
| No Relationship-State OS + No SQ + No Recovery | Payment-signal-only operation. 9 postures collapse to effectively 2: Normal (funded or early reservation) and Clarify-state-first (Verification Window). | Minimal sophistication. Doctrinally compliant but operationally crude. Every dependency gap worsens posture quality. |

**Principle:** missing dependencies produce lower-sophistication posture decisions, never subscription-pressure escalation. The system degrades toward caution (Normal/conservative), never toward pressure.

### 4.5 Entitlement Queue Arithmetic *(v1.2 — AMD-CON-17)*

**D-005 implementation rule: queue, not blend.**

When RECHARGE_CONFIRMED is received with `prior_continuity_state` = FUNDED (customer has active balance remaining):

| Action | Rule |
|---|---|
| Current plan | Continues unchanged — plan duration, daily rate, entitlement end date remain as-is |
| New recharge | Enters queue as QUEUED_ENTITLEMENT with its own: plan_id, amount, plan_duration_days, daily_rate, queued_at |
| Queue capacity | Maximum 1 queued entitlement (V1). If customer recharges again while a queued entitlement exists → second recharge flagged for ops review (ambiguous intent — do not auto-double-queue) |
| Queue activation | When current plan expires (balance = 0): QUEUED_ENTITLEMENT activates automatically. New entitlement start = old entitlement end + 1 day (no gap, no overlap). |
| Queue communication | Customer must see: "Your current plan runs until [date]. Your next plan [Plan X] will start automatically on [date+1]." Clarity obligation (C4). |

**No blending rule (D-005):** Wiom does NOT combine current + queued balance into a single extended plan. Each plan is independent. Customer paid for Plan A; they paid for Plan B. They are distinct promises.

**Queued entitlement on exit (AMD-CON-17 + AMD-EXIT-18):**
- If customer initiates closure (CLOSURE_INITIATED) while a QUEUED_ENTITLEMENT exists → the queued entitlement is a never-activated purchase → FULL REFUND (Financial Obligation class — customer money, never used).
- Auto-trigger: REFUND_TRIGGERED(type=PRO_RATA, scope=QUEUED_ENTITLEMENT).
- Current plan follows AMD-EXIT-18 pro-rata rule separately.

**§6.2 event note:** `recharge.completed` event includes `prior_continuity_state` (FUNDED / UNFUNDED / RESERVATION) — Phase 1B B3 amendment adds this field to RECHARGE_CONFIRMED in ESR. Continuity OS consumes this field to determine queue vs. immediate activation.

---

## §5 — STATES & TRANSITIONS

### 5.1 Continuity OS State Model

Continuity OS does not have a 16-state lifecycle like B2I. It governs a **posture-decision engine** over a time-phased reservation window, with handoffs at boundaries.

**Reservation window phases:**

| Phase | Time | Posture | State |
|---|---|---|---|
| Active funded | Positive balance | Normal (or overlay per SQ/Recovery/Relationship-State OS) | ACTIVE_ENTITLED |
| Acceptance | T+0 to T+7 | Normal (continuity-aware, low-pressure) | ACTIVE_ENTITLED |
| Pre-verification | T+7 to T+10 | Normal with cadence increase | ACTIVE_ENTITLED |
| **Continuity Verification Window** | T+10 to T+15 | Clarify-state-first; Grace-extension only if authorized Recovery/Credit Ledger event; Recovery-first only if SQ/Recovery evidence exists | ACTIVE_ENTITLED |
| Boundary | T+15 (no reaffirmation, no AT_RISK) | Posture dissolves; handoff | → RESERVATION_EXPIRED |
| Hardware recovery | T+15 to T+25 | Out of Continuity OS scope | RESERVATION_EXPIRED (Customer Closure OS) |

### 5.2 Nine Postures (categorical, atomic, mutually exclusive)

| Posture | Meaning | Trigger condition |
|---|---|---|
| **Normal** | Truthful availability communication + low-friction recharge path. NOT proactive persuasion, NOT "standard reminder cadence." Normal is the lightest possible touch that satisfies C4 (state clarity + accessibility), nothing more. Example: "Your plan expired. Recharge anytime: [link]." NOT: "Don't miss out! Recharge now to stay connected!" | No adverse signals; funded or early reservation window |
| **Softened** | Acknowledge issue operationally, lower pressure | SQ = Degraded; or RESTORATION_WINDOW_ACTIVE; or Fragile overlay |
| **Deferred** | Temporarily hold proactive prompts; passive availability preserved | SQ = Unusable with low confidence; or unknown (conservative). *(v1.2 — AMD-CON-19)* Also: ACTIVATION_WATCHDOG_ALERT state (customer just paid — no recharge prompts during activation investigation). |
| **Recovery-first** | Route to Recovery OS before recharge resumes | SQ = Unusable/Intermittent (Wiom-side); open Recovery case; Failed Recovery Re-entry. **Clearing rule (AMD-CON-03):** MUST satisfy BOTH conditions to clear: (1) SQ state = Healthy for ≥ 24h; AND (2) all recovery cases for this service_instance_id are closed. Neither condition alone is sufficient. *(24h = recovery clearing minimum; this param was in old §19 CP-CON-12 but was absorbed into Recovery OS governance per Architecture v2.1 — no standalone CP-CON-* ID in SPR v2.5.)* **Recovery-Hold sub-variant (AMD-CON-16 — v1.2):** when RECOVERY_CASE_HOLD_FLAG received, Recovery-first enters Recovery-Hold mode — RESERVATION_EXPIRED trigger suppressed for CP-REC-EXPIRY-HOLD days (see §5.3). |
| **Education-first** | Route to Customer Management / education layer | FAULT_DOMAIN = customer_environment |
| **Clarify-state-first** | Route to Customer Management for state-clarification | FAULT_DOMAIN = customer_behavior; or Continuity Verification Window clarification phase |
| **Passive-only** | Customer can recharge; system does not proactively push | CUSTOMER_PAUSED classification by Relationship-State OS |
| **Grace-extension** | Continuity window extended per authorized Recovery/Credit Ledger compensation event. **Authority constraint:** Grace-extension posture activates ONLY in response to authorized compensation events from Recovery OS or Credit Ledger. Continuity OS cannot independently create, extend, or authorize grace. This is a RESPONSE posture, not an ACTION posture. | Active Recovery compensation event (compensation_stage = interim or final) |
| **Transfer-Suspended** *(v1.1 — AMD-CON-12)* | Continuity posture held while TRANSFER_IN_PROGRESS. Active entitlement continues on current SI; no recharge pressure; no RESERVATION_EXPIRED clock during transfer window. | TRANSFER_IN_PROGRESS signal received. Exit: A17 TRANSFER_COMPLETED or A18 TRANSFER_CANCELLED. |

**Recovery-first clearing rule detail (AMD-CON-03):**

> Both conditions required (AND, not OR):
> 1. SQ Driver emits QUALITY_STATE_CHANGED with STATE = Healthy AND healthy_duration ≥ 24h *(recovery clearing minimum — governance absorbed into Recovery OS per Architecture v2.1; no standalone CP-CON-* in SPR v2.5)*
> 2. Recovery OS emits RECOVERY_CASE_STATE_CHANGED with workflow_state = closed for ALL open cases on this service_instance_id
>
> Rationale: clearing Recovery-first on either signal alone creates false-positive clearing. Quality could recover while a Recovery case is still processing compensation (financial obligation open). Cases could close while quality is still deteriorating (premature quality-restored declaration).

**Transfer-Suspended posture detail (AMD-CON-12):**

| Trigger | Action |
|---|---|
| TRANSFER_IN_PROGRESS detected | Enter Transfer-Suspended posture. Freeze RESERVATION_EXPIRED clock. No recharge prompts on current SI. |
| TRANSFER_COMPLETED (A17) | Close current SI continuity context. Emit CONTINUITY_STATE_CHANGED with continuity_state = TRANSFER_COMPLETED for this service_instance_id. New SI starts fresh entitlement clock from POST_ACTIVATION_VERIFIED on new SI. |
| TRANSFER_CANCELLED (A18) | Exit Transfer-Suspended. Resume prior posture (Normal or most recent applicable posture). Resume RESERVATION_EXPIRED clock from where it paused. |
| Transfer window timeout (CP-CON-20, default: 14 days) | If TRANSFER_COMPLETED or TRANSFER_CANCELLED not received within CP-CON-20 (14 days) → emit alert to Constitution Steward. Do NOT auto-exit Transfer-Suspended without a governing event. |

**Recovery-Hold sub-variant (AMD-CON-16 — v1.2):**

> When RECOVERY_CASE_HOLD_FLAG is received, Recovery-first posture enters **Recovery-Hold mode**: RESERVATION_EXPIRED trigger is suspended for CP-REC-EXPIRY-HOLD days. All other Recovery-first posture rules continue unchanged. Recovery-Hold is NOT a new posture — it is a RESERVATION_EXPIRED suppression modifier on Recovery-first.

> | Recovery-Hold trigger | Action |
> |---|---|
> | RECOVERY_CASE_HOLD_FLAG received from Recovery OS | Enter Recovery-Hold. Freeze RESERVATION_EXPIRED trigger. Continue Recovery-first posture normally (no recharge pressure). |
> | Recovery case closes during hold period | Release hold. Resume RESERVATION_EXPIRED countdown from where it was (hold days do NOT count toward T+15 window — window paused, not extended). |
> | CP-REC-EXPIRY-HOLD expires, Recovery case still open | Release hold. RESERVATION_EXPIRED fires if T+15 had elapsed. Recovery OS obligations carry per AMD-REC-06 and AMD-REC-07. |
> | Customer recharges during hold | Normal — plan active, RESERVATION_EXPIRED window resets. |

**Autopay Posture Modifiers (AMD-CON-18 — v1.2):**

Autopay mandate status modifies posture communication within the existing 9 postures. Does NOT create new postures (D-006: no new states).

| Mandate status | Posture modifier | What changes |
|---|---|---|
| `ACTIVE` | Normal posture unchanged. Communication may note "autopay active" for clarity. | No change to posture engine |
| `INACTIVE` (customer cancelled mandate) | Normal posture. Communication: inform about manual recharge path. Do NOT pressure re-enrollment. | Communication framing only — no escalation |
| `PENDING` (mandate registered, first debit not yet taken) | Normal posture + pending_payment flag active. Suppress any "recharge now" prompts for CP-CON-21 (Autopay PENDING confirmation window, default: 24h). | Suppresses recharge prompts during debit confirmation window |
| `FAILED` (mandate active, debit attempt failed) | Normal posture → Recovery-first variant IF Wiom-side failure (bank gateway). Education-first variant IF customer-side failure (insufficient funds). Inform customer clearly of failure reason. | Posture depends on failure attribution |

**Processing rule for AUTOPAY_STATE_CHANGED (AMD-CON-18):**
On receiving AUTOPAY_STATE_CHANGED → Continuity OS waits for AUTOPAY_STATE_CONFIRMED (confirmation event per Phase 1A A12) before changing posture. Draft state changes alone are not sufficient — confirmation prevents posture thrash on intermediate states.

**Continuity Verification Window anti-pressure doctrine:**

> The Verification Window (T+10 to T+15) exists to clarify state before the asset-boundary handoff at T+15. It does NOT exist to increase recharge urgency. Postures within the window are independently evidence-triggered: Clarify-state-first is the default; Grace-extension activates only if an authorized Recovery/Credit Ledger event exists; Recovery-first activates only if SQ or Recovery evidence warrants it. No posture automatically follows the previous one — each requires its own evidence basis. All postures must pass the same three-test framework as the Reservation-Mode Degradation Doctrine: honest-economics, essential-functions, non-coercive-use. If Verification Window communication increases recharge-under-pressure rate (Guardrail KRA #2), the cadence must be relaxed — the system is creating pressure, not clarifying state.

### 5.3 Handoff Transitions

| Direction | Trigger | Destination | Authority |
|---|---|---|---|
| OUT | AT_RISK classification | At-Risk Resolution OS | Relationship-State OS authors on positive deterioration evidence |
| OUT | T+15 no reaffirmation | Customer Closure OS via RESERVATION_EXPIRED | Continuity OS surfaces; Closure OS executes |
| OUT | Customer-initiated cancellation | Customer Closure OS (direct) | Customer signal — no intermediate state |
| IN | B2I handoff (POST_ACTIVATION_VERIFIED received) | Continuity entitlement clock started | CAEO enforcement layer — D-011 |
| IN | Reclassification from AT_RISK/RESOLVING | ACTIVE_ENTITLED | Relationship-State OS authors |
| IN | Late response during recall window | RESERVATION_EXPIRED → ACTIVE_ENTITLED | Customer Closure OS releases back |

**D-011 update (v1.1):** "B2I handoff (live + entitled)" trigger is formally: POST_ACTIVATION_VERIFIED (A13) received → Continuity entitlement clock starts. INSTALL_COMPLETED seeds SI registration but does NOT start the continuity clock.

**AT_RISK priority:** During Continuity Verification Window (T+10 to T+15), if Relationship-State OS classifies AT_RISK → Retention takes over BEFORE T+15 fires RESERVATION_EXPIRED. Preserves relationship-recovery option.

**AT_RISK-without-action timeout:** If AT_RISK classification overrides RESERVATION_EXPIRED but At-Risk Resolution OS does not act within CP-CON-19 (default: 96h), RESERVATION_EXPIRED fires regardless. This prevents AT_RISK from becoming an infinite deferral mechanism for asset recall.

**Reaffirmation primitive:** Any valid recharge — including a 1-day recharge — reaffirms continuity and resets the 15-day reservation window. No separate token-recharge product for MVP.

**RECOVERY_CASE_HOLD_FLAG (P6) handling — v1.2 (AMD-CON-16):**

| Trigger | Action |
|---|---|
| RECOVERY_CASE_HOLD_FLAG received from Recovery OS | Enter Recovery-Hold. RESERVATION_EXPIRED trigger SUPPRESSED — do NOT fire RESERVATION_EXPIRED while hold is active. Continue Recovery-first posture. T+15 countdown paused. |
| Recovery case closes during hold | Release hold. Resume T+15 countdown from where it stopped. If T+15 was already reached before hold → fire RESERVATION_EXPIRED now. |
| CP-REC-EXPIRY-HOLD expires, Recovery case still open | Release hold. RESERVATION_EXPIRED fires if T+15 had elapsed. Recovery obligations carry per AMD-REC-07. |
| Customer recharges during hold | Normal — plan active, RESERVATION_EXPIRED window resets. Hold remains in place for the Recovery-first posture (per AMD-CON-03 dual-condition clearing rule). |

**Guard condition:** Recovery-Hold suppresses RESERVATION_EXPIRED ONLY. It does not suppress `fraud-security`, `external-life-event`, or `b2i-failure` exits. Emergency termination pathways remain active during Recovery-Hold.

### 5.4 Trial Framing Variant *(v1.1 — AMD-CON-14)*

When lifecycle_phase = TRIAL, Continuity OS applies trial-conversion framing — not recharge-reminder framing.

**Framing rules:**

| Lifecycle phase | Communication framing | Example (correct) | Example (incorrect) |
|---|---|---|---|
| TRIAL | Trial-conversion framing. Customer is on a trial; framing acknowledges this is a trial experience. | "Your 7-day trial ends in 2 days. Continue service: [recharge link]" | "Your plan expired. Recharge now." |
| STEADY_STATE | Standard recharge-reminder framing per messaging discipline | "Your plan has ended. Recharge anytime: [link]" | "Your subscription has ended." |

**Rules:**
- Framing variant applies to ALL posture-generated communications during TRIAL lifecycle_phase.
- Trial-to-STEADY_STATE transition: first paid recharge converts. Communications immediately shift to STEADY_STATE framing on next cycle.
- Trial framing does NOT create special posture — posture logic is identical; only message content changes.
- Do NOT use "trial conversion" as a metric or KRA direction. This framing variant exists for customer orientation (C4), not conversion optimization.

### 5.5 Returning-Customer Framing Variant *(v1.1 — AMD-CON-15)*

When PERSON_MEMORY_AVAILABLE signal is received (CM OS emits on B2I re-entry booking creation for customers with person-history), Continuity OS applies returning-customer framing.

**Rules:**
- Source signal: PERSON_MEMORY_AVAILABLE (from CM OS, consumed by B2I then passed to Continuity OS context)
- Framing change ONLY: "Welcome back" vs "Welcome." State does not change. Posture does not change. Entitlement clock starts fresh on new service_instance_id.
- Valid only at service_instance creation (re-entry moment). Not applied retroactively.
- Applies when: service_instance is new + PERSON_MEMORY_AVAILABLE available for this customer_id
- Does NOT apply when: first-time customer (no person history)

### 5.6 RESERVATION_EXPIRED (new transitional state)

| Element | Locked |
|---|---|
| Doctrinal anchor | Expiration of unconfirmed continuity reservation under bounded custody economics — NOT churn classification |
| Ownership | Customer Closure OS |
| Reversibility | Customer responds during recall window (T+15 to T+25) → reverts to ACTIVE_ENTITLED |
| Terminal transition | Recovery completes with no response → EXITED with reason "non-reaffirmation" (distinct from "explicit-exit") |

### 5.7 Reservation-Mode Degradation Doctrine (LOCKED)

> Reservation-mode degradation must preserve dignity and continuity accessibility. It must not create artificial frustration pressure designed to drive recharge urgency.

**Three operational tests (at design time AND any subsequent "optimization"):**

| Test | Pass criterion |
|---|---|
| Honest-economics | Reduction in service proportional to reduction in payment. Not punitive. |
| Essential-functions | Recharge surface, support contact, state visibility remain fully accessible |
| Non-coercive-use | Customer in degraded state can still meaningfully use the product without psychological pressure to recharge |

**Prohibited as optimization targets:** recharge response rate during reservation window, annoyance/friction level, time-to-recharge during window, captive-portal display frequency, reservation-window-induced recharge rate.

**C2 product decision (RESOLVED — May 2026):** During T+0 to T+15, the customer's internet is OFF. The reservation window is an operational buffer: Wiom holds the physical connection (netbox, fiber), the customer retains app access, call center support, and recharge capability. Internet restarts instantly on recharge. No degraded service, no partial access, no "slow mode." Binary: paid = internet on, unpaid = internet off. This is Scenario A. Scenarios B (full service) and C (hybrid degraded) are rejected.

**Why Scenario A:** (1) Most PayG-honest — customer paid for days, got days, no implicit subscription through continued service. (2) No coercion risk from degraded service — Scenario C's "slow internet until you pay" is a pressure mechanism. Scenario A is clean binary. (3) No cost absorption — Scenario B means Wiom funds 15 days of free internet per lapsing customer. (4) Communication is simple and truthful: "Aapka recharge khatam ho gaya hai. Internet band hai. Recharge karein toh turant chalu ho jayega."

**Reservation window support posture:** During T+0 to T+15, support treats every call on its merits. Customer's recharge status determines internet access — it does NOT determine support quality or whether Wiom's obligations are honored. An unpaid customer with a legitimate quality complaint from their paid period gets the same investigation and compensation as anyone else. An unpaid customer who didn't know their recharge expired gets truthful clarity and help, not a sales pitch.

### 5.8 Payment Activation Watchdog *(v1.2 — AMD-CON-19)*

**Problem:** RECHARGE_CONFIRMED fires (customer paid) but activation (captive portal removal, POST_ACTIVATION_VERIFIED) does not follow within the SLA.

**Note on relationship to §8.1 existing watchdog (CP-CON-09 LIVE / CP-CON-10 PAUSED):**
- **INSTALL_COMPLETED path / P7 watchdog:** Triggered by INSTALL_COMPLETED + no POST_ACTIVATION_VERIFIED — governs new installations (B2I flow).
- **§5.8 AMD-CON-19 watchdog:** Triggered by RECHARGE_CONFIRMED + no POST_ACTIVATION_VERIFIED within path-specific SLA — governs recharge-after-expiry activations (recurring customers returning from lapse). Same alert type (P7), different trigger path.

**Watchdog rule:**

On RECHARGE_CONFIRMED received:

1. Continuity OS checks CAEO state and sets watchdog timer:
   - If CAEO_STATE = ENABLED → timer = CP-CON-14 (LIVE path SLA, default: 5 min — captive portal Wiom-controlled, should clear in seconds)
   - If CAEO_STATE = BLOCKED_BY_SUPPLY → timer = CP-CON-15 (PAUSED path SLA, default: 150 min — awaiting CSP recharge; CSP 2h SLA + 30 min processing buffer)
2. If POST_ACTIVATION_VERIFIED received within applicable SLA: watchdog clears. Entitlement clock starts at POST_ACTIVATION_VERIFIED (D-011 — see below).
3. If POST_ACTIVATION_VERIFIED NOT received within applicable SLA: Continuity OS emits `ACTIVATION_WATCHDOG_ALERT` (P7) with: service_instance_id, recharge_confirmed_at, activation_expected_by, path (LIVE | PAUSED), watchdog_fired_at.

**On ACTIVATION_WATCHDOG_ALERT:**
- Continuity OS posture: switches to Deferred (no recharge pressure — customer just paid). Entitlement clock does NOT start until POST_ACTIVATION_VERIFIED is received.
- Consumers: B2I OS (MANDATORY — investigate activation failure), CM OS (MANDATORY — customer communication: "We received your payment. Your internet will be active within [SLA]. We're on it."), Recovery OS (EXPECTED — open recovery case if SLA breach is Wiom-side)

**Escalation:**
- If no POST_ACTIVATION_VERIFIED within CP-CON-22 (2h) → escalate to Ops team (I17-I18 contract breach per D-P01).
- Refund fallback: if no activation within CP-CON-23 (24h) → auto-trigger REFUND_TRIGGERED(type=PRO_RATA, scope=FULL_RECHARGE_UNUSED) per D-P01.

**Entitlement clock rule (D-011 — extended to recharge path):**
- Entitlement clock starts at POST_ACTIVATION_VERIFIED, NOT at RECHARGE_CONFIRMED.
- If activation is delayed by 4 hours → customer gets 4 extra hours of entitlement (they paid for internet, not for waiting).
- D-011: Recharge confirmation, activation, and entitlement start are three separate truths.
- P4 (customer value must not disappear because of Wiom) applied to activation timing.

---

## §6 — FACTS, SIGNALS & DECISION INPUTS

### 6.1 What Continuity OS Operates On (NOT primitives)

Continuity OS rejects the Constraint/Intent/Belief primitive framework. It operates on:

| Input | Source | Type |
|---|---|---|
| Continuity-state attributes (balance, days_since_last_recharge, posture history, payer metadata, continuity mode, trial_entitlement_type, lifecycle_phase, transfer_status, queued_entitlement — v1.2) | Direct observation | Event truth + operational state |
| Payment-side constraint signals (failures, mandate issues) | Payment infrastructure | Event truth |
| Explicit customer-declared continuity signals (pause declaration, recharge event, late response) | Customer via capture surfaces | Event truth |
| Customer-state classifications (CUSTOMER_PAUSED, AT_RISK, Fragile/Stable/Deep Active, reason classification) | Relationship-State OS | Synthesized classification |
| Quality state (STATE, FAULT_DOMAIN, CONFIDENCE, RESTORATION_WINDOW_ACTIVE) | SQ Driver | Operational state |
| Recovery state (case state, closure readiness, Failed Recovery Re-entry, compensation, Recovery Debt) | Recovery OS | Operational state |
| **Autopay mandate state (ACTIVE/INACTIVE/PENDING/FAILED — v1.2 — AMD-CON-18)** | **CRV / Payment infrastructure** | **AUTOPAY_STATE_CONFIRMED (authoritative)** |

**The line:** observable events license bounded operational inference. Absence licenses no inference about customer state of mind.

### 6.2 Architecturally Required Event Set

- `recharge.completed` (timestamp, amount, plan, payer metadata, channel, mode active/passive, prior_continuity_state — v1.2 B3)
- `payment.attempted_failed` (failure reason)
- `payment.abandoned` (initiated but not completed)
- `auto_debit.attempted` / `auto_debit.failed`
- `posture.decision` (input signals, computed posture, rule version, trace)
- `verification.contact_sent` / `verification.response_received`
- `reservation.expired_handoff`
- `late_response.reversal`
- `customer.exit_declared`
- `customer.pause_intent_signaled` (V1: dark data; V2: structured)
- `payer.anomaly_pattern_detected`
- *(v1.1)* `trial.lifecycle_phase_changed` (TRIAL → STEADY_STATE on first paid recharge)
- *(v1.1)* `transfer.posture_suspended` / `transfer.posture_resumed` (AMD-CON-12)
- *(v1.1)* `activation.watchdog_triggered` (INSTALL_COMPLETED path)
- *(v1.2)* `activation.recharge_watchdog_triggered` (RECHARGE_CONFIRMED path — §5.8)
- *(v1.2)* `entitlement.queue_added` / `entitlement.queue_activated` (AMD-CON-17)
- *(v1.2)* `autopay.posture_modifier_applied` (AMD-CON-18)

### 6.3 Reason Taxonomy (7 categories — authored by Relationship-State OS, NOT by Continuity OS)

| Category | Definition |
|---|---|
| Service-quality-rooted | Non-renewal driven by quality experience (SQ emissions) |
| Payment-friction-rooted | Payment attempted but failed (cleanest attribution) |
| Customer-pause | Explicit pause-intent (V1: informal; V2: structured) |
| Customer-completed-use | Natural completion, not failure (requires positive evidence + negative-absence) |
| Trust-rooted | Observable integrity-break signatures (NOT psychological inference) |
| Context-shift | External life change (V1 single category; V2 decomposition planned) |
| Unknown | Insufficient evidence — honest default per Observed-Truth-Only |

Continuity OS contributes payment-side signals only. Classification is Relationship-State OS territory.

---

## §7 — PERSONALIZATION / CALIBRATION CONTRACT

### 7.1 Allowed Personalization

| Decision | Allowed? | Notes |
|---|---|---|
| Reminder timing within doctrinally-compliant cadence | Yes | Calibration per CP-COMM-* space (reminder cadence moved to Communications EC per Architecture v2.1; old CP-CON-05 ref now deprecated) |
| Reminder channel selection | Yes | Channel-effectiveness per response patterns |
| Posture-decision calibration parameters | Yes — deployment layer | Architecture defines semantics; deployment defines numbers |
| Grace-extension duration | Bounded calibration | Per Recovery interface |
| Content formatting / clarity variations | Yes | Within doctrinally-compliant messaging |

### 7.2 Personalization Governance Doctrine (LOCKED)

> Personalization exists to improve operational fit (right channel, right timing, right format) without inferring customer state, predicting customer behavior, or extracting recharges. Cohort/segment-level only; never individual-customer propensity.

| Governance component | Lock |
|---|---|
| Allowed features | Timing / channel / cadence calibration / format / clarity |
| Prohibited optimization targets | Recharge rate, response rate, funded-time, ARPU, propensity scores, churn-likelihood |
| Prohibited model types | Per-customer propensity, churn-prediction, behavioral-targeting, persuasion-effectiveness |
| Cohort vs individual | Cohort/segment allowed; per-customer propensity prohibited |
| Required explainability | Every personalization decision traceable to features + rule. Black-box prohibited. |
| Required audit | Constitution Steward + Architecture review at design + periodic drift detection |

**Anti-propensity-model test:** (a) Does it improve clarity or extract recharges? (b) Differential treatment based on identity/tier or operationally? (c) Consumes explicit signals or synthesizes? (d) Cohort or individual propensity? (e) Traceable + auditable?

---

## §8 — INTERFACE CONTRACT

### 8.1 Reads-From

| Source | Signal / Event | Continuity OS Use |
|---|---|---|
| SQ Driver | QUALITY_STATE_CHANGED | Posture decision: Recovery-first (Unusable), Softened (Degraded), Deferred (Unknown) |
| Recovery OS | RECOVERY_CASE_STATE_CHANGED | Recovery-first posture while case open; AMD-CON-03 clearing when ALL cases closed |
| Recovery OS | FAILED_RECOVERY_REENTRY_DETECTED | Heavy Recovery-first posture with escalation sensitivity |
| Recovery OS | RECOVERY_COMPENSATION_DETERMINED | Adjust recharge cycle per own logic (interim vs final per compensation_stage) |
| Recovery OS | **RECOVERY_CASE_HOLD_FLAG (P6)** | ***(v1.2 — AMD-CON-16)* MANDATORY. Enters Recovery-Hold sub-variant: RESERVATION_EXPIRED trigger suppressed for CP-REC-EXPIRY-HOLD days. (v1.1 treatment was INFORMATIONAL — upgraded in v1.2.)** |
| Recovery OS | RECOVERY_COMMUNICATION_OBLIGATION | MANDATORY. Record communication dispatched to customer. Continuity OS maintains communication state. |
| Relationship-State OS | AT_RISK classification (via RELATIONSHIP_STATE_CHANGED) | Handoff to At-Risk Resolution OS |
| Relationship-State OS | CUSTOMER_PAUSED classification (via RELATIONSHIP_STATE_CHANGED) | Passive-only posture |
| Relationship-State OS | Fragile/Stable/Deep Active overlays (via RELATIONSHIP_STATE_CHANGED) | Posture modulation (Fragile → Softened) |
| Relationship-State OS | AT_WATCH signal — RELATIONSHIP_STATE_WATCH_SIGNAL (P1) | *(v1.1)* INFORMATIONAL. No posture change from AT_WATCH alone. Context-only. |
| Relationship-State OS | REASON_CLASSIFICATION_EMITTED | MANDATORY. Update reason context. Continuity OS holds reason classification for posture modulation and audit trace. |
| ARR OS | ARR_CASE_OPENED | MANDATORY. Enter ARR-active context. Note active ARR case — do not alter posture independently while case is open. |
| ARR OS | RESOLVING_STATE_CHANGED | MANDATORY. Update posture if RESOLVED (restore normal posture) or FAILED (handoff to Closure OS path). |
| ARR OS | RESERVATION_EXTENSION_REQUESTED | MANDATORY. Evaluate and apply reservation window extension per CP-ARR-07. Extension granted → pause RESERVATION_EXPIRED clock. |
| B2I OS | INSTALL_COMPLETED | *(v1.1)* Seeds SI registration. **Does NOT start continuity clock.** |
| B2I OS | WORK_ORDER_CANCELLED (W1) | MANDATORY. Remove SI from watchdog pool immediately. No entitlement state was established — cancel any pre-activation watchdog. |
| CM OS | SERVICE_TRANSFER_REQUESTED (A4) | MANDATORY. Suppress RESERVATION_WINDOW_OPENED while TRANSFER_IN_PROGRESS flag is active. CM OS sets the flag; Continuity OS must gate reservation expiry triggers accordingly while flag is set. |
| Closure OS | CLOSURE_INITIATED | MANDATORY. Evaluate TRANSFER_IN_PROGRESS flag; suppress RESERVATION_EXPIRED if flag set (A4 — AMD-CON-12). |
| Closure OS | LATE_RESPONSE_REVERSAL | MANDATORY. Customer responded during recall window. Revert continuity state to ACTIVE_ENTITLED. Restart continuity clock. |
| Closure OS | RECALL_CANCELLED | MANDATORY. Device recall cancelled. Restart continuity clock; restore entitlement posture. Resume RESERVATION_EXPIRED clock if applicable (AMD-CON-12: Transfer-Suspended resume). |
| **CAEO enforcement layer** | **POST_ACTIVATION_VERIFIED (A13)** | **MANDATORY. Starts entitlement clock from verified_at. Canonical continuity start edge (D-011). Two paths: (1) new installation (INSTALL_COMPLETED path — watchdog window per SPR); (2) recharge-after-expiry (RECHARGE_CONFIRMED path — §5.8 AMD-CON-19 watchdog). Both paths: entitlement clock starts at POST_ACTIVATION_VERIFIED only.** |
| **CAEO enforcement layer** | **ENTITLEMENT_EXTENSION_APPLIED (I1)** | **MANDATORY. PAUSED path only. Update canonical entitlement end-date by extension_duration (= POST_ACTIVATION_VERIFIED timestamp − RECHARGE_CONFIRMED timestamp). Single canonical entitlement record per C1 — no other system holds independent end-date copy. Per I17-I18 Contract v2.0 §6.** |
| CM OS | PERSON_MEMORY_AVAILABLE (A9) | *(v1.1 — AMD-CON-15)* MANDATORY at re-entry. Activates returning-customer framing variant. State and posture unchanged. |
| CM OS | **IDENTITY_RESOLUTION_COMPLETED (A10)** | ***(v1.1 — AMD-CM-16)* MANDATORY. SLA: 30 min. Update service_instance identity context. DEVICE_REPLACED is NOT identity change.** |
| CM OS | CUSTOMER_REENTRY_INITIATED (A8) | MANDATORY. Returning customer OTP-verified. Apply RETURNING_CUSTOMER_ACTIVATION posture. Activates returning-customer framing variant (AMD-CON-15 — framing only, state fresh on new SI). |
| CL OS | **TRANSFER_COMPLETED (A17)** | ***(v1.1 — AMD-CON-12)* MANDATORY. Exit Transfer-Suspended posture. Close current SI continuity context. Emit CONTINUITY_STATE_CHANGED with continuity_state = TRANSFER_COMPLETED.** |
| CL OS | **TRANSFER_CANCELLED (A18)** | ***(v1.1 — AMD-CON-12)* MANDATORY. Exit Transfer-Suspended posture. Resume prior posture. Resume RESERVATION_EXPIRED clock.** |
| CL OS | CONNECTION_CHANGED (A1) | INFORMATIONAL. Context update — no state reset. Continuity state carries to new connection_id. |
| Credit Ledger | PLAN_EXTENDED | *(v1.1)* MANDATORY. Plan extension granted — update continuity cycle end date. Emit CONTINUITY_STATE_CHANGED reflecting extended cycle. **⚠️ ESR gap: PLAN_EXTENDED has no formal ESR v2.3 event registration (tentative A11a label in v1.1 was reassigned to DUPLICATE_PAYMENT_SUSPECTED in Phase 1A). ESR registration needed — Step 4A finding.** |
| **CRV / Payment infrastructure** | **RECHARGE_CONFIRMED (23b)** | **MANDATORY. *(v1.2 — AMD-CON-19)* Update posture. Start watchdog timer (§5.8). D-011: do NOT start entitlement clock — wait for POST_ACTIVATION_VERIFIED. Reads payment_source to detect DUPLICATE_PAYMENT_SUSPECTED logic. Reads prior_continuity_state to determine LIVE vs PAUSED watchdog path.** |
| **CRV / Payment infrastructure** | **AUTOPAY_STATE_CHANGED (A12a)** | ***(v1.2 — AMD-CON-18)* MANDATORY. Place hold on next autopay cycle. Do NOT execute until AUTOPAY_STATE_CONFIRMED (A12b) received.** |
| **CRV / Payment infrastructure** | **AUTOPAY_STATE_CONFIRMED (A12b)** | ***(v1.2 — AMD-CON-18)* MANDATORY (confirmation required — draft AUTOPAY_STATE_CHANGED alone insufficient). Release cycle hold; apply autopay posture modifier per §5.2 Autopay Posture Modifiers.** |
| Payment OS | DUPLICATE_PAYMENT_CONFIRMED (A11b) | MANDATORY. Verify entitlement state is not double-extended. Correct via single credit reversal if needed (D-P10). |
| Payment infrastructure | Payment events (failed, abandoned, mandate state changes) | Core continuity-state inputs. Note: RECHARGE_CONFIRMED is now explicit above. |

### 8.2 Writes-To (Semantic Event Contracts)

**CONTINUITY_POSTURE_DECIDED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Continuity OS |
| Semantic guarantee | Continuity OS has computed a posture decision for this service instance based on all available input signals at decision time. The posture is deterministic — same inputs always produce same posture under same rule version. This is the audit-grade record enabling Correct Continuity Handling Rate computation. |
| Idempotency key | service_instance_id + posture + rule_version + decided_at |
| Version | 1.1 (B9: Transfer-Suspended as 9th posture; lifecycle_phase added to input_signal_snapshot) |
| Required payload | service_instance_id, posture (9 values in v1.1+), rule_version, input_signal_snapshot (SQ state, Recovery state, Relationship-State OS classification, payment state, reservation_window_phase, lifecycle_phase — v1.1), decided_at |
| reservation_window_phase enum | `ACCEPTANCE` — T+0 to T+7 (low-pressure phase); `PRE_VERIFICATION` — T+7 to T+10 (cadence increase); `CONTINUITY_VERIFICATION_WINDOW` — T+10 to T+15 (highest urgency; AT_RISK priority applies per INV-CON-14); `NOT_IN_WINDOW` — customer not in a reservation window (funded / ACTIVE_ENTITLED steady-state). Phase boundaries defined in §2 Reservation window phases table. |
| Consumer list | Constitution Steward (audit), Analytics (KRA computation), Support tools (visibility) |

**CONTINUITY_STATE_CHANGED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Continuity OS |
| Semantic guarantee | The canonical continuity-state for this service instance has changed (funded → unfunded, unfunded → funded, active → reservation_expired_handoff, reservation_expired → active via late response, continuity_state = TRANSFER_COMPLETED on service transfer). This is continuity-state truth, not payment-event truth (payment infrastructure owns that). |
| Idempotency key | service_instance_id + continuity_state + changed_at |
| Version | 1.1 |
| Required payload | service_instance_id, continuity_state, trigger_event, changed_at |
| Optional payload | lifecycle_phase (TRIAL / STEADY_STATE — v1.1), transfer_context (present when trigger = TRANSFER_COMPLETED/CANCELLED) |
| Consumer list | Relationship-State OS (classification input), Customer Closure OS (RESERVATION_EXPIRED handoff), Support tools, Customer app (C4 surface), Analytics, B2I OS (INFORMATIONAL — re-entry context; v1.1), **SQ Driver (MANDATORY — when new_state = RESERVATION_WINDOW: HALT Quality Truth per SQ EC v1.0 §3 row 6; when new_state = FUNDED from RESERVATION_WINDOW: transition to SUPPRESSED pending POST_ACTIVATION_VERIFIED; SQ EC §4 cross-check Jun 11 2026)**, CM OS (INFORMATIONAL — store continuity state change in person-level history; observational only — CM OS does not act on state transitions per CM OS v2.0 §6.1), Recovery OS (MANDATORY — when new_state = RESERVATION_EXPIRED and SI has open recovery case: emit RECOVERY_CASE_HOLD_FLAG(plan_expiry_hold) to Continuity OS; set hold_reason = plan_expiry_hold; continue case work per Recovery OS v2.0 §8.1 + §5.7 (AMD-REC-07) — **Jun 16 2026: Step 6A consumer list gap**) |

**PAYER_ANOMALY_DETECTED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Continuity OS |
| Semantic guarantee | Payment-data patterns suggest the original household may no longer be the service beneficiary (payer-source shifts, channel mix changes, sustained external-only funding). This is an observation, never a posture trigger. Flows to Customer Management / Relationship-State OS for integrity assessment. |
| Required payload | service_instance_id, anomaly_type, evidence_summary, detected_at |
| anomaly_type enum | `PAYER_SOURCE_SHIFT` — payment source has shifted from original household payer to a different source; `CHANNEL_MIX_CHANGE` — funding channel composition has changed materially (e.g. from autopay/digital to external/cash-dominant); `EXTERNAL_FUNDING_SUSTAINED` — sustained pattern of external-only funding with no household-consistent payment signal. Derived from §8.2 semantic guarantee. |
| Consumer list | Customer Management OS (identity integrity), Relationship-State OS (classification input) |

**ACTIVATION_WATCHDOG_ALERT (P7)** *(v1.1: new event; v1.2: trigger extended to RECHARGE_CONFIRMED path per AMD-CON-19)*

| Field | Value |
|---|---|
| Event class | SYSTEM_ALERT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Continuity OS |
| Semantic guarantee | POST_ACTIVATION_VERIFIED has not been received within the applicable SLA after either (a) INSTALL_COMPLETED (new installation path) or (b) RECHARGE_CONFIRMED (recharge-after-expiry path — AMD-CON-19). The customer's activation may have failed. Requires investigation. |
| Idempotency key | service_instance_id + trigger_type (INSTALL / RECHARGE) + watchdog_triggered_at |
| Version | 1.1 |
| Required payload | service_instance_id, trigger_type (INSTALL / RECHARGE), trigger_event_at (install_completed_at or recharge_confirmed_at), watchdog_triggered_at, elapsed_since_trigger, path (LIVE / PAUSED — for RECHARGE trigger type) |
| Consumer list | B2I OS (MANDATORY — investigate activation failure), CM OS (MANDATORY — customer communication per AMD-CON-19), Recovery OS (EXPECTED — activation-failure recovery case), Analytics |

**TRIAL_WINDOW_EXPIRED_WITHOUT_RECHARGE (A7)** *(v1.1 — AMD-CON-14: Trial Framing)*

| Field | Value |
|---|---|
| Event class | SYSTEM_ALERT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Continuity OS (when lifecycle_phase = TRIAL and trial window elapses with recharge_count = 0) |
| Semantic guarantee | Trial service instance has reached end of trial window without any recharge. Non-conversion event. Must not be treated as established-customer lapse — distinct lower evidence weight applies (B4). Fires before CLOSURE_INITIATED. |
| Idempotency key | service_instance_id + trial_expired_at |
| Required payload | customer_id, service_instance_id, install_completed_at, trial_window_days (= CP-CON-01 value, default: 7 days), trial_expired_at, recharge_count (= 0), last_active_at |
| Consumer list | RS OS (MANDATORY — trial non-conversion ≠ established-customer exit; distinct lower evidence weight per CP-RS-13), CM OS (MANDATORY — record trial non-conversion in person history; flag TRIAL_NON_CONVERTED for win-back eligibility), Analytics |

**DUPLICATE_PAYMENT_SUSPECTED (A11a)** *(v1.2 — AMD-CON-17: Entitlement Queue / D-005)*

| Field | Value |
|---|---|
| Event class | SYSTEM_ALERT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Continuity OS (on overlapping plan periods from two RECHARGE_CONFIRMEDs where payment_source is not distinguishable as queued plan) |
| Semantic guarantee | Continuity OS suspects (but cannot confirm) financial duplication. Payment OS must confirm or deny before any refund. Do NOT notify customer until DUPLICATE_PAYMENT_CONFIRMED (A11b) fires. Queued plan purchase (D-005) must NOT trigger this — Continuity must check prior_continuity_state before emitting. |
| Idempotency key | first_payment_ref + second_payment_ref (order-independent pair) |
| Required payload | customer_id, service_instance_id, first_payment_ref, first_payment_timestamp, second_payment_ref, second_payment_timestamp, overlap_period_start, overlap_period_end, suspected_refund_amount, detection_basis |
| Consumer list | Payment OS (MANDATORY — validate: genuine duplicate or queued plan? If genuine → emit A11b. If not → log denial; no refund. Do NOT notify customer yet.) |

### 8.3 Write-Back Prohibition

Continuity OS never writes to:
- SQ Driver (never influences quality truth)
- Recovery OS (never triggers recovery cases or compensation)
- Relationship-State OS (emits signals; never authors classification)
- At-Risk Resolution OS (hands off; never orchestrates retention intervention)
- Credit Ledger (never issues compensation — consumes compensation events only)

---

## §9 — REQUIRED OUTPUTS & DEPENDENCIES

### 9.1 Required Outputs

| # | Output |
|---|---|
| 1 | Canonical continuity-state per service_instance_id |
| 2 | Posture-decision log with full input trace (audit-grade) |
| 3 | Deterministic posture-decision rules (published, versioned, replayable) |
| 4 | 15-day reservation window management with RESERVATION_EXPIRED handoff |
| 5 | Surface-state accessibility (C4) regardless of posture |
| 6 | Payment-side signals to Relationship-State OS for reason classification |
| 7 | Payer-anomaly signals to Customer Management |
| 8 | *(v1.1)* ACTIVATION_WATCHDOG_ALERT (P7) when POST_ACTIVATION_VERIFIED is late (D-011 enforcement — INSTALL path) |
| 9 | *(v1.1)* Transfer-Suspended posture management — continuity integrity during service transfer |
| 10 | *(v1.2 — AMD-CON-16)* Recovery-Hold RESERVATION_EXPIRED suppression — posture hold with pause evidence |
| 11 | *(v1.2 — AMD-CON-17)* Entitlement queue state management — queue vs. immediate activation determination; customer-visible queue state (C4) |
| 12 | *(v1.2 — AMD-CON-18)* Autopay posture modifier decisions — logged with AUTOPAY_STATE_CONFIRMED reference |
| 13 | *(v1.2 — AMD-CON-19)* ACTIVATION_WATCHDOG_ALERT (P7) on RECHARGE_CONFIRMED path with path classification (LIVE/PAUSED) |
| 14 | *(v1.1 — AMD-CON-14)* TRIAL_WINDOW_EXPIRED_WITHOUT_RECHARGE (A7) when trial window elapses without recharge — distinct non-conversion signal (not established-customer lapse) |
| 15 | *(v1.2 — AMD-CON-17)* DUPLICATE_PAYMENT_SUSPECTED (A11a) when overlapping plan periods detected and not distinguishable as D-005 queue — two-step Payment OS validation required before any refund |

### 9.2 Required Dependencies

| # | Dependency | Owned by |
|---|---|---|
| 1 | SQ Driver v1.3 canonical emission | SQ Driver — quality state for posture decisions |
| 2 | Recovery OS v1.3 (case state + RECOVERY_CASE_HOLD_FLAG) | Recovery OS — P6 MANDATORY; AMD-CON-03 dual-condition clearing; AMD-CON-16 Recovery-Hold |
| 3 | Relationship-State OS v1.4 classifications + overlays | Relationship-State OS — AT_RISK, CUSTOMER_PAUSED, Fragile/Stable |
| 4 | Payment infrastructure | Payment events (recharge, failures, mandates); AUTOPAY_STATE_CONFIRMED via CRV (v1.2) |
| 5 | Customer Closure OS v1.3 | RESERVATION_EXPIRED handling, late-response reversal, queued entitlement refund on exit |
| 6 | Communications layer | Delivers posture-appropriate messages |
| 7 | *(v1.1)* CAEO enforcement layer | POST_ACTIVATION_VERIFIED emission — start edge dependency (v1.2: both INSTALL and RECHARGE paths) |
| 8 | *(v1.1)* CM OS v1.3 | PERSON_MEMORY_AVAILABLE (A9 — AMD-CON-15) + IDENTITY_RESOLUTION_COMPLETED (A10 — AMD-CM-16) |
| 9 | *(v1.1)* CL OS | TRANSFER_COMPLETED (A17) + TRANSFER_CANCELLED (A18) — AMD-CON-12 |
| 10 | *(v1.1)* Credit Ledger | PLAN_EXTENDED (A11a) for cycle extension |
| 11 | *(v1.2)* CRV — Customer Recharge Vault | AUTOPAY_STATE_CONFIRMED — AMD-CON-18 |

---

## §10 — CONFLICT RESOLUTION

### 10.1 Payment-Truth vs Continuity-State-Truth

| Scenario | Payment truth | Continuity-state truth |
|---|---|---|
| Payment succeeded, Continuity OS event-consumption failed | Success | Stale until reconciliation |
| Auto-debit fired but mandate revoked | Failed | Holds prior state |
| UPI payment to wrong account | Success (wrong account) | No update |

Customer-facing "is my service active?" resolves to Continuity OS. "Did my UPI go through?" resolves to payment infrastructure.

### 10.2 Classification Conflicts

Continuity OS does NOT resolve classification conflicts. If Relationship-State OS classifies AT_RISK but service_instance appears healthy from payment perspective → Relationship-State OS's classification wins for handoff decisions. Continuity OS hands off per classification; it does not second-guess.

---

## §11 — METRICS & FALSIFICATION

### 11.1 Metric Architecture

| Category | Metric | Role |
|---|---|---|
| Business outcome (reported) | Continuation rate by continuity-state cohort | Observe; never optimize as KRA |
| **OS integrity (governing)** | **Correct Continuity Handling Rate** — % of ACTIVE_ENTITLED where correct posture + handoff applied per authoritative inputs at decision time. Computed by deterministic replay. | Governs OS health |

### 11.2 Six Guardrail KRAs

| # | Guardrail | Catches |
|---|---|---|
| 1 | Coercive-contact violation rate | Bad content — urgency, guilt, abnormalization |
| 2 | Recharge-under-pressure rate | Bad timing — recharges concentrated in last 48h of T+15, suggesting cadence-induced pressure |
| 3 | False-lapse contribution rate (shared with Relationship-State OS) | Aggressive posture contributing to misclassification |
| 4 | Recovery/SQ suppression miss rate | Recharge push during quality degradation or open Recovery case |
| 5 | Customer-initiated exit save-attempt violation rate | Save calls, win-back offers, persuasion at exit boundary |
| 6 | Surface-state availability rate | C4 — app/UI correctly showing state regardless of posture |

### 11.3 Prohibited as KRA (explicit)

- Timely recharge rate (any variant — R7, R15, R30)
- Active-funded base growth
- Lapse rate reduction
- First recharge conversion rate
- Recharge frequency increase
- Revenue per funded service instance / ARPU
- Any KRA whose direction-of-improvement is "more recharge"
- Any KRA whose denominator is "currently-funded base"
- Optimization for time-in-funded-state (days-funded, cycles-per-customer, consumption-time)

### 11.4 Architecture Falsification

| Failure mode | Signature |
|---|---|
| Subscription thinking returned | KRAs added that optimize recharge outcome; "lapsed customer" language in dashboards |
| Posture pressure despite doctrine | Recharge-under-pressure rate high; timing suggests cadence-induced urgency |
| Relationship-State OS dependency gap | Relationship-State OS not classifying → Continuity OS makes crude decisions on payment signals alone |
| Surface-state inaccessible | Customer can't see state or access recharge during non-Normal posture |
| C2 reservation window communication became coercive | Reservation-window communications fail non-coercive-use tests — pressuring recharge instead of stating truth |

---

## §12 — INVARIANTS

| Code | Name | Rule |
|---|---|---|
| INV-CON-01 | PayG Default | Non-recharge is neutral until evidence suggests otherwise. Default posture = Normal. No escalation on non-recharge alone. |
| INV-CON-02 | No Relationship-State on Time Alone | No time threshold may classify a customer as AT_RISK, CUSTOMER_PAUSED, or EXITED. Classification requires signal from Relationship-State OS or explicit customer action. |
| INV-CON-03 | Reservation Boundary Is Custody-Anchored | T+15 boundary exists because of physical asset economics, not policy preference. Any change requires economic justification, not just operational preference. |
| INV-CON-04 | No Save Attempts at Exit | Customer-initiated exit → direct to Customer Closure OS. No save calls, no win-back offers, no persuasion. Custody-state clarity and reversibility info required (C4); attempts to change customer's decision prohibited. |
| INV-CON-05 | Deterministic Posture | Every posture decision is deterministic, replayable, and traceable to input signals + rule version. Same inputs always produce same posture under same rules. |
| INV-CON-06 | Surface-State Always Accessible | Customer-facing surface (app/UI) correctly shows state and recharge accessibility regardless of posture, including Passive-only. C4 obligation, not Continuity OS decision. |
| INV-CON-07 | No Intent Inference from Absence | "Didn't recharge" → no inference about customer wanting to leave, forgetting, or being unhappy. Observable events license operational inference; absence licenses nothing. |
| INV-CON-08 | Independent Reaffirmation | Every recharge is independent voluntary act. 1-day recharge reaffirms continuity identically to 28-day recharge. System treats recharges as series of voluntary reaffirmations, not obligation stream. |
| INV-CON-09 | No Compensation Authority | Continuity OS does NOT author or hold compensation issuance authority. It consumes and reacts to compensation events from Recovery/Credit Ledger. |
| INV-CON-10 | Personalization Governance | No per-customer propensity models, churn predictions, or behavioral-targeting. Cohort/segment-level calibration only. Every personalization traceable + auditable. |
| INV-CON-11 | Messaging Discipline | No guilt framing, urgency pressure, abnormalization of pause, negative inference from absence, or retention framing — across all 9 postures. |
| INV-CON-12 | Reservation-Mode Degradation Doctrine | Any degradation mechanism during reservation window must pass honest-economics, essential-functions, and non-coercive-use tests. Failing any = coercive. |
| INV-CON-13 | No Lapse-as-Classification | "Lapse" is an event term (cycle expired without reaffirmation). "Lapsed customer" as a classification is prohibited. |
| INV-CON-14 | AT_RISK Priority Over RESERVATION_EXPIRED | During Continuity Verification Window, if Relationship-State OS classifies AT_RISK → Retention takes over before T+15 fires. Relationship-recovery > asset-recovery. |
| INV-CON-15 | Category-Economics Separation | Business indicators (recharge frequency, ARPU, funded base growth) inform category-level decisions by founder/exec. They NEVER appear as Continuity OS Owner's KRAs. |
| INV-CON-16 | Entitlement Clock at POST_ACTIVATION_VERIFIED | Continuity OS must NOT start the entitlement clock before POST_ACTIVATION_VERIFIED is received. INSTALL_COMPLETED seeds registration only. Violation = customer in ACTIVE_ENTITLED without confirmed entitlement. (D-011, v1.1) |
| INV-CON-17 | Recovery-First Dual-Condition Clearing | Recovery-first posture clears ONLY when BOTH SQ-Healthy ≥ 24h AND all recovery cases closed. Single-condition clearing is prohibited. *(24h = recovery clearing minimum; param absorbed into Recovery OS governance per Architecture v2.1 — no standalone CP-CON-* in SPR v2.5.)* (AMD-CON-03, v1.1) |
| INV-CON-18 | Transfer-Suspended No-Lapse | RESERVATION_EXPIRED clock is FROZEN during Transfer-Suspended posture. The customer must not be handed off to Customer Closure OS because of elapsed time while a service transfer is in progress. (AMD-CON-12, v1.1) |
| INV-CON-19 | Trial Framing, Not Trial Conversion Optimization | lifecycle_phase = TRIAL triggers framing changes only. Continuity OS must NOT optimize for trial conversion rate. "Convert trial customers" is a prohibited direction for Continuity OS KRAs. (AMD-CON-13/14, v1.1) |
| INV-CON-20 | Returning-Customer Framing Scope | PERSON_MEMORY_AVAILABLE triggers framing variant on welcome communication only. It does NOT affect: posture, continuity-state, entitlement clock, handoff logic, or posture history. State on new SI is always fresh. (AMD-CON-15, v1.1) |
| INV-CON-21 | Recovery-Hold Suppresses RESERVATION_EXPIRED | When RECOVERY_CASE_HOLD_FLAG is received and Recovery-Hold is active, RESERVATION_EXPIRED MUST NOT fire. T+15 countdown is paused. CLOSURE_FINAL cannot be reached via RESERVATION_EXPIRED path during Recovery-Hold. Violation = customer wrongly routed to Customer Closure OS while quality complaint is being actively processed. (AMD-CON-16, v1.2) |
| INV-CON-22 | Queue-Not-Blend | When RECHARGE_CONFIRMED is received with prior_continuity_state = FUNDED, the new recharge MUST be placed in queue — it MUST NOT extend the current plan or blend entitlements. Blending = D-005 violation. QUEUED_ENTITLEMENT activates only when current plan expires (balance = 0). (AMD-CON-17, v1.2) |
| INV-CON-23 | Recharge-Path Entitlement Clock at POST_ACTIVATION_VERIFIED | On RECHARGE_CONFIRMED, entitlement clock MUST NOT start until POST_ACTIVATION_VERIFIED is received. If activation is delayed, the customer receives additional entitlement time (delay hours added to entitlement start edge — P4). Entitlement clock advancement from RECHARGE_CONFIRMED = D-011 violation on the recharge path. (AMD-CON-19, v1.2) |

---

## §13 — TRADE-OFFS

| Code | Trade-Off | Chosen | Why Acceptable |
|---|---|---|---|
| TRD-CON-01 | Doctrine compliance as primary KRA vs conversion as primary | Doctrine compliance (Correct Continuity Handling Rate) | Conversion is an outcome, not a measure of system correctness. Correct handling may reduce reported "conversion" if previous conversion was pressure-manufactured. |
| TRD-CON-02 | 9 atomic postures vs continuous posture gradient | 9 atomic postures | More rigid but prevents posture drift. Named postures are auditable; continuous gradients are not. |
| TRD-CON-03 | 15-day hard boundary vs flexible per-customer window | 15-day hard boundary | Simpler, custody-economics-anchored. Flexible windows create gaming incentives and audit complexity. |
| TRD-CON-04 | No primitives vs Constraint/Intent/Belief | No primitives (direct signals + consumed classifications) | Primitives risk intent inference. Continuity OS operates on observable events + explicit customer signals + consumed classifications. |
| TRD-CON-05 | Relationship-State OS dependency vs independent classification | Dependent on Relationship-State OS | Continuity OS should NOT classify — leads to scope creep toward retention. Dependency on Relationship-State OS is architecturally correct even when it means lower sophistication at V1. |
| TRD-CON-06 | No NPS as governing metric | NPS as audit signal only | NPS optimized directly → emotional appeasement → theater (see Recovery OS Appendix B reasoning — same logic applies). |

---

## §14 — STRUCTURAL ASSUMPTIONS

| Code | Assumption | Detail |
|---|---|---|
| ASM-CON-01 | SQ Driver Operational | Quality state emission needed for Recovery-first / Softened postures. Without SQ, Continuity OS makes posture decisions on payment signals alone. |
| ASM-CON-02 | Recovery OS Operational | Recovery case state needed for Recovery-first posture. Without Recovery, Continuity OS misses quality-failure context. |
| ASM-CON-03 | Relationship-State OS Available (graduated) | AT_RISK, CUSTOMER_PAUSED, Fragile/Stable needed for full posture sophistication. Without Relationship-State OS, Continuity OS operates at baseline. Lower sophistication, still doctrinally compliant. |
| ASM-CON-04 | Payment Infrastructure Reliable | Payment events arrive reliably with timestamps and metadata. Reconciliation infrastructure exists for drift. |
| ASM-CON-05 | Customer Closure OS Handles RESERVATION_EXPIRED | Customer Closure OS exists to receive T+15 handoff and manage recall window. |
| ASM-CON-06 | Posture-Decision Audit Infrastructure Exists | Versioned rules, versioned signals, decision log, replay capability — significant engineering investment. Without this, primary KRA cannot be computed. |

---

## §15 — FAILURE MODES & ROLLBACK

| Code | Failure | Response |
|---|---|---|
| FM-CON-01 | Subscription pressure returns via metric layer | Audit: check KRA definitions, dashboard language, posture-decision patterns for "more recharge" gradients. Constitution Steward quarterly review. |
| FM-CON-02 | SQ emission unavailable — posture blind to quality | Degrade gracefully: operate on payment signals alone. Lower sophistication, still doctrinally compliant. Flag dependency gap. |
| FM-CON-03 | Relationship-State OS not classifying — crude decisions | Same degradation as FM-CON-02. No Relationship-State OS overlay → baseline posture everywhere. Investment priority on Relationship-State OS, not Continuity OS workarounds. |
| FM-CON-04 | Reservation-mode degradation becomes coercive | Three-test audit (honest-economics, essential-functions, non-coercive-use). Any failure → mechanism amendment required. |
| FM-CON-05 | Posture-decision log infrastructure not built | Primary KRA becomes paper metric. Escalate: audit infrastructure is foundational, not optional logging. |
| FM-CON-06 | False-lapse classification from aggressive posture | Shared metric with Relationship-State OS catches this. If Continuity OS pressure contributes to misclassification, posture rules must be relaxed. |
| FM-CON-07 | Customer-initiated exit intercepted by save attempt | INV-CON-04 violation. Guardrail KRA #5 detects. Immediate investigation + process correction. |
| FM-CON-08 | Personalization drifts toward propensity optimization | Anti-propensity-model test at design time + periodic Constitution Steward review. Any individual-level propensity model = doctrine violation. |
| FM-CON-09 | Ghost ACTIVE_ENTITLED instances (very long zero-balance, zero-usage, no signals) | Operational investigation: are these real pause or system artifacts? Relationship-State OS review trigger. Do NOT auto-classify as exit. |
| FM-CON-10 | ACTIVATION_WATCHDOG_ALERT not emitted — activation failure invisible (INSTALL path) | Customer pays, installs, but service doesn't activate; no alert; RDNI variant. Investigate watchdog window logic. Escalate to CAEO enforcement + B2I. |
| FM-CON-11 | Recovery-first cleared on case-closed alone (AMD-CON-03 violated) | Premature posture clearing while SQ still unhealthy. Investigate clearing logic. Reinstate dual-condition rule. |
| FM-CON-12 | Transfer-Suspended not entered; RESERVATION_EXPIRED fires during transfer | Customer wrongly handed off to Customer Closure OS while service transfer in progress. Retroactively cancel RESERVATION_EXPIRED handoff if transfer context is confirmed. Investigate transfer event consumption. |
| FM-CON-13 | Trial framing optimized toward conversion rate | Subscription pressure returns via framing variation. Constitution Steward audit. Restore framing to orientation-only. |
| FM-CON-14 | RESERVATION_EXPIRED fires during Recovery-Hold (INV-CON-21 violated) | Customer wrongly routed to Customer Closure OS while Recovery case open. Retroactively cancel the RESERVATION_EXPIRED handoff. Re-enter Recovery-Hold. Investigate P6 consumption logic. If Closure OS already processed: immediately invoke Closure OS reversal protocol. (AMD-CON-16) |
| FM-CON-15 | Pre-emptive recharge blended with current plan (INV-CON-22 violated) | D-005 violation. Two separate promises treated as one. Separate the entitlements retroactively (two independent plan periods). If customer was already consuming the blended entitlement — provide compensating extension. Audit recharge engine queue logic. (AMD-CON-17) |
| FM-CON-16 | Entitlement clock started at RECHARGE_CONFIRMED on recharge path (INV-CON-23 violated) | Customer short-changed on entitlement by activation delay duration. Calculate delay (RECHARGE_CONFIRMED to POST_ACTIVATION_VERIFIED). Add delay duration to entitlement end date as compensation. Flag as D-011 violation. Investigate activation path event timing. (AMD-CON-19) |

---

## §16 — FEEDBACK LOOPS

### Participates In

| Loop | Role |
|---|---|
| SQ emission → Continuity posture | Consumes quality truth → adjusts posture |
| Recovery signals → Continuity posture | Consumes case state + compensation → adjusts posture |
| Relationship-State OS classification → Continuity handoff / posture | Consumes AT_RISK → hand off; Fragile → Soften; CUSTOMER_PAUSED → Passive-only |
| Continuity payment signals → Relationship-State OS classification | Emits payment patterns → Relationship-State OS uses for reason classification |
| Continuity reservation → Customer Closure OS | Emits RESERVATION_EXPIRED handoff |

### Does NOT Participate In

| Loop | Why |
|---|---|
| Quality truth production | SQ Driver |
| Recovery orchestration | Recovery OS |
| Customer classification | Relationship-State OS |
| Retention intervention | At-Risk Resolution OS |
| Compensation issuance | Recovery OS + Credit Ledger |

---

## §17 — DEFERRED DECISIONS

### 17.1 Build-Blocking

| Decision | Owner |
|---|---|
| C2 reservation-window service state — **RESOLVED** Scenario A (internet off, relationship alive) | Founder decision, May 2026 |
| Posture-decision audit infrastructure | Engineering — versioned rules, decision log, replay capability |

### 17.2 Launch-Blocking

| Decision | Owner |
|---|---|
| Verification window timeout values (T+7, T+10, T+15 cadence) | Continuity Owner + ops (from current operational data) |
| Communication content for each posture | Continuity Owner + Communications team |
| Initial posture-decision rules (input → posture mapping) | Continuity Owner + Architecture |
| Continuity communication and escalation ownership during Verification Window — who owns communication to the customer during T+10 to T+15, who owns the escalation path when customer doesn't respond, how does posture progression hand off between communication cadence steps | Continuity Owner + Communications team + Support lead |

### 17.3 Post-Launch Tunable

| Decision | Owner |
|---|---|
| Cadence calibration by segment (timing, channel) | Operating data |
| Grace-extension duration calibration | Operating data |
| Personalization rule refinement (within governance doctrine) | Continuity Owner |
| Late-response distribution analysis (T+15 to T+25) | Operating data → informs window tuning |

### 17.4 Future-OS Dependency

| Decision | Which OS |
|---|---|
| Pause-as-product (V2) — structurally required for category completion | Relationship-State OS + Continuity OS v2 |
| Customer Management OS as Role 8 (household truth owner) | Architecture |
| Full Relationship-State OS overlay consumption (Fragile/Stable/Deep Active) | Relationship-State OS maturity |
| Reason taxonomy operationalization (7 categories) | Relationship-State OS |

### 17.5 Additional Deferred (v1.1 + v1.2)

| Decision | Status | Owner | Blocks |
|---|---|---|---|
| Trial period duration (CP-CON-01 — 7 days) | TBD | Product + Continuity Owner | Trial framing window calibration |
| TRANSFER_IN_PROGRESS detection mechanism | Pending | Architecture | Transfer-Suspended posture entry trigger |
| CP-REC-EXPIRY-HOLD value (days Recovery OS hold) | Default: 7 days (Recovery OS v1.2) | Recovery OS Owner | AMD-CON-16 RESERVATION_EXPIRED suppression window |
| Queued entitlement V1 cap | 1 (max 1 in queue at V1) | Product | AMD-CON-17 double-queue ops flag |
| CAEO_STATE detection mechanism from Continuity OS context | TBD | Architecture | AMD-CON-19 LIVE vs PAUSED path determination |
| **PLAN_EXTENDED event — ESR registration pending (Step 4A finding)** | **Pending Satyam** | **Satyam + Credit Ledger owner** | **Continuity OS v1.1 §8.1 references PLAN_EXTENDED (from Credit Ledger) as a consumed event for updating continuity cycle end date. This event has no formal ESR v2.3 registration. Two possibilities: (1) it is a real gap — Credit Ledger should emit PLAN_EXTENDED and it needs an ESR contract; or (2) the concept is already fully covered by RECOVERY_COMPENSATION_DETERMINED (#15) which Continuity OS already consumes to adjust the recharge cycle — in which case PLAN_EXTENDED is not needed as a separate event. Satyam to confirm which path is correct and either register the event in ESR or close the gap as covered.** |
| ~~CP-CON-02 value conflict~~ | ✅ CLOSED Jun 15 2026 | — | SPR v2.6 corrects CP-CON-02 = 15 days (was 3 — transcription error). OS §19 and SPR now aligned. |
| ~~CP-CON-ACTIVATION-ESCALATION-SLA — SPR registration needed~~ | ✅ CLOSED Jun 15 2026 | — | Registered as CP-CON-22 (2h) in SPR v2.6. OS §5.8 updated to use CP-CON-22. |
| ~~CP-CON-ACTIVATION-REFUND-SLA — SPR registration needed~~ | ✅ CLOSED Jun 15 2026 | — | Registered as CP-CON-23 (24h) in SPR v2.6. OS §5.8 updated to use CP-CON-23. |

---

## §18 — VERSION HISTORY

| Version | Date | Key Changes |
|---|---|---|
| v1.0 | May 18, 2026 | Initial spec from first-principles (1,744 lines). Renamed Recharge → Continuity. 8 doctrines, 8 postures, 15-day reservation window, RESERVATION_EXPIRED, Correct Continuity Handling Rate as governing KRA, 6 guardrail KRAs, Personalization Governance Doctrine, 7-category reason taxonomy, C2 pending. 15 invariants, 6 trade-offs, 6 assumptions, 9 failure modes, 10 parameters, 3 semantic event contracts, 7 outputs, 6 dependencies. |
| v1.0.1 | May 28, 2026 | C2 RESOLVED (Scenario A — internet off, relationship alive). Rename cascade: Retention OS → At-Risk Resolution OS; RETENTION_ACTIVE/RECOVERING → RESOLVING. LOCKED. |
| v1.1 | June 8, 2026 | Roll-in — Gate A GO (Satyam). §4.1: four-tier entity hierarchy + product_id (AMD-EH). §4.2: trial_entitlement_type (TRIAL/PAID) + lifecycle_phase (TRIAL/STEADY_STATE) (AMD-CON-13). §3.2: 9th doctrine — Transfer-Suspended Integrity. §5.2: Recovery-first dual-condition clearing: BOTH SQ-Healthy ≥ CP-CON-12 AND all cases closed (AMD-CON-03). §5.3 new: Transfer-Suspended posture (9th posture) — TRANSFER_IN_PROGRESS entry, A17 close, A18 resume (AMD-CON-12). §5.4 new: Trial Framing Variant — lifecycle_phase = TRIAL → trial-conversion framing (AMD-CON-14). §5.5 new: Returning-Customer Framing Variant — PERSON_MEMORY_AVAILABLE → "Welcome back" (AMD-CON-15). §8.1: POST_ACTIVATION_VERIFIED (A13) as entitlement clock start (D-011); INSTALL_COMPLETED seeds only. 6 new consumed events: A10 IDENTITY_RESOLUTION_COMPLETED (5-min SLA), A17 TRANSFER_COMPLETED, A18 TRANSFER_CANCELLED, A11a PLAN_EXTENDED, P6 RECOVERY_CASE_HOLD_FLAG (INFORMATIONAL in v1.1), P1 AT_WATCH (INFORMATIONAL). §8.2: ACTIVATION_WATCHDOG_ALERT P7 new; CONTINUITY_STATE_CHANGED v1.1 adds lifecycle_phase + TRANSFER_COMPLETED state + B2I OS consumer. INV-CON-16–20, FM-CON-10–13 added. LOCKED. |
| v1.2 | June 11, 2026 | Phase 2 roll-in. §4.5 NEW: Entitlement Queue Arithmetic — queue-not-blend (D-005); max 1 queued V1; queue activates on plan expiry; queued entitlement on CLOSURE_INITIATED = full refund (AMD-CON-17). §5.2: Recovery-Hold sub-variant — RECOVERY_CASE_HOLD_FLAG upgrades INFORMATIONAL → MANDATORY; RESERVATION_EXPIRED suppressed for CP-REC-EXPIRY-HOLD days; T+15 paused not extended; resumes on case closure (AMD-CON-16). §5.2: Autopay Posture Modifiers — ACTIVE/INACTIVE/PENDING/FAILED mandate states; AUTOPAY_STATE_CONFIRMED required before posture change; PENDING suppresses recharge prompts (AMD-CON-18). §5.2: Deferred posture trigger added for ACTIVATION_WATCHDOG_ALERT state. §5.3: RECOVERY_CASE_HOLD_FLAG handling row; guard condition. §5.8 NEW: Payment Activation Watchdog — RECHARGE_CONFIRMED + no POST_ACTIVATION_VERIFIED within LIVE/PAUSED path SLA → ACTIVATION_WATCHDOG_ALERT; D-011 extended to recharge path; escalation + refund fallback (AMD-CON-19). §8.1: P6 upgraded to MANDATORY; AUTOPAY_STATE_CONFIRMED added; POST_ACTIVATION_VERIFIED extended to cover recharge path. §8.2: ACTIVATION_WATCHDOG_ALERT v1.1 — trigger_type (INSTALL/RECHARGE), path field, CM OS added as MANDATORY consumer. INV-CON-21/22/23, FM-CON-14/15/16 added. 5 new params (named — see §19). LOCKED. |
| v1.3 | June 12, 2026 | Exit→Closure rename cascade. "Customer Exit OS" → "Customer Closure OS" throughout all body references. CLOSURE_INITIATED references already correct from v1.2. LOCKED. |
| **v2.0** | **June 15, 2026** | **Consolidation pass. All v1.1–v1.3 content fully expanded — no placeholder text, every section complete verbatim from v1.0.1 base + additions. §19 fully replaced with SPR v2.5 canonical structure (21 params CP-CON-01–CP-CON-21; Step 4C complete). ESR v2.3 + RR v2.3 cross-checks complete (Steps 4A/4B — 16 new §8.1 entries, 5 §8.2 fixes). All body CP-CON references updated to SPR v2.5 canonical IDs. All authoring errors fixed: v1.3 §18 row added, end label corrected, cross-OS deps updated. 3 new pending decisions added (§17.5 Step 4C). v2.0 — LOCKED.** |
| **v2.0** | **June 16, 2026** | **Step 6 post-consolidation registry audit. 6A — 3 gaps fixed: §8.2 CONTINUITY_STATE_CHANGED consumer list: CM OS (INFORMATIONAL) + Recovery OS (MANDATORY AMD-REC-07) added; ESR v2.3 CONTINUITY_STATE_CHANGED: same two additions; ESR v2.3 A7 TRIAL_WINDOW_EXPIRED payload: CP-CIC-01 corrected to CP-CON-01. 6B: CLEAN — all MANDATORY consumed events are named discrete rows in §8.1. 6C: CLEAN — all placeholder sections from v1.3 confirmed fully reinstated in v2.0.** |

### Cross-OS Version Dependencies

| This OS Version | Requires |
|---|---|
| Continuity OS v2.0 | B2I OS v4.0 (INSTALL_COMPLETED for SI registration; PERSON_MEMORY_AVAILABLE context at re-entry) |
| Continuity OS v2.0 | SQ Driver v1.3 (QUALITY_STATE_CHANGED — quality state for posture decisions) |
| Continuity OS v2.0 | Recovery OS v1.3 (RECOVERY_CASE_STATE_CHANGED + RECOVERY_CASE_HOLD_FLAG — AMD-CON-03 dual-condition clearing; AMD-CON-16 Recovery-Hold) |
| Continuity OS v2.0 | Relationship-State OS v1.4 (AT_RISK + CUSTOMER_PAUSED + Fragile/Stable) |
| Continuity OS v2.0 | Customer Closure OS v1.3 (RESERVATION_EXPIRED handling; queued entitlement refund on exit) |
| Continuity OS v2.0 | CAEO enforcement layer (POST_ACTIVATION_VERIFIED A13 — D-011; both INSTALL and RECHARGE paths) |
| Continuity OS v2.0 | CM OS v1.3 (IDENTITY_RESOLUTION_COMPLETED A10 — AMD-CM-16; PERSON_MEMORY_AVAILABLE A9 — AMD-CON-15) |
| Continuity OS v2.0 | CL OS (TRANSFER_COMPLETED A17 + TRANSFER_CANCELLED A18 — AMD-CON-12) |
| Continuity OS v2.0 | Credit Ledger (PLAN_EXTENDED A11a — cycle extension) |
| Continuity OS v2.0 | CRV — Customer Recharge Vault (AUTOPAY_STATE_CONFIRMED — AMD-CON-18) |
| Continuity OS v2.0 | ESR v2.3 (ACTIVATION_WATCHDOG_ALERT P7 v1.1 schema; RECOVERY_CASE_HOLD_FLAG P6) |
| Continuity OS v2.0 | SPR v2.6 (CP-CON-01–CP-CON-23 — full Continuity OS param set; Step 4C complete + v2.6 corrections Jun 15 2026) |

---

## §19 — PARAMETERS & THRESHOLDS

*SPR v2.6 canonical structure — 23 parameters (CP-CON-01–CP-CON-23). All values confirmed and aligned with SPR v2.6. Status: LOCKED unless marked CALIBRATION.*

| Parameter ID | Name | Default / Value | Range | Unit | Type | Status | Source / Notes |
|---|---|---|---|---|---|---|---|
| **CP-CON-01** | Trial entitlement window | 7 | 5–14 | days | WINDOW | LOCKED | CIC alignment (CP-CIC-01 must match). lifecycle_phase = TRIAL from POST_ACTIVATION_VERIFIED. One-way → STEADY_STATE on first paid recharge. |
| **CP-CON-02** | Reservation window — standard | 15 | 10–21 | days | WINDOW | LOCKED | Total duration of RESERVATION_WINDOW state after RESERVATION_EXPIRED. 15 days = governing customer window (CAA row 1, Bridge, "15 din" promise). With ARR extension (CP-CON-03 max +7 days), extended max = 22 days. Satyam F1 ruling Jun 11 2026. *(SPR v2.5 had 3 days — transcription error corrected in SPR v2.6 Jun 15 2026.)* |
| **CP-CON-03** | Reservation window — ARR extension max | +7 | 0–14 | days | WINDOW | LOCKED | Maximum extension Continuity OS may grant on ARR OS signal. |
| **CP-CON-04** | Entitlement clock start trigger | POST_ACTIVATION_VERIFIED | — | event | RULE | LOCKED | D-011 — entitlement clock starts at verified activation, not INSTALL_COMPLETED. |
| **CP-CON-05** | Grace period on lapse — returning customer | 24 | 12–48 | hours | WINDOW | LOCKED | Window in which a returning customer's lapse is treated with reduced-pressure posture. Satyam F4 confirmed LOCKED. |
| **CP-CON-06** | Lapse → CLOSURE_INITIATED threshold | RESERVATION_EXPIRED | — | event | RULE | LOCKED | Exit only via governed RESERVATION_WINDOW expiry; no other timer may produce exit. NON-TUNABLE — amendment required to alter this rule. Satyam F4 reword Jun 11 2026. *(Exit→Closure rename: EXIT_INITIATED → CLOSURE_INITIATED, Jun 12 2026)* |
| **CP-CON-07** | Duplicate payment detection overlap tolerance | 0 | 0–2 | days | WINDOW | LOCKED | Payments within this window of each other are flagged for duplicate-check. 0 = same-day only. |
| **CP-CON-08** | Autopay cycle hold on AUTOPAY_STATE_CHANGED | UNTIL_CONFIRMED | — | event-gate | RULE | LOCKED | Autopay cycle is paused until AUTOPAY_STATE_CONFIRMED confirms new mandate. No proactive prompts during hold. |
| **CP-CON-09** | Activation watchdog timer — LIVE path | 5 | 3–10 | minutes | WINDOW | LOCKED | ACTIVATION_WATCHDOG_ALERT (P7) fires if POST_ACTIVATION_VERIFIED not received within this window on LIVE path. Corrected from 4h → 5 min per I17-I18 v2.0 §9 (Varun data-verified). **Dependency-paired with CP-CON-14: watchdog ≥ SLA; equality is the default. Separate governance objects — do not collapse. Moves with CP-SQ-18.** |
| **CP-CON-10** | Activation watchdog timer — PAUSED path | 150 | 120–240 | minutes | WINDOW | LOCKED | ACTIVATION_WATCHDOG_ALERT (P7) fires if POST_ACTIVATION_VERIFIED not received within this window on PAUSED path. Corrected from 24h → 150 min per I17-I18 v2.0 §9 (Varun data-verified). **Dependency-paired with CP-CON-15: watchdog ≥ SLA; equality is the default. Separate governance objects — do not collapse. Moves with CP-SQ-19.** |
| **CP-CON-11** | Transfer-in-progress flag auto-expiry | 14 | 7–30 | days | WINDOW | LOCKED | If TRANSFER_COMPLETED or TRANSFER_CANCELLED not received within this window, auto-expire the transfer flag. Continuity OS emits alert. Does NOT auto-exit Transfer-Suspended posture. **Dependency-paired with CP-CON-20 — flag expiry and posture attention timer must remain coterminous. Adjust together. Satyam F3 Jun 11 2026.** |
| **CP-CON-12** | Re-entry returning-customer posture activation trigger | CUSTOMER_REENTRY_INITIATED | — | event | RULE | LOCKED | On receipt of CUSTOMER_REENTRY_INITIATED, activate returning-customer framing. Phase 1 AMD. |
| **CP-CON-13** | Trial non-conversion watch window | 30 | 14–60 | days | WINDOW | LOCKED | Duration Continuity OS monitors for trial-to-paid conversion signal after POST_ACTIVATION_VERIFIED on a trial entitlement. Phase 1 AMD. |
| **CP-CON-14** | POST_ACTIVATION_VERIFIED — LIVE path SLA | 5 | 3–10 | minutes | SLA | LOCKED | Maximum time CAEO enforcement layer may take to emit POST_ACTIVATION_VERIFIED on LIVE path. Engineering builds to this; ACTIVATION_WATCHDOG_ALERT fires at CP-CON-09. **Dependency-paired with CP-CON-09: watchdog ≥ SLA; equality default. Separate governance objects (internal alarm vs engineering contract) — do not collapse. Satyam F2 Jun 11 2026. Per I17-I18 v2.0 §9.** |
| **CP-CON-15** | POST_ACTIVATION_VERIFIED — PAUSED path SLA | 150 | 120–240 | minutes | SLA | LOCKED | Maximum time CAEO enforcement layer may take to emit POST_ACTIVATION_VERIFIED on PAUSED path. **Dependency-paired with CP-CON-10: watchdog ≥ SLA; equality default. Separate governance objects — do not collapse. Satyam F2 Jun 11 2026. Per I17-I18 v2.0 §9.** |
| **CP-CON-16** | Recovery-Hold posture — RESERVATION_EXPIRED suppression active | TRUE when RECOVERY_CASE_HOLD_FLAG received | — | boolean | FLAG | LOCKED | When RECOVERY_CASE_HOLD_FLAG (P6) is received from Recovery OS, RESERVATION_EXPIRED clock is suppressed. Continuity OS holds state. Phase 2 AMD-ESR-03. |
| **CP-CON-17** | Recovery-Hold posture — maximum duration | = CP-REC-19 value | — | hours | WINDOW | LOCKED | Maximum duration Continuity OS will hold Recovery-Hold posture. Must equal CP-REC-19 (Recovery hold window). Phase 2 AMD-ESR-03. Dependency pair. |
| **CP-CON-18** | Late-response reversal window | 10 | 7–14 | days | WINDOW | LOCKED | **(Renumbered from old spec CP-CON-09 — B4 ruling Jun 11 2026.)** Duration of the post-exit reversal window: customer may reverse a cancellation within this window after CLOSURE_INITIATED. D-006 (constitutional obligation). Continuity OS and Closure OS co-govern. *(Exit→Closure rename: EXIT_INITIATED → CLOSURE_INITIATED, Jun 12 2026)* |
| **CP-CON-19** | AT_RISK-without-action timeout | 96 | 48–168 | hours | WINDOW | CALIBRATION | **(Renumbered from old spec CP-CON-10 — B4 ruling Jun 11 2026.)** Duration after which a customer in AT_RISK state without any engagement action triggers escalation. Prevents indefinite deferral. Co-owned: Continuity OS / ARR OS. Satyam ruling: 96h (4 days), calibration status — may adjust post-V1 data. |
| **CP-CON-20** | Transfer-Suspended maximum duration | 14 | 7–30 | days | WINDOW | LOCKED | **(Renumbered from old spec CP-CON-14 — B4 ruling Jun 11 2026.)** Maximum time Continuity OS will hold Transfer-Suspended posture before emitting alert to Constitution Steward. Does NOT auto-exit — event-governed only (TRANSFER_COMPLETED or TRANSFER_CANCELLED). Attention-only, never outcome per DD-007. **Dependency-paired with CP-CON-11 (flag expiry): both must remain coterminous. Satyam Jun 11 2026.** |
| **CP-CON-21** | Autopay state PENDING confirmation window | 24 | 12–48 | hours | WINDOW | LOCKED | *(Added SPR v2.5.)* Duration to suppress "recharge now" prompts after AUTOPAY_STATE_CHANGED = PENDING. Mandate registered, first debit not yet taken. AMD-CON-18. Alias: CP-CON-AUTOPAY-PENDING-WINDOW. |
| **CP-CON-22** | Activation escalation SLA — watchdog to Ops escalation window | 2 | 1–4 | hours | SLA | LOCKED | *(Registered SPR v2.6 Jun 15 2026 — was CP-CON-ACTIVATION-ESCALATION-SLA.)* Time after ACTIVATION_WATCHDOG_ALERT fires before escalating to Ops team (I17-I18 contract breach per D-P01). AMD-CON-19 §5.8. |
| **CP-CON-23** | Activation refund SLA — total failure to refund window | 24 | 12–48 | hours | SLA | LOCKED | *(Registered SPR v2.6 Jun 15 2026 — was CP-CON-ACTIVATION-REFUND-SLA.)* Time after RECHARGE_CONFIRMED before auto-trigger of REFUND_TRIGGERED(PRO_RATA, FULL_RECHARGE_UNUSED) if POST_ACTIVATION_VERIFIED never received. AMD-CON-19 §5.8. |

---

### §19.1 — Old-to-New ID Mapping (Reference Only)

*The v1.0–v1.3 spec used a different §19 numbering scheme. This table records what happened to each old ID during the SPR v2.5 alignment (B4 ruling Jun 11 2026 + Architecture v2.1). For engineering reference only — use SPR v2.5 canonical IDs above.*

| Old spec ID | Old name | Disposition |
|---|---|---|
| CP-CON-01 (v1.0) | Reservation window total (15 days) | **Split** → CP-CON-02 (standard) + CP-CON-03 (ARR extension) |
| CP-CON-02 (v1.0) | Acceptance phase T+0 to T+7 | **Moved** → Projection Contract / Communications layer (CP-COMM-* space) |
| CP-CON-03 (v1.0) | Pre-verification phase T+7 to T+10 | **Moved** → Projection Contract / Communications layer |
| CP-CON-04 (v1.0) | Continuity Verification Window T+10 to T+15 | **Moved** → Projection Contract / Communications layer |
| CP-CON-05 (v1.0) | Reminder cadence (Normal posture) | **Moved** → Communications EC (CP-COMM-* space) |
| CP-CON-06 (v1.0) | Reminder cadence (Verification Window) | **Moved** → Communications EC (CP-COMM-* space) |
| CP-CON-07 (v1.0) | Channel sequence | **Moved** → Communications EC (CP-COMM-* space) |
| CP-CON-08 (v1.0) | Recharge-under-pressure detection threshold | **Moved** → Communications EC / Projection layer |
| CP-CON-09 (v1.0/v1.1) | Late-response reversal window (10 days) | **Renumbered** → CP-CON-18 (B4 ruling — meaning conflict with new SLA param at CP-CON-09) |
| CP-CON-10 (v1.0/v1.1) | AT_RISK-without-action timeout | **Renumbered** → CP-CON-19 (B4 ruling — meaning conflict with watchdog PAUSED at CP-CON-10) |
| CP-CON-11 (v1.1) | Activation watchdog window (30 min — INSTALL path) | **Superseded** → Split into CP-CON-09 (LIVE 5 min watchdog) + CP-CON-10 (PAUSED 150 min watchdog) per I17-I18 v2.0 |
| CP-CON-12 (v1.1) | Recovery-first clearing SQ-Healthy min duration (24h) | **Removed from CP-CON-* space** → Absorbed into Recovery OS governance per Architecture v2.1. Value hardcoded as 24h in OS body where referenced. No standalone SPR param. |
| CP-CON-13 (v1.1) | Trial period duration (7 days) | **Renumbered** → CP-CON-01 (now = Trial entitlement window) |
| CP-CON-14 (v1.1) | Transfer-Suspended maximum duration (TBD) | **Renumbered** → CP-CON-20 (B4 ruling — new ID for new concept; old CP-CON-14 slot now = POST_ACTIVATION_VERIFIED LIVE path SLA) |
| CP-CON-AUTOPAY-PENDING-WINDOW (v1.2) | Autopay PENDING prompt suppression window | **Registered** → CP-CON-21 |
| CP-CON-ACTIVATION-SLA-LIVE (v1.2) | LIVE path activation SLA | **Registered** → CP-CON-14 |
| CP-CON-ACTIVATION-SLA-PAUSED (v1.2) | PAUSED path activation SLA | **Registered** → CP-CON-15 |
| CP-CON-ACTIVATION-ESCALATION-SLA (v1.2) | Escalation window after watchdog alert | **Registered** → CP-CON-22 (SPR v2.6 Jun 15 2026, 2h) |
| CP-CON-ACTIVATION-REFUND-SLA (v1.2) | Refund trigger window on total activation failure | **Registered** → CP-CON-23 (SPR v2.6 Jun 15 2026, 24h) |

---

### §19.2 — Cross-OS Parameter Dependencies

| Param | Paired With | Rule |
|---|---|---|
| CP-CON-01 | CP-CIC-01 | Must match (trial window) |
| CP-CON-09 | CP-SQ-18 | Activation watchdog ceiling = SQ suppression ceiling (LIVE) — move together |
| CP-CON-10 | CP-SQ-19 | Activation watchdog ceiling = SQ suppression ceiling (PAUSED) — move together |
| CP-CON-11 | CP-CON-20 | Dependency-paired — flag expiry and posture attention timer must remain coterminous. Adjust together. Satyam F3 Jun 11 2026. |
| CP-CON-14 | CP-CON-09 | Watchdog ≥ SLA; equality default. Separate governance objects (internal alarm vs engineering contract). Satyam F2 Jun 11 2026. |
| CP-CON-15 | CP-CON-10 | Watchdog ≥ SLA; equality default. Separate governance objects. Satyam F2 Jun 11 2026. |
| CP-CON-17 | CP-REC-19 | Must equal (hold window) |

---

### §19.3 — SQ EC Semantic-Name Alias Map *(Satyam F5 ruling Jun 11 2026)*

*Semantic names used in SQ EC v1.0 mapped to locked SPR IDs for engineering reference.*

| SQ EC Semantic Name | SPR ID | Value | Unit | Notes |
|---|---|---|---|---|
| CP-SQ-SUPPRESS-CEILING-LIVE | CP-SQ-18 | 5 | min | Aligned to CP-CON-09 (activation watchdog LIVE). Move together. |
| CP-SQ-SUPPRESS-CEILING-PAUSED | CP-SQ-19 | 150 | min | Aligned to CP-CON-10 (activation watchdog PAUSED). Move together. |
| HEALTH-CHECK-ENABLED | CP-SQ-20 | ON (if available) | boolean | Enhancement, not doctrine — defaults ON if technically available. |
| HEALTH-CHECK-INTERVAL | CP-SQ-21 | 24 | hours | Passive health-check cadence during reservation windows. |
| ACTIVE-BASELINE-WINDOW | CP-SQ-22 | 15 | min | Active baseline establishment window after POST_ACTIVATION_VERIFIED. |

---

## APPENDIX A — Operational Vocabulary Glossary

**State terms:** ACTIVE_ENTITLED / CUSTOMER_PAUSED / AT_RISK / RESERVATION_EXPIRED / EXITED — canonical, lock-versioned.

**Continuity attributes:** Funded continuity / Unfunded continuity / Reservation continuity / Degraded reservation continuity / Trial entitlement (lifecycle_phase = TRIAL) / Steady-state entitlement (lifecycle_phase = STEADY_STATE).

**Event terms:** Lapse event (neutral observation) / Continuity reaffirmation / Reservation expiry / Late response / Re-entry / Transfer-suspended posture / Activation watchdog alert.

**Posture terms:** 9 postures / Continuity Verification Window / Posture-decision log / Recovery-first dual-condition clearing (AMD-CON-03) / Recovery-Hold sub-variant (AMD-CON-16).

**v1.2 additions:**

**State terms added:** QUEUED_ENTITLEMENT (pre-emptive recharge in queue — not yet active) | Recovery-Hold sub-variant (RESERVATION_EXPIRED suppressed during open Recovery case).

**Prohibited terms:** Lapsed customer / lapser / lapse rate as KRA / dormant customer / churn / churn prevention / winback / reactivation / funded base growth as Continuity OS metric / trial conversion rate as KRA / "blend entitlements" / "extend current plan by new recharge" (D-005 violations).

---

## APPENDIX B — Why This OS Was Renamed from "Recharge OS"

"Recharge" names the payment mechanism. "Continuity" names what the OS governs: continuation of active service through successive voluntary payment cycles.

Continuity OS does not own the recharge transaction (billing/payment infrastructure does). It owns what happens AROUND the recharge: posture decisions before it, reason attribution when it doesn't happen, reservation-window governance after it expires, suppression during quality failures, grace extension coordination with Recovery.

In the customer lifecycle: B2I creates stock → SQ measures stock health → Recovery restores stock → **Continuity maintains stock** → Closure governs departing stock.

---

*End of Continuity OS v2.0 — LOCKED*
*The system carries continuity memory; the customer carries no obligation.*
