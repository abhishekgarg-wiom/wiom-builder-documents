# WIOM CUSTOMER SYSTEM
# RELATIONSHIP-STATE OS
## Version 2.0 — LOCKED

**Date:** June 15, 2026
**Author:** Satyam (architecture authority), structured from Relationship-State Ontology & Classification Doctrine questionnaire responses (1,690 lines, 38 constitutional doctrines)
**Category:** Base-State / Interpretive OS — classifies customer relationship-state from cross-OS evidence under uncertainty. Does NOT orchestrate actions.
**Renamed from:** Customer Health OS → Relationship-State OS.

**v1.0 (May 19, 2026):** Initial spec from questionnaire (1,690 lines, 38 doctrines).
**v1.1 (May 19, 2026):** 27 hardening fixes. ACTIVE_ENTITLED redefined. RECOVERING renamed to RESOLVING. Correction event added. Consumer obligation matrix added. Fragile severity tiers. Exit-direction signals. AT_RISK clearing tightened. Kill test strengthened.
**v1.2 (June 8, 2026 — Roll-in, Gate A GO):** §4.1 four-tier entity hierarchy (AMD-EH). §5.7 new AT_WATCH observation signal (AMD-RS-09). §8.1 A10 IDENTITY_RESOLUTION_COMPLETED + A15 NPS formally excluded. §8.2 RELATIONSHIP_STATE_WATCH_SIGNAL (P1) + CORRECTION_SLA_BREACH events added; RELATIONSHIP_STATE_CORRECTED v1.1 — correction_urgency + SLA (AMD-RS-07); propagation verification (AMD-RS-08). INV-RS-22–28. FM-RS-09–12. CP-RS-14–19.
**v1.3 (June 11, 2026 — Phase 1D + Phase 2):** §6.5 new multi-signal composite scoring rule (AMD-RS-10). §8.2 RELATIONSHIP_STATE_CORRECTED propagation extended — mandatory consumers named, Satyam-escalation path, Analytics async (1D.8). §19 CP-RS-14/15 alias notes + CP-RS-COMPOSITE-* 7 params. INV-RS-29. FM-RS-13–15.
**v1.4 (June 12, 2026 — Exit→Closure rename cascade):** "exit-direction" → "closure-direction" throughout. "exit-language" → "closure-language". "Customer Exit OS" → "Customer Closure OS". "Exit OS" → "Closure OS". Footer/version history defects corrected in v2.0.
**v2.0 (June 15, 2026 — OS consolidation):** Verbatim integration of v1.1 base + v1.2 + v1.3 additions + v1.4 rename pass into single authoritative file. Steps 4C–4D (parameter canonicalization and SPR ID inline refs) to follow. Defects fixed: version history row added for v1.4 (D-01); cross-OS deps table updated (D-02); §19 reconciliation warning note removed — clean params table (D-03); INV-RS-28 SLA corrected to CP-CM-27 / 2 hours (D-04).

---

## §1 — OBJECTIVE

The Relationship-State OS produces the system's best-evidenced interpretation of customer relationship-state under uncertainty. It classifies whether the relationship has accumulated unaddressed integrity damage, detects cross-OS longitudinal patterns invisible to any single OS, and emits canonical classifications consumed by downstream OSes for posture and intervention decisions.

It is a classification authority — not a truth engine (SQ does that), not a retention system (At-Risk Resolution OS does that), not a growth-intelligence engine.

**One-line lock:** Relationship-State OS classifies. It does not act. It does not predict. It does not optimize outcomes.

**OS type:** Base-State / Interpretive OS. Produces confidence-bearing interpretations grounded in traceable evidence — not truth in the strict operational sense (SQ produces telemetry-verified truth). Despite the interpretive nature, classifications carry canonical authority within their evidentiary domain. (Doctrine #22)

**Architectural identity:** Integrator that emits new truth as a structural consequence of integration. Not a pure echo, not a discoverer. Every classification must be reconstructable from constituent evidence. (Doctrines #1, #3)

**Canonical justification example (from A7):** Post-incident trajectory decay — customer has outage, Recovery closes clean, customer recharges once, recharge cadence subtly slows over 60-90 days, then doesn't recharge in month 3. Recovery sees clean closure. Continuity sees pattern-within-tolerance. SQ sees no new issues. Only Relationship-State OS sees the trajectory because it correlates Recovery closure events with subsequent Continuity recharge cadence shifts. This is real, V1-buildable integration-not-discovery.

**Authority model:** Hybrid. RS owns canonical classification vocabulary and definitions. Each consumer OS owns its action threshold against those classifications. Vocabulary is shared; action threshold is consumer-owned. (Doctrine #2)

**Business outcome metric:** None. Business outcomes belong to consumer OSes. (Doctrine #30)

**Governing OS integrity metric:** Classification fidelity — fidelity to doctrinally-correct evidence interpretation under audit review. Anti-Goodhart paired with Unknown-share-floor and per-classification false-positive rate from audit. (Doctrine #29)

**Kill test (strengthened):** If after one cycle, ANY TWO of the following hold → RS is failing. Diagnose, not patch:
1. Classification fidelity audit shows no improvement over random
2. High non-traceable classification rate (>20% of non-Unknown classifications fail Doctrine #1 trace)
3. High audit failure rate (>30% of sampled classifications fail Doctrine #29 two-question test)
4. Unknown suppression detected (Unknown share declining faster than evidence accumulation justifies)
5. Consumer non-compliance with mandatory floors (AT_RISK handoff ignored, CUSTOMER_PAUSED overridden)
6. Evidence pipelines too sparse to support any non-default classification with Medium+ confidence
7. Consumers report no value from classifications AND Unknown sub-type analysis reveals no SQ/Recovery visibility gaps

---

## §2 — SCOPE & BOUNDARY

### 2.1 What This OS Does

1. Classifies relationship-state per service_instance_id from cross-OS evidence (5 states + 3 overlays)
2. Classifies lapse-reason per 7-category taxonomy with multi-hypothesis emission
3. Emits classifications with explicit confidence tier (High/Medium/Low) + evidence summary + last_evaluated_at
4. Emits Unknown as explicit classification with REQUIRED sub-type (INSUFFICIENT-DATA / AMBIGUOUS / CONFLICTED-HYPOTHESES)
5. Detects cross-OS longitudinal patterns invisible to any single OS (e.g., post-incident trajectory decay)
6. Maintains confidence decay under silence (classifications age, confidence declines)
7. Enforces Traceability Doctrine — every classification reconstructable from constituent evidence
8. Feeds quarterly SQ–RS visibility-gap forum (detecting SQ blind spots per G5 mechanics)
9. Emits correction events when audit or upstream evidence revision overturns a prior classification
10. *(v1.2)* Emits AT_WATCH observation signal (P1) when Fragile signals exist below AT_RISK threshold + harm signals (AMD-RS-09). This is a signal emission, NOT a state classification.
11. *(v1.2)* Enforces correction SLAs (EXPEDITED 12h / CP-RS-26; STANDARD 48h / CP-RS-27) and emits CORRECTION_SLA_BREACH when mandatory consumers don't propagate (AMD-RS-07/08).
12. *(v1.3)* Evaluates multi-signal composite score (outage count + recovery ticket count + continuity deterioration) to classify AT_RISK and AT_WATCH when no single signal individually crosses threshold (AMD-RS-10).

### 2.2 What This OS Does NOT Do

- Produce operational truth (→ SQ Driver; one-directional flow SQ → RS)
- Author EXITED terminal state (→ Customer Closure OS authors; RS reflects for classification completeness)
- Orchestrate actions, interventions, campaigns, or communications
- Predict churn, lapse probability, or customer lifetime value
- Produce synthesized scores (health, risk, engagement, LTV-at-risk)
- Run or trigger retention workflows (→ At-Risk Resolution OS)
- Override SQ quality state or Recovery case state
- Classify based on customer psychology, sentiment, or emotional state
- Use NPS as classification input (audit-only, Doctrine #14; formally recorded as EXCLUDED — INV-RS-13)
- Consume its own classification outputs as inputs
- Optimize any downstream outcome (retention, recharge, NPS, LTV)
- Contact customers or make classifications visible to customers/CSPs (Doctrine #8)
- Use recharge behavior as primary classification trigger (Doctrine #31)
- Use ML models, statistical inference, or propensity scores as classification evidence (Doctrine #19)
- *(v1.2)* Escalate AT_WATCH to AT_RISK without independent closure-direction signal (AMD-RS-09 doctrine)
- *(v1.3)* Use complaint volume alone, days-since-recharge alone, NPS scores, or ML-derived propensity as composite scoring inputs (AMD-RS-10 D-018B exclusion)

### 2.3 Boundary Invariants

- Classifications are confidence-bearing interpretations, not operational truth. Consumers consume with confidence-tier consideration.
- Every classification must trace to constituent evidence within stated freshness bounds. Non-traceable = illegitimate. (Doctrine #1)
- Absence of evidence = default (ACTIVE_ENTITLED). Insufficient evidence NEVER forces deterioration classification.
- Consumer disagreement does NOT invalidate classification. Consumers adjust action thresholds above mandatory floors only. (Doctrine #2)
- Adding new classification inputs requires Constitution Steward review with anti-corruption analysis. Default is exclusion. (Doctrine #18)
- Confidence tier must be displayed with equal visual salience to classification itself in ALL consumer interfaces, dashboards, and tooling. UX patterns that de-emphasize confidence are PROHIBITED. (Doctrine #17 Dashboard Salience Sub-Clause)

---

## §3 — CONSTITUTION / DOCTRINE

### 3.1 The 38 Constitutional Doctrines

The 38 doctrines are locked in the companion Relationship-State Ontology & Classification Doctrine document (v1.0 LOCKED, May 2026). Constitution Steward enforces. Full text lives in the companion document; this spec references by number.

**Three load-bearing doctrines:**

| # | Doctrine | Protects |
|---|---|---|
| **#22** | Interpretation-Not-Truth-But-Canonical | The epistemic frame |
| **#29** | Optimization-Target-Fidelity-Not-Outcomes | The optimization commitment |
| **#1** | Traceability | The enforcement substrate |

**Doctrine categories (38 total, doctrines may appear in multiple categories):**

| Category | Doctrines | Count |
|---|---|---|
| Epistemic foundations | #1, #3, #22 | 3 |
| Authority model | #2, #9, #23, #24, #25, #28 | 6 |
| Evidence rules | #4, #5, #6, #7, #12, #13, #15, #18, #19, #20, #31, #36 | 12 |
| Consumer contracts | #8, #10, #11, #16, #17, #21, #26, #27 | 8 |
| Anti-corruption | #29, #30, #32, #33 | 4 |
| Unknown governance | #34, #35, #37, #38 | 4 |

---

## §4 — GOVERNED ENTITY

### 4.1 Four-Tier Entity Hierarchy *(v1.2 — AMD-EH)*

```
customer_id (person — permanent, CM OS owns)
  └── service_instance_id (contract — RS OS PRIMARY classification key)
        └── connection_id (physical delivery channel — RS reads via SQ emissions)
              └── netbox_id (specific hardware — telemetry source via SQ)
```

**RS OS role per tier:**

| Identifier | Meaning | RS Role |
|---|---|---|
| customer_id | Person identity, durable | NOT used for classification; CM OS carries person context |
| **service_instance_id** | **Customer-side stock** | **PRIMARY. All classifications are per service_instance_id.** |
| connection_id | Physical delivery | Read via SQ Driver emissions; affects Fragile evidence quality |
| netbox_id | Physical device | Indirectly via SQ telemetry |

**product_id (AMD-EH-05):** V1 = HOME_INTERNET. RS OS reads product_id for future multi-product classification calibration.

### 4.2 Two Independent Classification Dimensions

| Dimension | Values | Exclusivity |
|---|---|---|
| **Relationship-state** | ACTIVE_ENTITLED, CUSTOMER_PAUSED, AT_RISK, RESOLVING, EXITED | Exactly ONE per service_instance |
| **Overlay** | Fragile, Stable, Deep Active, none | Exactly ONE per service_instance. Mutually exclusive. |

### 4.3 Vocabulary Chain

Upstream OSes emit **signals** → Relationship-State OS consumes as **evidence** → Relationship-State OS emits **classifications**. Three categories, three words.

### 4.4 Tenure-Aware Confidence Modifier

New service instances (tenure < CP-RS-40, default 30-60 days) receive a confidence modifier: any classification emitted for short-tenure customers carries reduced confidence. This prevents over-classifying customers with sparse signal history. Not a new ontology surface — leverages existing confidence semantics.

---

## §5 — STATES & TRANSITIONS

### 5.1 Relationship-State Classifications

| State | Definition | Epistemic status | Evidence threshold |
|---|---|---|---|
| **ACTIVE_ENTITLED** (default) | Default operating relationship-state. No non-default classification has sufficient evidence. Does NOT assert health; asserts absence of sufficient contrary evidence. | Default — requires NO evidence. | None |
| **CUSTOMER_PAUSED** | Customer explicitly declared pause intent. | Explicit-signal-backed (highest confidence). V1: documented support interaction with explicit request + reason. V2: structured pause-as-product. | Explicit customer signal only. |
| **AT_RISK** | Fragile-tier deterioration evidence PLUS closure-direction signal. | Evidence-weighted inference (medium). Multi-source mandatory. | Deterioration + closure-direction (see §5.5). |
| **RESOLVING** | Previously AT_RISK, now in active At-Risk Resolution OS intervention. (Renamed from RESOLVING to avoid confusion with Recovery OS.) | Operational state — authored by At-Risk Resolution OS. RS reflects RESOLVING from At-Risk Resolution OS and does not independently infer it. Same reflected-not-authored pattern as EXITED. | At-Risk Resolution OS authors. |
| **EXITED** | Service instance terminated. | Terminal — authored by Customer Closure OS. RS reflects for classification completeness but does NOT author EXITED. | Closure OS authors via custody finalization. |

### 5.2 Overlay Classifications

**Fragile — severity-tiered trigger model (per B4):**

| Event type | Fragile trigger | Behavioral evidence required? |
|---|---|---|
| **Catastrophic** (multi-day outage OR Failed Recovery Re-entry OR communication contradiction) | Sufficient alone — single event triggers Fragile | NO — behavior often lags damage |
| **Medium-severity** (degradation hours-to-day, partial functionality loss) | Recurrence required — 2+ within 60-day rolling window | NO — recurrence is the evidence |
| **Active Recovery Debt above threshold** | Combined with at least one of: post-event behavioral shift OR additional medium event | YES — Recovery Debt alone is insufficient without compounding signal |

**Stable:** Sustained healthy pattern over CP-RS-28 window (60-90 days). Recharge regularity consistent with established cadence + zero/low Recovery Debt + no unresolved incidents. Silent-but-paying IS Stable (Doctrine #10). Consistent episodic patterns earn Stable — their pattern IS the continuity.

**Deep Active:** Structurally sparse until ~12 months operating. Deep Active does NOT authorize aggressive contact or premium treatment (Doctrine #11). Keep in V1 ontology with explicit note: "consumers must not gate critical behavior on Deep Active."

**Clearing rules (asymmetric per Doctrine #4):**

| Overlay | Clearing evidence | Window |
|---|---|---|
| Fragile | Sustained healthy window + zero new Recovery Debt + no new incidents. Time alone does NOT clear. Operational continuity under cleanness IS positive evidence. | CP-RS-35 (90 days) |
| Stable | New incident + Recovery Debt → Fragile. AT_RISK → overrides. | Refreshed at CP-RS-32 cadence |
| Deep Active | Engagement decline below threshold | Refreshed at CP-RS-32 cadence |

### 5.3 State Transition Table (tightened per doctrine)

| From | To | Trigger | Evidence required | Doctrine |
|---|---|---|---|---|
| ACTIVE_ENTITLED | CUSTOMER_PAUSED | Customer explicit declaration | Documented support interaction with pause request + reason | #24 |
| ACTIVE_ENTITLED / Stable | Fragile (overlay) | Deterioration evidence | Per §5.2 severity-tiered model | #12 |
| Fragile | AT_RISK | Closure-direction signal added to existing Fragile evidence | See §5.5 closure-direction signals | #12 |
| ACTIVE_ENTITLED / Stable | AT_RISK (direct) | Catastrophic event + immediate closure-direction signal | Both in combination; can skip Fragile | #12 |
| AT_RISK | RESOLVING | At-Risk Resolution OS initiates intervention | Retention authors | — |
| AT_RISK | ACTIVE_ENTITLED | 30-day sustained trajectory reversal (CP-RS-37): Recovery Debt cleared + no new incidents + sustained recharge matching established cadence | Multi-signal positive evidence. Single recharge does NOT clear. | #6, #7 |
| AT_RISK | ACTIVE_ENTITLED | Retention workflow explicitly closes with documented outcome | Retention authors the clear | — |
| RESOLVING | ACTIVE_ENTITLED | Retention closes recovery path successfully | Retention authors | — |
| RESOLVING | EXITED | Retention closes as "intervention failed" → Closure OS takes over | Retention + Closure OS author | — |
| CUSTOMER_PAUSED | ACTIVE_ENTITLED | Customer or payer recharges (implicit reaffirmation). MUST be customer/payer-initiated payment — NOT system credit, compensation, admin adjustment, or Recovery extension. These do not constitute customer continuity reaffirmation. | Customer/payer payment event only | #24 |
| CUSTOMER_PAUSED | ACTIVE_ENTITLED + Unknown | 60-day staleness (CP-RS-33) with no signal. No auto-extension. | Staleness expiry | #24 |
| Any | EXITED | Customer Closure OS authors terminal state | Closure OS trigger (reservation expiry, explicit exit, Retention failed, security) | — |
| Fragile (overlay) | Stable (overlay) | 90-day sustained healthy window (CP-RS-35) with positive counter-evidence | Per §5.2 clearing rules | #4, #7 |

**Prohibited transitions:**

| Transition | Why prohibited |
|---|---|
| EXITED → ACTIVE_ENTITLED directly | Must go through Re-entry/B2I (new service_instance_id). Prior customer_id preserved by Customer Management OS. |
| AT_RISK → ACTIVE_ENTITLED via single recharge | Doctrine #6: payment ≠ relationship restoration |
| Any → deterioration state from recharge behavior alone | Doctrine #31: recharge is always supporting, never primary |

### 5.4 Override Hierarchy

| Situation | Resolution |
|---|---|
| CUSTOMER_PAUSED + AT_RISK evidence | CUSTOMER_PAUSED wins — pause is customer's declared choice (#24) |
| AT_RISK + Fragile overlay | AT_RISK governs handoff; Fragile informs Retention effort tier |
| Deep Active + emerging Fragile evidence | Evidence-driven: if deterioration meets Fragile threshold, Fragile replaces Deep Active |

### 5.5 Closure-Direction Signals (defined per B6)

AT_RISK requires Fragile-tier deterioration evidence PLUS at least one closure-direction signal. These are the qualifying closure-direction signals:

| Signal | Source | Example |
|---|---|---|
| Sharp behavioral break | Continuity OS (recharge events) | >50% cadence shift from established baseline within 14 days post-incident (CP-RS-38) |
| Explicit closure-language captured verbatim | Support / Customer Interaction Log | "I'm done with this," "cancel my service," "I want to leave" — captured verbatim, not paraphrased |
| Escalated complaint without resolution | Recovery OS / Support Log | Complaint escalated + no resolution within SLA + customer re-contacted on same issue |
| Explicit dissatisfaction communication | Support / Customer Interaction Log | Structured complaint with specific service-level grievance (not general frustration) |

**Per Doctrine #20:** Customer verbal claim of deterioration is closure-direction context, NOT constituent deterioration evidence. Deterioration must independently trace to upstream OS emissions.

### 5.6 Confidence Behavior Over Time

| Classification | Under new evidence | Under silence |
|---|---|---|
| Fragile | Reinforced or cleared | Confidence decays → Unknown at ~180 days (freshness expiry) |
| AT_RISK | Reinforced or cleared via 30-day reversal (CP-RS-37) / Retention closure | Silence within reservation window = consistent with exit-trajectory. At expiry → EXITED via Closure OS. |
| CUSTOMER_PAUSED | Reaffirmed or cleared | 60-day staleness (CP-RS-33) → ACTIVE_ENTITLED + Unknown |
| Stable / Deep Active | Refreshed at CP-RS-32 cadence | Confidence declines; holds last with declining confidence |

### 5.7 AT_WATCH Observation Signal *(v1.2 — AMD-RS-09)*

AT_WATCH is a **new observation signal** — NOT a state classification. It does NOT appear in the state machine. It is a separate signal channel emitted by RS OS when concerning patterns are present but AT_RISK threshold has not been crossed.

**Emission criteria (ALL three must be present):**

| Criterion | Condition | Source |
|---|---|---|
| 1. Fragile-level signals | Signals that meet the Fragile overlay evidence model (§5.2) — but not the HARM tier alone; sustained pattern required | SQ Driver + Recovery OS |
| 2. Harm signals | At least one: above-threshold Recovery Debt, FAILED_RECOVERY_REENTRY, unresolved quality deterioration, sustained below-baseline throughput | SQ Driver / Recovery OS |
| 3. NO closure-direction signal | None of the 4 qualifying closure-direction signals (§5.5) present | Support / Continuity OS |

If ALL three: emit RELATIONSHIP_STATE_WATCH_SIGNAL (P1).

*(v1.3 note: AT_WATCH may also be triggered by the composite scoring rule in §6.5 — composite score ≥ CP-RS-COMPOSITE-WATCH-THRESHOLD but < CP-RS-COMPOSITE-AT_RISK-THRESHOLD → emit AT_WATCH signal. The above criteria and the composite rule are complementary pathways to AT_WATCH; either may independently trigger emission.)*

**If closure-direction signal arrives while AT_WATCH active:** AT_WATCH is not a path to AT_RISK. RS OS independently evaluates whether full AT_RISK evidence threshold is now met. AT_WATCH does NOT lower the AT_RISK evidence bar.

**AT_WATCH parameters:**

| Parameter | Default | Meaning |
|---|---|---|
| CP-RS-WATCH-SIGNAL-WINDOW (= CP-RS-16) | 14 days | Minimum duration of qualifying signals before AT_WATCH emitted |
| CP-RS-WATCH-MAX-DURATION (= CP-RS-41) | 45 days | Maximum duration AT_WATCH remains active without clearing |
| CP-RS-WATCH-CLEAR-WINDOW (= CP-RS-42) | 14 days | Sustained healthy signals (SQ = Healthy + zero Recovery Debt) required to clear AT_WATCH |
| CP-RS-WATCH-REEMISSION-INTERVAL (= CP-RS-43) | 60 days | Minimum interval before AT_WATCH re-emitted for same SI after prior expiry/clearance |

**AT_WATCH doctrine:**

> AT_WATCH must not become AT_RISK lite. The signal is emitted to enable passive monitoring — not to trigger intervention, retention campaigns, or posture escalation. Consumer obligations are strictly limited to: ARR OS = passive monitoring only (no RESOLVING case); CM OS = informational context. No other consumer may take intervention action based on AT_WATCH alone.

**Clearing AT_WATCH:**
- Active: sustained healthy window (SQ-Healthy + zero Recovery Debt for ≥ CP-RS-WATCH-CLEAR-WINDOW)
- Passive: AT_WATCH expires after CP-RS-WATCH-MAX-DURATION — no harm signals or escalation = natural expiry
- Escalation: if closure-direction signal arrives AND AT_RISK evidence threshold now met → AT_RISK classification replaces AT_WATCH (via standard RELATIONSHIP_STATE_CHANGED, not via AT_WATCH path)
- Re-emission: not before CP-RS-WATCH-REEMISSION-INTERVAL after expiry/clearance

---

## §6 — FACTS, SIGNALS & DECISION INPUTS

### 6.1 Evidence Sources (all event-grounded per Doctrine #19)

| Source System | Evidence provided | Classification use |
|---|---|---|
| SQ Driver | QUALITY_STATE_CHANGED (state, fault domain, confidence, duration, **severity**, restoration window) | Fragile trigger, AT_RISK (sustained degradation + closure signal), service-quality-rooted reason |
| Recovery OS | RECOVERY_CASE_STATE_CHANGED, FAILED_RECOVERY_REENTRY_DETECTED, Recovery Debt, compensation events | Fragile trigger, AT_RISK, trust-rooted reason |
| Continuity OS | CONTINUITY_STATE_CHANGED, recharge events, payment failures, payer anomalies, verification window responses | Payment-friction reason, Stable/Deep Active (patterns), supporting evidence |
| B2I OS | BOOKING_DROPPED (attribution), INSTALL_COMPLETED, booking history | Profile seed, install-quality context |
| Support / Customer Interaction Log | Pause declarations, closure requests, verbatim statements, structured complaints, escalation events | CUSTOMER_PAUSED evidence, closure-direction signals, complaint recurrence |
| Customer Management OS | Identity, household context, dark-data signals, PERSON_MEMORY_AVAILABLE (historical signals), HOUSEHOLD_LINKAGE_CHANGED | Context-shift evidence; longitudinal signal history across service instances |
| Closure OS | CLOSURE_INITIATED (closure-trajectory context), CLOSURE_CONFIRMED (terminal state; B1/B4 closure attribution) | EXITED state reflection (authored by Closure OS, reflected by RS OS per §5.1); closure attribution weighting (SERVICE_TRANSFER / TRIAL_NON_CONVERTED reduced weights) |
| At-Risk Resolution OS | ARR_CASE_OPENED, RESOLVING_STATE_CHANGED, CASE_VACATED_BY_SERVICE_TRANSFER (A5), CROSS_OS_FLAG_EMITTED (contradiction check) | RESOLVING state reflection (authored by ARR OS per §5.1); case vacate context (SERVICE_TRANSFER exclusion from negative evidence); contradiction-check commands |

**Note:** "Direct customer signals" are always consumed via a governed system (Support Log, Customer Interaction Log, Customer Management OS) — never as raw ungoverned input. This preserves event-grounding per Doctrine #19.

### 6.2 Prohibited Evidence (10 items, Doctrine #18)

1. Customer psychology / emotional state inference
2. NPS as classification input (audit-only per Doctrine #14)
3. Synthesized scores from any source
4. Subscription-thinking signals as primary (days-since-recharge alone, app-open alone)
5. Agent emotional interpretation or tone-flagging (Doctrine #13)
6. Demographic data as classification basis
7. Predictive model outputs (Doctrine #19)
8. Feedback loops from RS's own classification outputs
9. Non-traceable signals (cannot point to specific observable event)
10. Cohort-aggregate-derived individual classification

### 6.3 Recency Weighting

| Event age | Weight |
|---|---|
| 0-30 days | Full |
| 30-90 days | Declining (CP-RS-39: linear at V1) |
| 90-180 days | Minimal — recurrence detection only |
| >180 days | Does not contribute |

### 6.4 Reason Taxonomy (7 categories)

RS authors the reason CLASSIFICATION, not the underlying causal truth. SQ owns quality truth; Recovery owns recovery truth; Continuity owns continuity truth. RS classifies which reason category best explains the non-continuation pattern from the evidence available.

| Category | Evidence required |
|---|---|
| Service-quality-rooted | SQ sustained non-Healthy + temporal correlation with non-continuation |
| Payment-friction-rooted | Payment attempt failures from Continuity OS |
| Customer-pause | Explicit customer declaration via Support Log |
| Customer-completed-use | BOTH negative-absence (6 conditions) AND positive-evidence (≥1) |
| Trust-rooted | Observable integrity-break signatures from Recovery OS |
| Context-shift | External life-change evidence from Customer Management OS |
| Unknown (with required sub-type) | Insufficient evidence — honest default |

Multi-hypothesis emission: canonical primary (highest-confidence) + full distribution always emitted.

### 6.5 Multi-Signal Composite Scoring Rule for AT_RISK Classification *(v1.3 — AMD-RS-10)*

**Context:** RS OS correctly classifies single-dimension cases (clear SQ failure + closure signal). But for customers with multi-dimensional deterioration (outage count + recovery ticket count + continuity deterioration), no formal composite rule governed how these combine toward AT_RISK. Without this rule, multi-signal deterioration cases fall through the classification gap until a single signal individually crosses the threshold — by which point the customer may already be in closure trajectory.

**Governing decisions:** D-001 (deterioration may be concluded through objective harm thresholds without explicit customer expression); D-018B (objective evidence and governed thresholds — no NPS, no ML, no complaint volume alone); P2 (categories are doctrine, thresholds are parameters).

**Evidence categories (doctrine — governed by D-001 + D-018B, objective evidence only):**

| Category | Signal source | What is measured |
|---|---|---|
| Service outage count | SQ Driver: QUALITY_STATE_CHANGED (Unusable events) within CP-RS-COMPOSITE-WINDOW | Count of Unusable-severity events in window |
| Recovery ticket count | Recovery OS: RECOVERY_CASE_STATE_CHANGED — cases opened for this SI in window | Count of opened Recovery cases |
| Continuity deterioration | Continuity OS: payment failure count + recharge cadence deviation from established baseline | Measured deviation from individual baseline — not absolute level |

**Prohibited evidence (D-018B absolute exclusion):**
NPS scores, satisfaction scores, agent opinion, complaint volume alone, days-since-recharge alone (without baseline deviation), churn-probability score, ML-derived propensity. Any of these appearing in a composite score = INV-RS-13 + INV-RS-29 violation.

**Composite threshold rule:**
- Each evidence category contributes a score (0–1) based on count/severity relative to its threshold (SPR parameters)
- Composite score = weighted sum of category scores (weights = CP-RS-COMPOSITE-WEIGHT-* SPR parameters)
- **Composite score ≥ CP-RS-COMPOSITE-AT_RISK-THRESHOLD** → RS OS classifies AT_RISK (full classification, RELATIONSHIP_STATE_CHANGED emitted)
- **Composite score ≥ CP-RS-COMPOSITE-WATCH-THRESHOLD but < CP-RS-COMPOSITE-AT_RISK-THRESHOLD** → AT_WATCH signal (§5.7 / RELATIONSHIP_STATE_WATCH_SIGNAL emitted)
- **Composite score < CP-RS-COMPOSITE-WATCH-THRESHOLD** → no classification change from composite rule

**Evidence window:** CP-RS-COMPOSITE-WINDOW (default 60 days). Each category evaluated within the same window.

**Sudden severe multi-signal deterioration — AT_WATCH skip rule:**
If composite score ≥ CP-RS-COMPOSITE-AT_RISK-THRESHOLD on first evaluation with NO prior AT_WATCH active for this service_instance_id, RS OS emits AT_RISK directly — AT_WATCH is skipped. AT_WATCH is an observation signal for gradual accumulation (Fragile signal building over weeks). It is NOT a mandatory gate before AT_RISK. If multiple deterioration signals cross the composite threshold simultaneously (sudden multi-OS failure event), RS OS classifies AT_RISK immediately. A customer whose internet, recovery case, and continuity all fail at once should not wait in AT_WATCH observation.

**Traceability requirement (INV-RS-29):** Every AT_RISK classification from the composite rule must include in its evidence_summary: which categories contributed, their individual scores, and the composite total. Non-traceable composite classification = INV-RS violation per Doctrine #1 + INV-RS-29.

**Composite scoring parameters (§19):** CP-RS-COMPOSITE-WINDOW, CP-RS-COMPOSITE-AT_RISK-THRESHOLD, CP-RS-COMPOSITE-WATCH-THRESHOLD, CP-RS-COMPOSITE-WEIGHT-OUTAGE, CP-RS-COMPOSITE-WEIGHT-TICKET, CP-RS-COMPOSITE-WEIGHT-CONTINUITY, CP-RS-COMPOSITE-WEIGHT-NORMALIZATION-NOTE.

---

## §7 — PERSONALIZATION / CALIBRATION CONTRACT

### 7.1 What Can Be Calibrated

| Parameter | Calibrated by | Input |
|---|---|---|
| Fragile trigger thresholds | Operating data at V2 | Incident severity, recurrence patterns |
| Confidence decay rates | Operating data at V2 | Observed confidence-vs-audit-fidelity correlation (NOT outcome correlation) |
| Recency weighting function | Operating data at V2 | Linear → exponential if audit data justifies |
| Cadence-change threshold (CP-RS-36) | Operating data at V2 | V1 conservative default: >50% shift |

### 7.2 What Must NOT Be Calibrated Per Customer

- Classification thresholds — same for all (DEPENDENT weighting at consumer action layer, Doctrine #9)
- Evidence rules — same methodology
- Prohibited evidence list — doctrinally fixed
- Unknown governance — same epistemic commitment
- Constitutional doctrines — same for all

---

## §8 — INTERFACE CONTRACT

### 8.1 Reads-From

Per §6.1 evidence sources. All flows one-directional: upstream OSes → RS. No reverse flow.

**v1.2 additions and formal exclusions:**

| Source | Signal / Event | RS OS Use |
|---|---|---|
| CM OS | **IDENTITY_RESOLUTION_COMPLETED (A10)** | ***(v1.2 — AMD-CM-16)* INFORMATIONAL. SLA: governed by CP-CM-27 (2 hours per SPR). Update service_instance context. DEVICE_REPLACED is NOT identity change. Does NOT affect classification directly — person-identity context updated but relationship-state classification requires evidence from upstream OSes, not identity resolution alone.** |
| A15 source | **NPS_SCORE_RECEIVED (A15)** | **FORMALLY EXCLUDED (INV-RS-13). NPS is prohibited as RS OS classification input. This exclusion is permanent and doctrinal — Doctrine #14. RS OS is NOT a consumer of A15 in any routing context. NPS may be used by Constitution Steward for post-hoc calibration audit ONLY, never in the classification pipeline.** |

**Phase 1A / Phase 2 / Architecture v2.2 MANDATORY inputs *(v2.0 Step 6 — Jun 16 2026: absent from §8.1 prior to this pass; all MANDATORY in RR v2.3 but never back-propagated to OS §8.1)*:**

| Source | Signal / Event | RS OS Use |
|---|---|---|
| Closure OS | CLOSURE_INITIATED | MANDATORY. Closure process has begun for this SI. Mark SI as closure-trajectory in classification context. Do NOT auto-clear AT_RISK on CLOSURE_INITIATED alone — closure initiation ≠ relationship restoration. |
| Closure OS | CLOSURE_CONFIRMED | MANDATORY. SI is in EXITED terminal state. RS OS reflects EXITED as authored by Closure OS (§5.1 / §2.2 "reflected-not-authored"). Apply B1 closure_initiation_reason weighting: CP-RS-14/CP-RS-15 reduced weight for SERVICE_TRANSFER and EXTERNAL_LIFE_EVENT. Apply B4 trial_conversion_status: CP-RS-13 distinct lower weight for TRIAL_NON_CONVERTED. |
| CL OS | CONNECTION_CHANGED (A1) | MANDATORY. Physical connection changed for this SI. Process normally — no classification reset (Connection Change Continuity Doctrine, Architecture v2.2). Update connection context only. Continuity Doctrine: state is continuous across connection changes. |
| ARR OS | CASE_VACATED_BY_SERVICE_TRANSFER (A5) | MANDATORY. Open ARR case vacated due to service transfer — not due to genuine relationship deterioration. VACATED ≠ RESOLVED ≠ FAILED. Exclude this vacate signal from negative relationship evidence. SERVICE_TRANSFER vacate ≠ churn signal. |
| Continuity OS | TRIAL_WINDOW_EXPIRED_WITHOUT_RECHARGE (A7) | MANDATORY. Trial non-conversion event. Apply CP-RS-13 distinct lower evidence weight — trial non-conversion ≠ established-customer lapse. Do not classify as churn without additional evidence beyond this signal. |
| ARR OS | CROSS_OS_FLAG_EMITTED (event 36) | MANDATORY — conditioned on flag_type = CONTRADICTION_CHECK_REQUESTED only. Evaluate contradiction per D17 three-state contract; issue RELATIONSHIP_STATE_CORRECTED or maintain AT_RISK with documented evidence. (ARR OS v1.4 §4.3, AMD-ARR-10) |
| ARR OS | ARR_CASE_OPENED | MANDATORY. Note active ARR intervention case for this SI — do not reclassify solely on case-open. Case-open is evidence of active intervention, not independent classification evidence. RS OS does NOT author RESOLVING from this event alone. |
| ARR OS | RESOLVING_STATE_CHANGED | MANDATORY. RS OS reflects RESOLVING state as authored by ARR OS (§5.1 "operational state — authored by At-Risk Resolution OS"). RESOLVING is NOT independently inferred by RS OS. Update RESOLVING state evidence on receipt. |
| B2I OS (Architecture v2.2) | WORK_ORDER_CANCELLED (W1) | MANDATORY. SI was never activated. Remove SI from classification scoring pool immediately. No classification record survives for a NEVER_ACTIVATED SI — there is no relationship to classify. |
| CAEO enforcement layer | ENTITLEMENT_EXTENSION_APPLIED (I1) | MANDATORY. Suppress Fragile/AT_RISK re-evaluation for this activation event. ENTITLEMENT_EXTENSION_APPLIED = supply-side activation delay — NOT customer deterioration. Do NOT classify as negative relationship evidence (I17-I18 Contract v2.0 §6). |
| CM OS | PERSON_MEMORY_AVAILABLE | MANDATORY. Incorporate historical signals from prior SI history in classification evidence. Enables longitudinal pattern detection across service instances (§2.1 item 5). |
| CM OS | HOUSEHOLD_LINKAGE_CHANGED | MANDATORY. Update household context for this SI. Household composition change may affect relationship-state evidence interpretation. |

### 8.2 Writes-To (Semantic Event Contracts)

**RELATIONSHIP_STATE_CHANGED** *(v1.1 base; ESR B2 sync — correction metadata fields added)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Relationship-State OS |
| Semantic guarantee | The canonical relationship-state classification for this service instance has changed based on cross-OS evidence integration under doctrinal discipline. This is an interpretation, not operational truth, but carries canonical authority within its evidentiary domain (Doctrine #22). Consumers use confidence tier + evidence summary to determine action per their own thresholds (Doctrine #2). |
| Idempotency key | service_instance_id + classification_version + evidence_set_hash |
| Version | 1.1 (ESR B2: correction metadata fields added) |
| Replay behavior | Safe — idempotent per key. Same evidence set always produces same classification under same doctrine version. |
| Correction event | RELATIONSHIP_STATE_CORRECTED (see below) |
| Required payload | service_instance_id, relationship_state (5 values), overlay (4 values incl. none), confidence (H/M/L), evidence_summary, classification_version, evidence_set_hash, classified_at, last_evaluated_at, **correction (boolean — default false)** |
| Required when state = Unknown | unknown_subtype (INSUFFICIENT-DATA / AMBIGUOUS / CONFLICTED-HYPOTHESES) |
| Optional payload | DEPENDENT_flag (passthrough), multi_hypothesis_distribution, tenure_days, **corrected_from (enum — REQUIRED when correction=true)**, **correction_reason (free text max 500 chars — REQUIRED when correction=true)** |
| Consumer list | Continuity OS (posture), At-Risk Resolution OS (intervention), Recovery OS (effort calibration), Customer Closure OS (context), CM OS (INFORMATIONAL — person-level classification history; stored, not acted on), Support tools (context), Analytics |

*(B2 ESR sync: correction, corrected_from, correction_reason added as optional fields — present only on corrective re-classifications. Enables consumers to detect and act on classification corrections without waiting for RELATIONSHIP_STATE_CORRECTED. CM OS added to consumer list — CM OS v1.3 §8.1 reads-from table explicitly lists RELATIONSHIP_STATE_CHANGED.)*

---

**REASON_CLASSIFICATION_EMITTED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Relationship-State OS |
| Semantic guarantee | RS has classified the reason for non-continuation per 7-category taxonomy. Canonical primary = highest-confidence hypothesis. Full distribution always emitted. RS authors the reason classification, not the underlying causal truth. |
| Idempotency key | service_instance_id + classification_version + evidence_set_hash |
| Required payload | service_instance_id, canonical_primary, multi_hypothesis_distribution, confidence_per_category, classified_at |
| Consumer list | Continuity OS, At-Risk Resolution OS, Customer Closure OS, Analytics, CM OS (INFORMATIONAL — classification reason stored in person-level history; not acted on) |

---

**RELATIONSHIP_STATE_CORRECTED** *(v1.2: correction_urgency and SLA added — AMD-RS-07; v1.3: propagation verification extended — 1D.8)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Relationship-State OS |
| Semantic guarantee | A prior classification has been overturned by audit finding, upstream evidence revision, or freshness expiry. The corrected classification replaces the prior for all consumer purposes from effective_from onwards. Prior classification is preserved in audit trail. |
| Idempotency key | service_instance_id + correction_id |
| Version | 1.2 (v1.2: correction_urgency + sla; v1.3: named mandatory consumers for propagation) |
| Required payload | service_instance_id, previous_state, previous_overlay, corrected_state, corrected_overlay, correction_reason (audit_finding / evidence_revision / freshness_expiry), source_audit_id or source_event_id, effective_from, corrected_at, **correction_urgency (EXPEDITED / STANDARD)**, **correction_sla_hours (CP-RS-26: 12h for EXPEDITED / CP-RS-27: 48h for STANDARD)**, **propagation_deadline (corrected_at + correction_sla_hours)** |
| Optional payload | **previous_classification_impact** (what actions were taken based on wrong classification — helps consumers reverse) |
| Consumer list | All consumers of RELATIONSHIP_STATE_CHANGED + Constitution Steward (audit trail) |

**Correction urgency rules (AMD-RS-07):**

| Scenario | Urgency | SLA | Rationale |
|---|---|---|---|
| AT_RISK wrongly classified → customer being contacted by Retention | EXPEDITED | 12 hours (CP-RS-26) | Active harm; intervention is running on wrong premise |
| CUSTOMER_PAUSED wrongly cleared → Continuity OS resumed active contact | EXPEDITED | 12 hours (CP-RS-26) | Customer's declared pause being violated |
| Classification used in active Closure OS proceedings incorrectly | EXPEDITED | 12 hours (CP-RS-26) | Closure machinery may be operating on wrong state |
| Historical correction (no active harm) | STANDARD | 48 hours (CP-RS-27) | Audit integrity; no active wrong posture |
| Freshness expiry | STANDARD | 48 hours (CP-RS-27) | Routine maintenance correction |

**Propagation verification (AMD-RS-08; v1.3 — 1D.8 extension):**

After emitting RELATIONSHIP_STATE_CORRECTED, RS OS verifies consumer propagation within the correction SLA:

| Consumer tier | Consumers | Propagation requirement |
|---|---|---|
| **Mandatory operational** | **ARR OS, Continuity OS, CM OS** | **Must propagate (posture/state update) within applicable SLA (EXPEDITED: 12h / CP-RS-26; STANDARD: 48h / CP-RS-27). Failure to propagate within SLA = CORRECTION_SLA_BREACH emitted and Satyam-designated escalation path triggered.** |
| Async | Analytics, reporting consumers | May process asynchronously. Do NOT block correction close. SLA breach is NOT triggered by async consumer delay. |

- Method: RS OS checks that each mandatory consumer's next relevant emission reflects the corrected state within the SLA window
- On SLA breach by any mandatory consumer: emit CORRECTION_SLA_BREACH + escalate to Satyam-designated escalation path
- Correction close (RS OS side) is NOT gated on async consumer acknowledgment

---

**CORRECTION_SLA_BREACH** *(v1.2 — new event, AMD-RS-08)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Relationship-State OS |
| Semantic guarantee | A mandatory operational consumer has not propagated a RELATIONSHIP_STATE_CORRECTED event within the applicable SLA. A potentially wrong posture or action is still in effect based on the overturned classification. Requires investigation. |
| Idempotency key | correction_id + consumer_id + breach_detected_at |
| Version | 1.0 |
| Required payload | correction_id, service_instance_id, consumer_id (which consumer breached SLA), correction_urgency, sla_hours, breach_detected_at, elapsed_since_correction, last_known_consumer_emission_at |
| Consumer list | Constitution Steward (MANDATORY — breach investigation), Analytics |

---

**RELATIONSHIP_STATE_WATCH_SIGNAL (P1)** *(v1.2 — new event, AMD-RS-09)*

| Field | Value |
|---|---|
| Event class | SYSTEM_ALERT (ESR v2.3 canonical — corrected from OS-spec local "FACT" at Step 4A) |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Relationship-State OS |
| Epistemic status | Observation signal — weaker than classification. NOT a state transition. Does NOT appear in RELATIONSHIP_STATE_CHANGED. Separate signal channel. |
| Semantic guarantee | RS OS has observed Fragile-level signals + harm signals below AT_RISK threshold without closure-direction (or composite score in AT_WATCH band per §6.5). This is NOT a classification — it is a governed observation signal for passive monitoring only. Consumers must NOT use this signal to initiate intervention, campaigns, or posture escalation. |
| Idempotency key | service_instance_id + signal_version + observed_at |
| Version | 1.0 |
| Required payload | service_instance_id, signal_type (AT_WATCH), harm_signals_summary, fragile_evidence_summary, watch_window_active_since, expected_expiry_at (observed_at + CP-RS-WATCH-MAX-DURATION), signal_version, observed_at |
| Optional payload | recovery_debt_current, last_quality_state, last_recovery_case_state, composite_score (if triggered via AMD-RS-10 composite rule) |
| Consumer list | **ARR OS: MANDATORY passive monitoring only. MUST NOT open RESOLVING case. MUST NOT initiate intervention or customer contact. Observe and monitor only.** **CM OS: INFORMATIONAL. Context for communications — do not change communication posture.** |

### 8.3 Write-Back Prohibition

RS never writes to: SQ Driver (Doctrine #25), Recovery OS, Continuity OS posture, any customer-facing surface (Doctrine #8), its own classification pipeline.

---

## §9 — REQUIRED OUTPUTS & DEPENDENCIES

### 9.1 Required Outputs

| # | Output |
|---|---|
| 1 | Canonical relationship-state classification per service_instance_id (5 states + 3 overlays + confidence + evidence summary) |
| 2 | 7-category reason classification with multi-hypothesis emission |
| 3 | Unknown emission with REQUIRED sub-type |
| 4 | Correction emissions with urgency + SLA when prior classifications overturned |
| 5 | Classification fidelity audit artifacts (traceable evidence trails) |
| 6 | Quarterly SQ–RS visibility-gap forum output (per G5: review Unknown-AMBIGUOUS cases >30 days, produce SQ visibility gaps / customer complexity cases / emission gap lists) |
| 7 | *(v1.2)* AT_WATCH observation signals (RELATIONSHIP_STATE_WATCH_SIGNAL P1) with harm evidence summary and watch parameters |
| 8 | *(v1.2)* CORRECTION_SLA_BREACH notifications when mandatory consumers don't propagate corrections within SLA |
| 9 | *(v1.3)* Composite scoring trace in AT_RISK classification records — category scores, weights, composite total (AMD-RS-10 / INV-RS-29) |

### 9.2 Required Dependencies

| # | Dependency | Owned by | Minimum requirements |
|---|---|---|---|
| 1 | SQ Driver canonical emission (including severity per G3) | SQ Driver Owner | STATE + FAULT_DOMAIN + CONFIDENCE + SEVERITY + DURATION |
| 2 | Recovery OS case state + Recovery Debt + Failed Re-entry | Recovery OS Owner | Case state + debt value + re-entry detection |
| 3 | Continuity OS state + recharge events + payment failures | Continuity OS Owner | State changes + payment event stream |
| 4 | Issue Classification Layer | Neutral infrastructure (Engineering + Architecture) | Must classify complaints before RS processing. Minimum schema: complaint_id, service_instance_id, classification (quality/billing/education/recovery/unknown), confidence, classified_at. RS consumes quality-classified and recovery-classified complaints. Layer is authoritative for routing; advisory for sub-classification. |
| 5 | Constitution Steward audit function | Constitution Steward (Founder acting; Dhruv designated) | Independent from RS Owner. Three-layer structure per Doctrine #32. |
| 6 | Support / Customer Interaction Log | Support infrastructure | Structured observable capture: complaint events, escalation events, verbatim closure-language, pause declarations |
| 7 | *(v1.2)* CM OS | CM OS Owner | IDENTITY_RESOLUTION_COMPLETED (A10) — service_instance identity context |

---

## §10 — CONFLICT RESOLUTION

### 10.1 Operational Truth vs Classification

Operational truth (SQ Healthy, recharge happened, Recovery case closed) COEXISTS with classification (Fragile, AT_RISK). Divergence is information, not contradiction. (Doctrine #28)

### 10.2 Conflicting Evidence

Multi-hypothesis emission preserves conflict. Artificial resolution prohibited. Canonical primary = highest-confidence hypothesis. Conflict reduces overall confidence. Sustained conflict (>30 days) → escalate to Constitution Steward.

### 10.3 Consumer Disagreement

Consumer disagreement ≠ classification invalidation. Mandatory floors non-negotiable. Persistent structural disputes → Owner forum. (Doctrine #2)

---

## §11 — METRICS & FALSIFICATION

### 11.1 Metric Architecture

| Category | Metric | Role |
|---|---|---|
| **OS integrity (governing)** | **Classification fidelity** — ~1% quarterly sample, two-question audit test | Governs RS health |
| Anti-Goodhart pair 1 | Unknown share floor | Prevents fidelity inflation via under-classification |
| Anti-Goodhart pair 2 | Per-classification false-positive rate | Prevents fidelity inflation via threshold lowering |
| **No business outcome metric** | Retention, recharge, NPS, LTV explicitly excluded | Doctrine #30 |

### 11.2 Unknown Governance Metrics

| Metric | V1 projection | Interpretation |
|---|---|---|
| Unknown share | 60-70% | >80% = evidence pipeline issues. <50% = suspicious over-classification. |
| Unknown sub-type distribution | Mostly INSUFFICIENT-DATA | AMBIGUOUS rising = system signal (escalate to visibility-gap forum) |
| Unknown decline trajectory | Maturity curve, NOT KRA | Faster-than-band = corruption signal (Doctrine #37) |

### 11.3 Architecture Falsification (strengthened)

| Failure mode | Detection signature | Required response |
|---|---|---|
| Growth-pressure KRA capture | Outcome metrics in RS KRAs; threshold changes correlate with board cycles | Constitution Steward investigation + threshold rollback |
| Support-tool vocabulary leak | Classification terms in customer-facing scripts | Freeze affected tooling + retrain |
| Churn-scorer creep | Model output in classification pipeline | Immediate pipeline block + audit |
| Dashboard action drift | Low-confidence AT_RISK in "intervention candidate" queues | Disable queue + Constitution Steward review |
| Threshold drift | Parameter changes driven by outcome improvement | Rollback to last audited threshold version |
| Unknown suppression | Unknown declining faster than evidence accumulation | Constitution Steward investigation via threshold change log |
| Non-traceable classifications | >20% of non-Unknown classifications fail Doctrine #1 trace | Classification pipeline review + suspend non-traceable emissions |
| Consumer non-compliance | AT_RISK handoff ignored, CUSTOMER_PAUSED overridden | Escalate to Constitution Steward + Owner review |

---

## §12 — INVARIANTS

| Code | Name | Rule |
|---|---|---|
| INV-RS-01 | Traceability | Every classification reconstructable from constituent evidence within freshness bounds. Non-traceable = illegitimate. (Doctrine #1) |
| INV-RS-02 | Fidelity-Not-Outcomes | RS optimizes classification fidelity. NEVER optimizes downstream outcomes. (Doctrine #29) |
| INV-RS-03 | No-Outcome-KRAs | Retention rate, recharge rate, NPS, LTV explicitly excluded from RS KRAs/dashboards/OKRs. (Doctrine #30) |
| INV-RS-04 | Single-Recharge-Does-Not-Clear-AT_RISK | AT_RISK clears via Retention workflow OR 30-day sustained reversal (CP-RS-37). (Doctrine #6) |
| INV-RS-05 | Evidence-Asymmetry | Clearing requires positive counter-evidence ≥ initial classification strength. (Doctrine #4) |
| INV-RS-06 | No-Recharge-As-Primary-Trigger | Recharge behavior is always supporting, never primary. (Doctrine #31) |
| INV-RS-07 | Event-Grounded-Evidence | ML, propensity scores, statistical inference prohibited as evidence. (Doctrine #19) |
| INV-RS-08 | Internal-Classification | Classifications never in customer-visible tooling, scripts, or templates. (Doctrine #8) |
| INV-RS-09 | SQ-Independence | SQ never reads from RS. One-directional absolute. (Doctrine #25) |
| INV-RS-10 | No-Self-Consumption | RS cannot consume its own outputs as inputs. |
| INV-RS-11 | Unknown-Is-Honest | High Unknown = discipline, not failure. Pressure to reduce = corruption signal. (Doctrine #34) |
| INV-RS-12 | Anti-Subjective-Evidence | Agent emotional interpretation, tone-flagging, sentiment prohibited. (Doctrine #13) |
| INV-RS-13 | NPS-Audit-Only | NPS prohibited as input; permitted for post-hoc calibration only. (Doctrine #14) |
| INV-RS-14 | CUSTOMER_PAUSED-Never-Overridden | No active override. Safety valve = staleness only. (Doctrine #24) |
| INV-RS-15 | Deep-Active-No-Authority | Does NOT authorize aggressive contact, premium treatment, or pressure. (Doctrine #11) |
| INV-RS-16 | Audit-Independence | RS Owner cannot self-audit, self-approve thresholds, or own audit function. (Doctrine #32) |
| INV-RS-17 | Prohibited-Evidence-Fixed | Adding inputs requires Constitution Steward review + anti-corruption analysis. (Doctrine #18) |
| INV-RS-18 | Overlays-Mutually-Exclusive | Exactly one overlay per service_instance. |
| INV-RS-19 | Dashboard-Salience | Confidence tier must have equal visual salience to classification in all interfaces. UX de-emphasis prohibited. (Doctrine #17 Sub-Clause) |
| INV-RS-20 | EXITED-Reflected-Not-Authored | RS reflects EXITED from Customer Closure OS. RS does not author terminal states. |
| INV-RS-21 | ACTIVE_ENTITLED-Is-Default-Not-Health | ACTIVE_ENTITLED asserts absence of contrary evidence, NOT relationship health. |
| INV-RS-22 | AT_WATCH Is Not A State | RELATIONSHIP_STATE_WATCH_SIGNAL (P1) is a separate signal channel. AT_WATCH must NEVER appear in RELATIONSHIP_STATE_CHANGED, must NEVER be referenced in state transition tables, and must NEVER lower the AT_RISK evidence bar. (AMD-RS-09, v1.2) |
| INV-RS-23 | AT_WATCH Does Not Authorize Intervention | No consumer may initiate retention campaigns, intervention workflows, RESOLVING case, or posture escalation based solely on AT_WATCH signal. ARR OS = passive monitoring only. CM OS = informational. Any other action = doctrine violation. (AMD-RS-09, v1.2) |
| INV-RS-24 | AT_WATCH Cannot Self-Escalate | AT_WATCH cannot autonomously escalate to AT_RISK. Escalation to AT_RISK requires independent evidence meeting the full AT_RISK threshold (Fragile evidence + closure-direction signal, or composite score ≥ CP-RS-COMPOSITE-AT_RISK-THRESHOLD), evaluated independently of AT_WATCH. (AMD-RS-09, v1.2) |
| INV-RS-25 | Correction Urgency Mandatory | All RELATIONSHIP_STATE_CORRECTED emissions MUST include correction_urgency (EXPEDITED/STANDARD). Undeclared urgency defaults to EXPEDITED for safety. (AMD-RS-07, v1.2) |
| INV-RS-26 | Correction Propagation Verified | RS OS MUST verify mandatory operational consumer propagation of RELATIONSHIP_STATE_CORRECTED within correction SLA. Mandatory consumers: ARR OS, Continuity OS, CM OS. Failure to track = AMD-RS-08 breach + Satyam-designated escalation. (AMD-RS-08, 1D.8, v1.2/1.3) |
| INV-RS-27 | NPS Formally Excluded | A15 NPS_SCORE_RECEIVED is FORMALLY EXCLUDED as RS OS input. This exclusion is permanent, doctrinal (Doctrine #14), and may NOT be overridden by any business or operational directive. NPS is audit-only for Constitution Steward post-hoc calibration. (INV-RS-13 reinforcement, v1.2) |
| INV-RS-28 | Identity Resolution Context Only | IDENTITY_RESOLUTION_COMPLETED (A10) consumed by RS OS for service_instance context update only (SLA: CP-CM-27 / 2 hours). Identity change does NOT trigger classification change — classification is evidence-driven, not identity-driven. (AMD-CM-16, v1.2) |
| INV-RS-29 | Composite Score Traceability | Every AT_RISK or AT_WATCH classification derived via the §6.5 composite scoring rule MUST include in its evidence_summary: the individual category scores, their weights, and the composite total. Non-traceable composite classification violates Doctrine #1 (Traceability Doctrine). Classification record without composite trace is invalid. (AMD-RS-10, v1.3) |

---

## §13 — TRADE-OFFS

| Code | Trade-Off | Chosen | Why Acceptable |
|---|---|---|---|
| TRD-RS-01 | Hybrid authority vs pure classification | Hybrid | Limits blast radius; shared vocabulary + consumer-owned thresholds |
| TRD-RS-02 | Asymmetric clearing | Harder to clear than classify | Wrong-Stable on Fragile > wrong-Fragile on Stable |
| TRD-RS-03 | High Unknown at V1 | ~60-70% Unknown | Honest uncertainty > fake certainty in sparse PayG |
| TRD-RS-04 | No business outcome metrics | Fidelity only | Outcome metrics corrupt to retention intelligence |
| TRD-RS-05 | Overlays mutually exclusive | One per service_instance | Clarity > flexibility |
| TRD-RS-06 | Belief primitive rejected | Confidence-bearing interpretations | More disciplined than "belief" |

---

## §14 — STRUCTURAL ASSUMPTIONS

| Code | Assumption | Detail |
|---|---|---|
| ASM-RS-01 | SQ Driver with severity emission | G3 change request filed. Without severity, Fragile trigger model loses precision. |
| ASM-RS-02 | Recovery OS emitting Recovery Debt + Failed Re-entry | Core Fragile/AT_RISK evidence. |
| ASM-RS-03 | Continuity OS emitting recharge events + state changes | Supporting evidence for patterns. |
| ASM-RS-04 | Support captures structured observables | V1 requires structured complaints, escalation events, verbatim closure-language. Sparse capture → high Unknown. |
| ASM-RS-05 | Constitution Steward audit function independent | Three-layer per Doctrine #32. Without this, fidelity is self-assessed. |
| ASM-RS-06 | Consumers respect mandatory floors | Medium+ AT_RISK → handoff. Without compliance, classifications have no force. |

---

## §15 — FAILURE MODES & ROLLBACK

| Code | Failure | Required response (concrete, not "review") |
|---|---|---|
| FM-RS-01 | Threshold drift toward outcomes | Rollback threshold to last audited version. Constitution Steward reviews threshold change log. Quarterly Audit Forum examines. |
| FM-RS-02 | Support-tool vocabulary leak | Freeze affected tooling immediately. Retrain support team. Constitution Steward reviews tool design. |
| FM-RS-03 | Churn-scorer feeding pipeline | Immediate pipeline block (technical enforcement). Audit all classifications produced during contaminated period. Constitution Steward investigation. |
| FM-RS-04 | Low-confidence AT_RISK in action queues | Disable queue immediately. Constitution Steward reviews dashboard/tool design per Doctrine #21 Sub-Clause. |
| FM-RS-05 | Unknown suppression pressure | Communicate Doctrine #34 to all stakeholders. Constitution Steward investigates threshold change log for suspicious Unknown decline. Rollback if justified. |
| FM-RS-06 | Non-traceable classifications | Suspend non-traceable emissions. Classification pipeline review. Audit all non-traceable cases. Retract illegitimate classifications via RELATIONSHIP_STATE_CORRECTED. |
| FM-RS-07 | Consumer ignores mandatory AT_RISK handoff | Escalate to Constitution Steward + Owner review. If persistent → structural dispute forum. |
| FM-RS-08 | Founder-as-Steward concentration | Four mitigations per Doctrine #32 Sub-Clause. |
| FM-RS-09 | AT_WATCH used as pre-intervention signal (INV-RS-23 violated) | Immediately block consumer action. Investigate which consumer is using AT_WATCH incorrectly. Retract any intervention triggered by AT_WATCH alone. Constitution Steward investigation. |
| FM-RS-10 | AT_WATCH silently escalated to AT_RISK in pipeline (INV-RS-24 violated) | Block auto-escalation logic. All AT_RISK classifications arising from AT_WATCH path must be audited — do they independently meet AT_RISK evidence threshold? Those that don't: retract via RELATIONSHIP_STATE_CORRECTED (EXPEDITED). |
| FM-RS-11 | CORRECTION_SLA_BREACH not emitted — mandatory consumer never propagates | Correction is ineffective; wrong posture persists. Investigate propagation verification logic. Suspend affected consumer's classification consumption until propagation confirmed. |
| FM-RS-12 | AT_WATCH driving dashboard action drift | Audit all dashboards showing AT_WATCH signal. Any "intervention candidate" queue based on AT_WATCH = disable immediately. |
| FM-RS-13 | Composite score AT_RISK classification missing evidence trace (INV-RS-29 violated) | Classification is non-reconstructable. Retract and re-evaluate with full tracing. Audit all composite-path classifications in the last 30 days. |
| FM-RS-14 | Prohibited evidence (NPS / ML score) appears in composite scoring input | INV-RS-13 + INV-RS-29 compound violation. Reject classification. Remove prohibited input from pipeline. Constitution Steward investigation. |
| FM-RS-15 | Correction SLA breach for mandatory consumer not escalated to Satyam path | Wrong posture persists without oversight. Investigate escalation routing. Manually escalate to Satyam-designated path immediately. |

---

## §16 — FEEDBACK LOOPS

### Participates In

| Loop | RS Role |
|---|---|
| SQ + Recovery + Continuity evidence → RS classification | Primary flow |
| RS → Continuity posture | Posture input |
| RS → Retention intervention | AT_RISK trigger |
| RS → Recovery effort calibration | Fragile → higher effort |
| RS Unknown-AMBIGUOUS → visibility-gap forum | SQ blind spot detection |

### Does NOT Participate In

| Loop | Why |
|---|---|
| RS → SQ quality truth | Doctrine #25 |
| RS → outcome metrics | Doctrine #30 |
| RS → own inputs | No self-consumption |

---

## §17 — DEFERRED DECISIONS

### 17.1 Build-Blocking

| Decision | Owner |
|---|---|
| SQ Driver severity-emission (G3) | SQ Driver Owner |
| Support structured-observable capture infrastructure | Engineering + Support lead |
| Audit playbook (6-point minimum per G2) | Constitution Steward + audit team |
| Parameter registry (auditable, version-tracked) | Engineering |

### 17.2 Launch-Blocking

| Decision | Owner |
|---|---|
| Consumer obligation cascade to Continuity/Recovery/Retention specs | RS Owner + consumer OS Owners |
| Dashboard/tooling design review for Doctrine #21 + #17 compliance | Constitution Steward |
| First Quarterly Audit Forum scheduled within 60 days of V1 ship | Constitution Steward |
| Satyam-designated escalation path definition *(v1.3)* | Satyam |

### 17.3 Post-Launch Tunable

| Decision | Owner |
|---|---|
| Confidence calibration from operating data | RS Owner + Steward review |
| Recency decay (linear → exponential) | RS Owner |
| Fragile → Softened mandatory at V2 | Continuity Owner |
| DEPENDENT-weighting at consumer layer | Consumer OS Owners |
| AT_WATCH calibration from operating data *(v1.2)* | RS Owner |
| Composite scoring initial thresholds calibration *(v1.3)* | RS Owner |

### 17.4 Future-OS Dependency

| Decision | Owner |
|---|---|
| Pause-as-product V2 (G6) | Dhruv |
| Household-truth / Role 8 (G7) | Architectural leadership |
| Cross-service classification (G8) | Founder on second-service decision |
| Per-device classification (G9) | SQ Owner (telemetry prerequisite) |
| RESOLVING → EXITED mechanics (G11) | Closure OS + At-Risk Resolution OS coordination |

---

## §18 — VERSION HISTORY

| Version | Date | Key Changes |
|---|---|---|
| v1.0 | May 19, 2026 | Initial spec from questionnaire (1,690 lines, 38 doctrines). |
| v1.1 | May 19, 2026 | Hardened from consultant review (16 points) + self-audit (8 additional). 27 total fixes: ACTIVE_ENTITLED redefined as default-not-health. State transitions tightened per doctrine. EXITED reflected not authored. RECOVERING renamed to RESOLVING. Correction event (RELATIONSHIP_STATE_CORRECTED) added. Idempotency keys strengthened (evidence_set_hash). Outcome-correlation language removed. Consumer obligation matrix added. Fragile severity tiers specified. Exit-direction signals defined. Unknown sub-type required. Tenure-aware confidence modifier added. V1 implementation gates added. TBD parameters resolved. Rollback responses hardened. Kill test strengthened (7 falsification conditions). Issue Classification Layer minimum schema defined. INV-RS-19–21 added. Rename cascade: CP-CH→CP-RS; Retention OS→At-Risk Resolution OS; RETENTION_ACTIVE→RESOLVING. **LOCKED.** |
| **v1.2** | **June 8, 2026** | **Roll-in — Gate A GO (Satyam). §4.1: four-tier entity hierarchy + product_id (AMD-EH). §5.7 new: AT_WATCH observation signal — Fragile + harm signals below AT_RISK threshold + NO exit-direction → emit P1 RELATIONSHIP_STATE_WATCH_SIGNAL. Governed separately from states. ARR OS passive monitoring only, CM OS informational. §8.1: A10 IDENTITY_RESOLUTION_COMPLETED consumed (SLA: CP-CM-27 / 2 hours, AMD-CM-16); A15 NPS_SCORE_RECEIVED formally recorded as EXCLUDED (INV-RS-13/Doctrine #14). §8.2: P1 RELATIONSHIP_STATE_WATCH_SIGNAL (new event); RELATIONSHIP_STATE_CORRECTED v1.1 — correction_urgency (EXPEDITED/STANDARD), correction_sla_hours, propagation_deadline (AMD-RS-07); CORRECTION_SLA_BREACH new event (AMD-RS-08). INV-RS-22–28. FM-RS-09–12. CP-RS-14–19. Locked by Satyam — Gate A GO (8 Jun 2026).** |
| **v1.3** | **June 11, 2026** | **Phase 1D + Phase 2 roll-in. §6.5 NEW: Multi-Signal Composite Scoring Rule — weighted composite of service outage count (SQ), recovery ticket count (Recovery OS), and continuity deterioration governs AT_RISK and AT_WATCH thresholds for multi-dimensional cases. AT_WATCH skip rule for sudden severe multi-signal deterioration. Prohibited evidence confirmed: NPS, ML, complaint-volume-alone, days-since-recharge-alone. §8.2: correction propagation verification extended — mandatory consumers named (ARR OS, Continuity OS, CM OS); Satyam-designated escalation path on SLA breach; Analytics = async/non-blocking (1D.8). §19: CP-RS-14 alias = CP-RS-26 (EXPEDITED correction SLA); CP-RS-15 alias = CP-RS-27 (STANDARD correction SLA); ARR OS intervention hold gated on these windows (1D.7). CP-RS-COMPOSITE-* 7 params. INV-RS-29. FM-RS-13–15. Locked June 11, 2026.** |
| **v1.4** | **June 12, 2026** | **Exit→Closure rename cascade. "exit-direction" → "closure-direction" throughout. "exit-language" → "closure-language". "Customer Exit OS" → "Customer Closure OS". "Exit OS" → "Closure OS". Footer and version history defects deferred to v2.0 consolidation.** |
| **v2.0** | **June 15, 2026** | **OS consolidation. v1.1 base + v1.2 + v1.3 additions + v1.4 rename pass integrated into single authoritative file. Defects fixed: v1.4 version row added (D-01); cross-OS deps table updated to RS OS v2.0 (D-02); §19 reconciliation warning note removed, clean params table written (D-03); INV-RS-28 corrected to CP-CM-27 / 2 hours (D-04). Step 4C complete: §19 canonicalized to SPR v2.8 IDs. OS-spec local CP-RS-01–13 renumbered to CP-RS-28–40; AT_WATCH duration/clearance/re-emission IDs CP-RS-17/18/19 renumbered to CP-RS-41/42/43 (SPR CP-RS-17–19 reserved for harm signals). 13 body inline refs updated (incl. §5.2 CP-RS-01→CP-RS-28 found in Step 4C check). Composite scoring Q3 open (§19.3). SPR updated to v2.8 (254 params, Section 5.4 added). Step 4D complete: 9 body locations given SPR ID anchors (CP-RS-37×3, CP-RS-26/27×4, CP-RS-35, CP-RS-33). Step 5 finding: line 182 '60-day rolling window' (Fragile medium-severity recurrence) unregistered tunable — flagged for SPR amendment. **Step 6 (Jun 16 2026 — Post-Consolidation Registry Audit): 15 gaps resolved. 6A (3): correction field moved from Optional to Required payload in RELATIONSHIP_STATE_CHANGED §8.2 (ESR wins — field always present, default false); REASON_CLASSIFICATION_EMITTED ESR consumer list updated to add CM OS INFORMATIONAL (was in OS + RR but not ESR); P1 RELATIONSHIP_STATE_WATCH_SIGNAL ESR idempotency key corrected to signal_version + observed_at (OS wins). 6B (12): §8.1 rows added for CLOSURE_INITIATED, CLOSURE_CONFIRMED, A1 CONNECTION_CHANGED, A5 CASE_VACATED_BY_SERVICE_TRANSFER, A7 TRIAL_WINDOW_EXPIRED, CROSS_OS_FLAG_EMITTED, ARR_CASE_OPENED, RESOLVING_STATE_CHANGED, W1 WORK_ORDER_CANCELLED, I1 ENTITLEMENT_EXTENSION_APPLIED, PERSON_MEMORY_AVAILABLE, HOUSEHOLD_LINKAGE_CHANGED — all MANDATORY in RR v2.3 but absent from §8.1 (root cause: §8.1 written in v1.1 before Phase 1A/2 events). 6C: clean.** |

### Cross-OS Version Dependencies

| This OS | Requires |
|---|---|
| RS OS v2.0 | SQ Driver v1.1 (QUALITY_STATE_CHANGED with severity) |
| RS OS v2.0 | Recovery OS v2.0 (case state + Recovery Debt + Failed Re-entry; RECOVERY_CASE_STATE_CHANGED for composite scoring) |
| RS OS v2.0 | Continuity OS v1.3 (state + recharge events + payment failures; continuity deterioration for composite scoring) |
| RS OS v2.0 | B2I OS v3.3 (booking history + install context) |
| RS OS v2.0 | Constitution Steward audit function |
| RS OS v2.0 | CM OS v1.3 (IDENTITY_RESOLUTION_COMPLETED A10 — SLA: CP-CM-27 / 2 hours) |
| RS OS v2.0 | ESR v2.3 (RELATIONSHIP_STATE_WATCH_SIGNAL P1 schema; CORRECTION_SLA_BREACH schema) |
| RS OS v2.0 | ARR OS v1.4 (MANDATORY passive monitoring only on P1 AT_WATCH; mandatory correction propagation consumer) |

---

## §19 — PARAMETERS & THRESHOLDS

*(Canonicalized at RS OS v2.0 Step 4C — 15 Jun 2026. All IDs are SPR v2.8 canonical. Engineers use SPR v2.8 as the single source of truth. OS-spec local IDs CP-RS-01–13 (§19 v1.1) collided with SPR canonical CP-RS-01–13; OS-spec IDs renumbered to CP-RS-28–40. OS-spec AT_WATCH duration/clearance/re-emission IDs CP-RS-17/18/19 collided with SPR CP-RS-17/18/19; renumbered to CP-RS-41/42/43.)*

### §19.1 — SPR canonical parameters used by this OS

| SPR ID | Name | V1 Default | Range | Unit | Status | OS Body Reference |
|---|---|---|---|---|---|---|
| **CP-RS-01** | Minimum evidence count — FRAGILE | 2 | 1–4 | count | LOCKED | §4.x evidence gate |
| **CP-RS-02** | Minimum evidence count — AT_RISK | 3 | 2–5 | count | LOCKED | §4.x evidence gate |
| **CP-RS-03** | Evidence staleness window | 60 | 30–90 | days | LOCKED | §4.x evidence validation |
| **CP-RS-04** | High confidence threshold | 0.75 | 0.60–0.90 | ratio | LOCKED | §4.x confidence tier |
| **CP-RS-05** | Medium confidence threshold | 0.40 | 0.30–0.60 | ratio | LOCKED | §4.x confidence tier |
| **CP-RS-06** | Correction event ARR gate | TRUE | boolean | FLAG | LOCKED | §8.2 RELATIONSHIP_STATE_CORRECTED — gates ARR OS propagation on correction events |
| **CP-RS-07** | Multi-hypothesis distribution floor | 0.10 | 0.05–0.20 | ratio | LOCKED | §4.x Unknown reasoning |
| **CP-RS-08** | Deterioration evidence weighting — quality | 0.35 | 0.20–0.50 | weight | TBD_V1 | §4.x scoring weights |
| **CP-RS-09** | Deterioration evidence weighting — payment | 0.30 | 0.20–0.50 | weight | TBD_V1 | §4.x scoring weights |
| **CP-RS-10** | Deterioration evidence weighting — engagement | 0.20 | 0.10–0.30 | weight | TBD_V1 | §4.x scoring weights. ⚠️ DELTA-based only — never absolute level (D-001) |
| **CP-RS-11** | Deterioration evidence weighting — recovery debt | 0.15 | 0.10–0.25 | weight | TBD_V1 | §4.x scoring weights |
| **CP-RS-12** | Re-evaluation trigger — RS OS classification review | EVIDENCE_CHANGED | event | RULE | LOCKED | §4.x re-eval gate |
| **CP-RS-13** | Trial non-conversion evidence weight (vs established-customer lapse) | 0.40 | 0.20–0.60 | ratio | TBD_V1 | §4.x trial weighting |
| **CP-RS-14** | EXIT_CONFIRMED: SERVICE_TRANSFER evidence weight | 0.10 | 0.00–0.20 | weight | LOCKED | §5.x closure reason weighting (B1) |
| **CP-RS-15** | EXIT_CONFIRMED: EXTERNAL_LIFE_EVENT evidence weight | 0.10 | 0.00–0.20 | weight | LOCKED | §5.x closure reason weighting (B1) |
| **CP-RS-16** | AT_WATCH entry threshold — minimum fragile duration | 14 | 7–30 | days | LOCKED | §5.7 AT_WATCH state machine. Alias: CP-RS-WATCH-SIGNAL-WINDOW |
| **CP-RS-17** | AT_WATCH entry — minimum harm signals required | 1 | 1–3 | count | LOCKED | §5.7 AT_WATCH entry gate |
| **CP-RS-18** | AT_WATCH observation signal frequency | 7 | 3–14 | days | LOCKED | §5.7 AT_WATCH monitoring cadence |
| **CP-RS-19** | AT_WATCH promotion → AT_RISK threshold | 3 | 2–5 | consecutive signals | LOCKED | §5.7 AT_WATCH escalation rule |
| **CP-RS-26** | EXPEDITED correction SLA — propagation deadline when active harm confirmed | 12 | 6–24 | hours | LOCKED | INV-RS-26 + §8.2 RELATIONSHIP_STATE_CORRECTED (AMD-RS-07). Alias: CP-RS-CORRECTION-SLA-EXPEDITED. ARR OS intervention hold gated on this window |
| **CP-RS-27** | STANDARD correction SLA — propagation deadline for historical/audit corrections | 48 | 24–72 | hours | LOCKED | INV-RS-26 + §8.2 RELATIONSHIP_STATE_CORRECTED (AMD-RS-07). Alias: CP-RS-CORRECTION-SLA-STANDARD. ARR OS intervention hold gated on this window |
| **CP-RS-28** | Stable: minimum sustained healthy window | 60–90 | 30–120 | days | COMMITTED | §5.2 Stable classification gate |
| **CP-RS-29** | Deep Active: minimum sustained engagement window | 60–180 | 60–365 | days | COMMITTED | §5.2 Deep Active classification gate |
| **CP-RS-30** | CUSTOMER_PAUSED: informal-signal staleness threshold | 60 | 30–90 | days | COMMITTED | §5.1 CUSTOMER_PAUSED entry |
| **CP-RS-31** | AT_RISK: maximum age before escalation to Owner | 14 | 7–21 | days | COMMITTED | §5.1 AT_RISK escalation gate (aligned with CP-CON-10) |
| **CP-RS-32** | Overlay refresh cadence | 14 | 7–30 | days | COMMITTED | §5.2 overlay refresh; §5.3; §5.6 |
| **CP-RS-33** | CUSTOMER_PAUSED: staleness review threshold | 60 | 30–90 | days | COMMITTED | §5.3 CUSTOMER_PAUSED review |
| **CP-RS-34** | AT_RISK: unresolved — escalation to RS Owner | 21 | 14–30 | days | COMMITTED | §19 escalation rule |
| **CP-RS-35** | Fragile overlay: clearing window | 90 | 60–180 | days | COMMITTED | §5.2 Fragile clearing |
| **CP-RS-36** | Significant cadence change threshold | >50% shift | 30–70% | percent | COMMITTED | §7.1 (G4) cadence-change entry signal |
| **CP-RS-37** | AT_RISK: trajectory reversal window | 30 | 14–60 | days | COMMITTED | §5.3 AT_RISK clearing (G4). Engagement evidence DELTA-based, not absolute (D-001) |
| **CP-RS-38** | Sharp behavioral break: cadence-shift threshold | >50% within 14 days post-incident | tunable | percent/days | COMMITTED | §5.5 (G4) behavioral break detection |
| **CP-RS-39** | Recency decay function | Linear over 90 days | Linear/exponential | RULE | COMMITTED | §6.3 (G4) evidence weighting |
| **CP-RS-40** | Tenure-aware confidence modifier threshold | 30–60 | 14–90 | days | COMMITTED | §4.4 confidence modifier gate |
| **CP-RS-41** | AT_WATCH: maximum active duration | 45 | 30–90 | days | LOCKED | §5.7 AT_WATCH expiry (AMD-RS-09). Alias: CP-RS-WATCH-MAX-DURATION |
| **CP-RS-42** | AT_WATCH: healthy-window for clearance | 14 | 7–30 | days | LOCKED | §5.7 AT_WATCH clearance gate (AMD-RS-09). Alias: CP-RS-WATCH-CLEAR-WINDOW |
| **CP-RS-43** | AT_WATCH: re-emission interval after expiry/clearance | 60 | 30–90 | days | LOCKED | §5.7 AT_WATCH re-emission gate (AMD-RS-09). Alias: CP-RS-WATCH-REEMISSION-INTERVAL |

*CP-RS-08+09+10+11 weights must sum to 1.00 (0.35+0.30+0.20+0.15 = 1.00 ✅). CP-RS-10 engagement evidence: DELTA-based only, never absolute level (D-001 — silence is normal in Bharat base). CP-RS-14/15: RS OS must apply reduced closure reason weights when EXIT_CONFIRMED.exit_initiation_reason = SERVICE_TRANSFER or EXTERNAL_LIFE_EVENT — these exits are not evidence of negative relationship. CP-RS-16–19 govern the AT_WATCH entry / monitoring / promotion state machine; RELATIONSHIP_STATE_WATCH_SIGNAL (P1) is the output event.*

### §19.2 — Cross-OS parameter references

| SPR ID | Name | Owner OS | Used for |
|---|---|---|---|
| CP-CON-10 | AT_RISK maximum active window (Continuity) | Continuity OS | Alignment reference for CP-RS-31 (RS OS escalation window aligned with Continuity handoff gate) |

### §19.3 — Open questions (pending Satyam ruling)

**Q3 — Composite scoring category structure mismatch (RS OS v2.0, Jun 15 2026)**

SPR v2.8 §5.2 defines composite scoring with 4 categories: quality / payment / engagement / recovery (CP-RS-20–25). RS OS v1.3 AMD-RS-10 defined composite scoring with 3 categories: outage / ticket / continuity (OS-spec params CP-RS-COMPOSITE-*). Value conflict: SPR CP-RS-25 boundary = 0.50 vs OS v1.3 AT_RISK-THRESHOLD = 0.70.

Composite params are **not listed in §19.1** until this is resolved. Pending Satyam ruling:
- Which category structure governs (4-SPR or 3-OS)?
- Is CP-RS-25 value 0.50 or 0.70 authoritative?
- Category mapping: outage → quality; ticket → recovery; continuity → payment+engagement?

Once ruled, §19.1 will be updated with CP-RS-20–25 canonical entries and OS AMD-RS-10 weight values superseded or confirmed.

---

## APPENDIX A — Consumer Obligation Matrix

| Classification | Confidence | Continuity OS | At-Risk Resolution OS | Recovery OS | SQ Driver | Closure OS |
|---|---|---|---|---|---|---|
| **AT_RISK** | Medium+ | MUST hand off to Retention | MUST act within CP-CON-10 | Higher effort if case active | No read (#25) | Context for exit-reason |
| **AT_RISK** | Low | No handoff | Monitor-only dashboard (#21). NO customer contact. | No change | No read | No action |
| **CUSTOMER_PAUSED** | Medium+ | MUST enter Passive-only | MUST NOT intervene | Necessary comms only (#16) | No read | No direct trigger |
| **CUSTOMER_PAUSED** | Low | Continue Normal + flag for review | No action | No change | No read | No action |
| **Fragile** | Medium+ | Softened (V1 permitted, V2 mandatory) | No action (Fragile alone ≠ Retention trigger) | DEPENDENT-equivalent effort | No read | Context |
| **Fragile** | Low | Normal with monitoring flag | No action | No change | No read | No action |
| **Stable** | Any | Normal | No action | Standard | No read | Standard |
| **Deep Active** | Any | Normal. NO special authority (#11) | No action | Standard | No read | Standard |
| **Unknown** | N/A | Default Normal. Operate on direct signals. | No action | Standard | No read | Standard |
| **AT_WATCH signal (P1)** *(v1.2)* | N/A (signal, not classification) | **No posture change. INFORMATIONAL context only.** | **MANDATORY: passive monitoring only. MUST NOT open RESOLVING case. MUST NOT initiate intervention or customer contact.** | No change | No read | No action |

---

## APPENDIX B — V1 Implementation Gates

| Gate | Requirement | Owner |
|---|---|---|
| G-V1-01 | Upstream emission availability: SQ + Recovery + Continuity emitting per locked §8 contracts | SQ/Recovery/Continuity Owners |
| G-V1-02 | evidence_summary schema implemented (traceable evidence per classification) | Engineering |
| G-V1-03 | Confidence tiering implemented (H/M/L per classification) | Engineering |
| G-V1-04 | Unknown sub-type implemented (INSUFFICIENT-DATA / AMBIGUOUS / CONFLICTED-HYPOTHESES) | Engineering |
| G-V1-05 | Audit log implemented (supports Doctrine #1 trace verification) | Engineering |
| G-V1-06 | Dashboard salience: confidence displayed with equal salience per Doctrine #17 | Engineering + Design |
| G-V1-07 | Prohibited evidence blocked: no ML pipeline, no NPS pipeline, no self-consumption loop | Engineering + Constitution Steward |
| G-V1-08 | Consumer obligation wiring: AT_RISK → Continuity handoff, CUSTOMER_PAUSED → Passive-only | Consumer OS Engineering |
| G-V1-09 | Correction event (RELATIONSHIP_STATE_CORRECTED) implemented | Engineering |
| G-V1-10 | Parameter registry auditable and version-tracked | Engineering |

---

## APPENDIX C — V1 Ship Scope

**V1 ships:** 5 states (ACTIVE_ENTITLED, CUSTOMER_PAUSED, AT_RISK, RESOLVING, EXITED) + 3 overlays (Fragile, Stable, Deep Active sparse) + 7-category reason taxonomy (high Unknown) + 5 events (CHANGED, REASON, CORRECTED, CORRECTION_SLA_BREACH, WATCH_SIGNAL) + Hybrid Authority + all doctrines + confidence tiers + V1-essential consumer obligations.

**V2 adds:** Confidence calibration, Fragile → Softened mandatory, DEPENDENT-weighting, pause-as-product, multi-hypothesis refinement.

**Permanently prohibited:** Predictive classification, synthesized scores, churn probability, propensity scoring.

---

*End of Relationship-State OS v2.0 — LOCKED*
*Relationship-State OS classifies. It does not act. It does not predict. It does not optimize outcomes. It governs ambiguity as a first-class state.*
