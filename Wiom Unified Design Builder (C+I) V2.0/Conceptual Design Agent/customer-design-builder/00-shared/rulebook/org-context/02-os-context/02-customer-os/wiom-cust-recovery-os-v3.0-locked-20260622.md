# WIOM CUSTOMER SYSTEM
# RECOVERY OS
## Version 3.0 — DRAFT

**Date:** June 22, 2026
**Boundary test:** OS Boundary Test Standard Process v1.1 — June 22, 2026
**Based on:** Recovery OS v2.0 — LOCKED (June 15, 2026)
**Category:** Stock-Flow OS — governed stock is open recovery obligations (workflow-stock), not customer lifecycle states

**v3.0 (June 22, 2026 — Boundary test cleanup — LOCKED):** OS Boundary Test Standard Process v1.1 applied. Removed 13 internal state values (9 communication tracking codes + 4 experiential verification codes) from §5.1 state model — these are implementation-layer tracking, not Named OS States. Removed 6 architecture-layer schema fields from §4.2 (trigger_type, trigger_source, experiential_verification, owner_id, recovery_debt_increment, compensation_status) — these are not cross-OS event payload fields. Escalation dimension and all workflow states retained as Named OS States (founder decision — canonical customer truth + required payload use). 22 reference fixes across §2.1, §4.2, §5.1, §8.1, §8.2, §15, Appendix A. Governing invariants (INV-REC-04, INV-REC-11, INV-REC-18, INV-REC-19, INV-REC-23) untouched — they govern removed items' principles at architecture layer. Disposition records completed and approved (Satyam, June 23, 2026).

**v3.0 amendment — AMD-REC-08 (June 23, 2026 — spec correction):** §4.2 workflow_state enum corrected: `technically_restored / customer_informed / compensation_completed` replaced by `verification_pending / complete` to match the §5.1/§5.2 canonical set. Pre-existing inconsistency from v1.0 — §4.2 retained an older naming convention while §5.1/§5.2 had already migrated to the canonical names. No behavioral change — the states are identical, names are now consistent across §4.2 and §5. Designated as standalone spec correction per Satyam (June 23, 2026) — not a boundary test finding.

**v1.0 (May 18, 2026):** Initial spec from first-principles (2,600 lines) + team data. Multi-dimensional state model. Recovery Debt with severity-weighted MVP. 3-of-4 evidence closure rule. Cost-tiered triggering. 4 semantic event contracts.

**v1.1 amendments (June 8, 2026 — Roll-in, Gate A GO):**
1. §4.1 — Four-tier entity hierarchy formally documented (AMD-EH). product_id added.
2. §4.4 — New: Recovery Case Suppression Rules — do not open new cases when CAEO BLOCKED or CLOSURE_INITIATED active (AMD-REC-04). Exception: b2i-failure category.
3. §5.3 — Transfer-Suspension Variant added to closure rules: 2-of-3 evidence when TRANSFER_IN_PROGRESS; obligation carry on TRANSFER_COMPLETED (AMD-REC-06).
4. §8.1 — New consumed events: A16 COMMUNICATION_DELIVERY_STATUS_UPDATED (communication_state tracking — AMD-REC-05), A10 IDENTITY_RESOLUTION_COMPLETED (SLA: CP-CM-24 / 30 min per SPR), A17 TRANSFER_COMPLETED + A18 TRANSFER_CANCELLED (transfer-suspension variant), P7 ACTIVATION_WATCHDOG_ALERT (activation-failure recovery case), P3 REFUND_FAILED + P4 REFUND_WRITTEN_OFF (compensation state tracking).
5. §8.2 — New emitted event: RECOVERY_CASE_HOLD_FLAG (P6 — placed on hold when transfer in progress or exit active).
6. All references updated: "Recharge OS" → "Continuity OS" throughout.
7. §12 — INV-REC-16 through INV-REC-20 added.
8. §18 — Version history and cross-OS dependencies updated.
9. §19 — CP-CM-24 (identity SLA — cross-OS SPR param, Recovery OS reference only), transfer-suspension closure rule (2-of-3, structural rule — no SPR param) documented.

**v1.2 amendments (June 11, 2026 — Phase 1D + Phase 2 roll-in):**
1. §4.4 — RECOVERY_SUPPRESSED logging protocol added: when suppression fires on QUALITY_STATE_CHANGED, log as RECOVERY_SUPPRESSED with reason code (CAEO_BLOCKED or CLOSURE_IN_PROGRESS). CLOSURE_FINAL handling made explicit — permanent suppression, no resumption (1D.4).
2. §5.3 — Closure condition #2 (customer informed) now evaluated using COMMUNICATION_DELIVERY_STATUS_UPDATED: DELIVERED = satisfied; FAILED = not satisfied; UNKNOWN = retry at T+4h then treat as FAILED (1D.5).
3. §5.3 — SERVICE_TRANSFER_REQUESTED transfer-closure checklist variant added: skip SQ-Healthy condition (#4), replace with obligation-carry entry to CM OS person-level ledger (1D.6).
4. §5.7 — NEW: Open Case + Plan Expiry Deadlock Protection — RECOVERY_CASE_HOLD_FLAG emitted to Continuity OS on RESERVATION_EXPIRED with open case; hold for CP-REC-19 days (AMD-REC-07).
5. §12 — INV-REC-21–23 added.
6. §18 — Version history and cross-OS dependencies updated.
7. §19 — CP-REC-19 added (plan-expiry hold duration, canonical value 7 days per OS spec, SPR v2.5 Section 3.2).

**v1.3 (June 12, 2026 — Exit→Closure rename cascade):** EXIT_INITIATED → CLOSURE_INITIATED, Exit OS → Closure OS, EXITED_FINAL → CLOSURE_FINAL, exit_suppression → closure_suppression throughout. Note: EXIT_CONFIRMED → CLOSURE_CONFIRMED rename cascade miss in v1.3 — corrected in v2.0.

**v2.0 (June 15, 2026 — Consolidation):** All v1.1/v1.2/v1.3 amendments fully integrated into single consolidated document. All placeholder "(Unchanged from v1.0)" sections expanded verbatim. Rename cascade miss fixed: EXIT_CONFIRMED → CLOSURE_CONFIRMED throughout. §18 v1.3 and v2.0 rows added. Cross-OS deps updated to v2.0. §19 fully canonicalized to SPR v2.5 IDs (Step 4C complete). All local OS param IDs replaced with SPR canonical IDs. 9 new SPR params (CP-REC-20–28) added to SPR v2.5 for OS concepts previously unregistered. CP-REC-19 canonical value = 7 days (OS spec authoritative).

---

## §1 — OBJECTIVE

The Recovery OS transforms incidents into either restored stability or accumulated Recovery Debt. It orchestrates the restorative pathway when service or execution failures occur — ensuring the customer experiences recovery as coherent, fair, and trustworthy.

It is a restorative orchestration system — not a monitoring system (SQ does that), not a support workflow tool (support operates within Recovery's governance), not a trust-measurement system (Relationship-State OS does that).

**One-line lock:** Recovery OS prevents and exposes Recovery Debt. It does not prove trust survived.

**Recovery Doctrine (single, with three corollaries):**

> Recovery Quality is evaluated by substantive restoration of the relationship — not by operational completion alone, not by emotional persuasion, and not by performative operational actions. All recovery measurement must be operationally grounded.

| Corollary | Defends against |
|---|---|
| **Rejects mechanization** | "Ticket closed = recovery done" — operational completion masquerading as quality |
| **Rejects manipulation** | Theatrical recovery — performative compensation, emotional persuasion in place of restoration |
| **Rejects operational theater** | Formally compliant but substantively empty actions — repeated "we're checking" without new information, meaningless micro-compensation (₹10 coupon for 3-day outage), escalation theater (escalating to appear active without substance), superficial callbacks. These comply with the letter of communication obligations while violating the spirit. Orientation integrity means the customer can articulate what's happening — not that they received a message. |

**Restorative proportionality doctrine (C3 anchor):**

> Compensation must be experienceable by the customer as meaningful restoration of the specific harm caused — not as a system record of formal compliance. Extensions are proportional by construction (2-hour outage → 2 hours added). Coupons carry proportionality risk (arbitrary amounts disconnected from harm). Constitution Steward audits whether compensation amounts are meaningfully proportional, not just formula-compliant.

**Business outcome metric:** Structural amplification rate — share of quality-caused lapses with prior recovery-failure signatures (reported, validates). Requires cross-OS measurement.

**Governing OS integrity metric:** % of recovery cases satisfying all five closure-integrity conditions within evaluation window: (1) operational restoration completed, (2) customer informed, (3) no unresolved recurrence, (4) no Failed Recovery Re-entry, (5) no repeat complaint, exit/refund request, or usage drop (while telemetry healthy) within window (governs OS health).

**Buildability evidence:** Team data validates the core mechanisms. 704K router-detected incidents in 30 days, but only 21% get customer-facing communication (Divi). Tickets are 100% customer-initiated despite rich telemetry. Reopen cases show 10.5pp lower R30 and 2× exit rate (analytics team). Same-CSP promoter/detractor pairs prove recovery execution — not CSP identity — is the swing variable. The architecture is grounded in operational reality.

**Kill test:** If after one cycle: silent abandonment rate has not declined AND fake closure rate has not declined AND Failed Recovery Re-entry detection is not operational → Recovery OS is not preventing its core failure modes. Diagnose.

---

## §2 — SCOPE & BOUNDARY

### 2.1 What This OS Does

1. Accepts failure truth from source systems (SQ, B2I, billing, IE, support) — does NOT reinterpret
2. Orchestrates restorative pathway through workflow states (triggered → acknowledged → in_progress → verification_pending → complete → closed)
3. Ensures ownership continuity — customer never experiences abandonment across handoffs
4. Verifies closure integrity — multi-evidence integration, not just ticket-closed (3-of-4 evidence rule; 2-of-3 during transfer-suspension — v1.1)
5. Detects and tracks Recovery Debt per service_instance_id (longitudinal compounding damage)
6. Detects Failed Recovery Re-entry (repeat case = damage-compounding, not fresh incident)
7. Governs compensation as rule-based with bounded override — not agent discretion
8. Emits communication obligations — Recovery decides what must be sent; Communications layer delivers
9. Applies cost-tiered triggering — evidence threshold scales with intervention cost
10. Emits recovery signals to consumers (Continuity OS, Relationship-State OS, Credit Ledger, Analytics) *(v1.1: "Continuity OS" replaces "Recharge OS")*
11. *(v1.1)* Applies suppression rules: does not open new recovery cases during closure window or CAEO-blocked period (AMD-REC-04)
12. *(v1.1)* Emits RECOVERY_CASE_HOLD_FLAG when cases are placed on hold (TRANSFER_IN_PROGRESS, closure suppression window)
13. *(v1.1)* Tracks communication delivery confirmation via A16 COMMUNICATION_DELIVERY_STATUS_UPDATED (AMD-REC-05)
14. *(v1.1)* Carries recovery obligation context to new SI on TRANSFER_COMPLETED (AMD-REC-06)
15. *(v1.2)* Logs RECOVERY_SUPPRESSED with reason code when suppression fires on QUALITY_STATE_CHANGED (1D.4)
16. *(v1.2)* Protects open cases from plan-expiry exit by emitting hold request to Continuity OS on RESERVATION_EXPIRED (AMD-REC-07)

### 2.2 What This OS Does NOT Do

- Produce or reinterpret technical quality truth (→ SQ Driver owns this; one-directional flow SQ → Recovery, never reversed)
- Author customer trust state or relationship classification (→ Relationship-State OS Owner does this)
- Execute network/infrastructure repair (→ IE team)
- Decide recharge posture or suppress nudges (→ Continuity OS consumes Recovery signals and decides)
- Perform product education in non-failure contexts (→ Customer Management OS)
- Set pricing or billing policy (→ Commercial function)
- Optimize for customer emotional outcomes — customer emotional reconciliation is not Recovery's product
- Use statistical inference or ML models — deterministic composites only (per Observed-Truth-Only inheritance)
- Auto-issue compensation at MVP — rule-recommended, human-approved (auto-issue at maturity after false-positive calibration)
- Own the Issue Classification Layer (→ neutral infrastructure, pre-OS routing)

### 2.3 Boundary Invariants

- Recovery consumes SQ truth; never rewrites it. Same one-directional flow as SQ → all consumers.
- Recovery measures trust-IMPACT evidence, not trust itself. Emits Tier 1 signals to Relationship-State OS; does not author relationship state.
- Ticket closure by support or CSP is NOT evidence of recovery completion. Only governed multi-evidence verification = complete.
- Recovery Debt is longitudinal risk memory, NOT a closure-blocker. Cases can close while Recovery Debt remains active.
- Compensation is rule-based with bounded override. All overrides audit-logged. Agent discretion alone is never sufficient authority for compensation decisions.
- CSP dispatch requires customer-side signal AND multi-source corroboration. Proactive telemetry alone is insufficient for high-cost actions.
- Recovery emits decomposed truth (four dimensions); consumers compose their own posture. No synthesized "recovery quality score" in canonical emission.

**Truth-maintenance vs outcome-optimization boundary:**

| Allowed (Recovery's authority) | Forbidden (belongs to consumers) |
|---|---|
| Open recovery case from SQ signal | Suppress recharge nudges (Continuity OS decides) |
| Orchestrate acknowledgment, investigation, restoration verification | Classify customer as AT_RISK (Relationship-State OS decides) |
| Determine compensation eligibility per rules | Execute infrastructure repair (IE team does) |
| Emit communication obligations | Author customer trust state (Relationship-State OS does) |
| Detect Failed Recovery Re-entry | Decide recharge cycle extension (Continuity OS decides) |
| Verify closure via multi-evidence rule | Override SQ quality attribution |
| *(v1.1)* Suppress new case creation during closure window / CAEO-blocked period | *(v1.1)* Decide whether CLOSURE_INITIATED reverts (Closure OS decides) |
| *(v1.2)* Log RECOVERY_SUPPRESSED with reason code | *(v1.2)* Decide whether Continuity OS honors hold request (Continuity OS decides per AMD-CON-16) |

---

## §3 — CONSTITUTION / DOCTRINE

### 3.1 Customer Constitution (C1-C4) Implementation

| Constitution Rule | How This OS Implements It |
|---|---|
| C1 — Canonical Customer Truth | Recovery OS owns the canonical recovery state-of-record per service_instance_id. No other system may author recovery workflow state. Multiple systems assert evidence; Recovery integrates. |
| C2 — System-Owned Failure | When SQ attribution is Wiom-side (upstream_network, local_distribution, endpoint_equipment, installation_topology, platform_system), recovery obligation is Wiom's. Customer bears no burden of proof. |
| C3 — Restorative Recovery | Recovery executes proportional restoration — rule-based, not discretionary. Compensation matches incident severity × recurrence × DEPENDENT weighting. Constitution Steward audits C3 compliance. |
| C4 — Clarity of State | Customer must remain oriented throughout recovery: what's happening, what's next, what they should do. Communication obligations are architectural, not optional. |

**Customer-orientation integrity — what good vs bad looks like:**

| Good (customer can articulate state/expectation/action) | Bad (formally compliant, substantively empty) |
|---|---|
| "Internet issue in your area. Next update by 8 PM." | "We are looking into it." |
| "Router issue detected. Restart not required from your side." | "Please wait." |
| "Issue resolved. If internet still not working after 15 mins, tap here." | "Resolved." |
| "Technician visit scheduled for tomorrow 10 AM-12 PM. [Name] will come." | "Someone will come." |
| "We added 4 hours free service for the 2-hour outage yesterday." | "Credit applied." |

Teams will default to the right column unless the left column is demonstrated. These examples operationalize C4 + Recovery Clarity dimension + anti-notification-theater.

### 3.2 Recovery-Specific Doctrinal Principles

| Principle | Defends against |
|---|---|
| **Recovery Doctrine** (single) | Operational completion masquerading as recovery quality; emotional persuasion masquerading as restoration |
| **Decomposed-Truth-Only at emission** (inherited from SQ) | Synthesized "recovery score" distorting measurement. Applies to what Recovery reports, NOT to how Recovery acts. Action rules MAY weight dimensions differently. |
| **Deterministic composites only** | Statistical inference / ML crossing into prediction. Recovery uses rule-based multi-signal synthesis only. |
| **Customer evidence contributes but does not dominate** | Emotional contamination if customer authors state; operational theater if customer is ignored. Balance: customer asserts evidence, governed verification integrates. |

**Doctrinal surface area is deliberately smaller than SQ's four principles.** Recovery is an orchestration OS — most discipline is operational practice (ownership continuity, closure integrity, debt tracking), not truth governance. Inflating Recovery's doctrines to match SQ's count would be false symmetry.

---

## §4 — GOVERNED ENTITY

### 4.1 Four-Tier Entity Hierarchy *(v1.1 amendment — AMD-EH)*

The four-tier entity hierarchy governs all OS specs at v1.1+:

```
customer_id (person — permanent, CM OS owns)
  └── service_instance_id (contract — one per service relationship; Recovery cases attach here)
        └── connection_id (physical delivery channel — SQ Driver monitoring; Recovery reads via SQ emissions)
              └── netbox_id (specific hardware — telemetry collection unit)
```

**Recovery OS role per tier:**

| Identifier | Meaning | Recovery Role |
|---|---|---|
| customer_id | Person identity, durable | NOT used directly; CM OS owns identity |
| **service_instance_id** | **Customer-side stock** | **PRIMARY key for all recovery cases. Recovery history attaches to service_instance_id.** |
| connection_id | Physical delivery channel | Read via SQ emissions (SQ emits per connection_id from v1.1; Recovery reads and maps back to service_instance_id) |
| netbox_id | Physical device | Telemetry restoration evidence source (via SQ) |

**product_id attribute (AMD-EH-05):** V1 = HOME_INTERNET. Recovery OS reads product_id for future multi-product recovery obligation calibration.

### 4.2 Recovery Case

The governed entity is one recovery case per incident per service_instance_id. A recovery case tracks the full restorative pathway from trigger to closure.

**Minimum required fields:**

| Field | Type | Description |
|---|---|---|
| recovery_case_id | UUID | Unique identifier |
| service_instance_id | UUID | Customer-side stock this recovery belongs to |
| workflow_state | ENUM: triggered / acknowledged / in_progress / verification_pending / complete / closed / hold | Current workflow state. Named OS States: all 7 values. *(v1.1: hold added; AMD-REC-08: verification_pending / complete canonicalized — replaced technically_restored / customer_informed / compensation_completed from v1.0)* |
| technical_state | ENUM: degraded / restored | Authored by telemetry only |
| communication_state | Per-event obligation fulfillment and delivery confirmation tracking | Which communication obligations have been fulfilled and confirmed delivered. Individual tracking codes are implementation-layer. *(v1.1: delivery confirmation tracking added per AMD-REC-05)* |
| closure_readiness | ENUM: blocked / low_confidence / sufficient | Derived from 3-of-4 evidence rule (2-of-3 during transfer-suspension) |
| escalation_state | ENUM: normal / auto_escalated / manager_escalated / discretionary_escalated | Current escalation level |
| hold_reason | ENUM: transfer_in_progress / closure_suppression / plan_expiry_hold | Reason for hold state *(v1.1; v1.3: exit_suppression → closure_suppression; v1.2: plan_expiry_hold added — AMD-REC-07)* |

*Internal tracking fields (trigger_type, trigger_source, experiential_verification, owner_id, recovery_debt_increment, compensation_status) are governed by the invariants in §12 and specified in the implementation/data layer. See `recovery-os-workflow-level-doc.md` for full disposition.*

### 4.3 Recovery Debt (aggregate, per service_instance_id)

**MVP formula:** Simple count of unresolved or repeated recovery events per service_instance_id within a rolling window (CP-REC-23). With severity tier weighting (CP-REC-24): Unusable events count 3×, Intermittent 2×, Degraded 1× (prevents severity inversion where 3 minor events outweigh 1 catastrophic outage). DEPENDENT cohort weighting multiplier: CP-REC-25.

**Target-state formula:** Weighted + time-decay + multi-factor (severity × recovery quality across 4 dimensions × failed-recovery-recurrence signals). Calibrated from operating data.

**Boundaries (preventing elasticity):**

| Boundary | Rule |
|---|---|
| What increments | Failed Recovery Re-entry; repeat complaint same root cause; unresolved recurrence; compensation eligible-but-pending past threshold; usage drop + telemetry healthy (composite) |
| What resolves | Sustained period with no new debt-incrementing events; successful recovery cycle; closure of triggering case with no recurrence in window |
| What correlates but is NOT input | Recharge cessation; NPS; customer-state transitions; exit requests |
| What is forbidden | Customer tone; agent judgment of trust; subjective sentiment; recharge outcome alone; silence alone |

### 4.4 Recovery Case Suppression Rules *(v1.1 — AMD-REC-04; v1.2 — 1D.4: RECOVERY_SUPPRESSED logging + CLOSURE_FINAL handling)*

Recovery OS must NOT open new recovery cases (other than exceptions) in two scenarios:

**Scenario A: CAEO BLOCKED status**
When the service instance has been blocked at CAEO enforcement layer (activation deliberately withheld pending condition resolution):
- No new recovery case for service quality on this SI
- Rationale: the service was intentionally not activated; there is no entitlement to recover against
- **Exception:** b2i-failure category (install or configuration failures during the activation process itself — these are Recovery obligations even before activation completes, because they represent system-execution failures)

**Scenario B: CLOSURE_INITIATED or CLOSURE_FINAL active**
When CLOSURE_INITIATED or CLOSURE_FINAL is in effect for a service_instance_id:
- **CLOSURE_INITIATED — Existing open cases:** continue to completion (do not close prematurely or abandon)
- **CLOSURE_INITIATED — New case creation:** suppressed for the duration of CLOSURE_INITIATED window
- **CLOSURE_FINAL — New case creation:** permanently suppressed. No Recovery cases may be opened on a CLOSURE_FINAL SI. This suppression has no resumption path.
- Rationale: customer is in closure process or has fully closed SI; opening new recovery cases creates contradictory obligations
- **Exception:** b2i-failure category (install-failure triggers that pre-date the closure or are causally linked to the closure decision)

**On RECALL_CANCELLED (closure reverted — CLOSURE_INITIATED only):**
- New case suppression is lifted
- Normal Recovery case triggering resumes from next SQ emission
- *(CLOSURE_FINAL has no RECALL_CANCELLED path — suppression is permanent)*

**On CLOSURE_CONFIRMED:**
- All open recovery cases are closed with closure_reason = closure_confirmed
- Compensation obligations outstanding at CLOSURE_CONFIRMED are carried forward per AMD-REC-06 rules (obligation carry on transfer if applicable; otherwise settled)

**Implementation note:** Recovery OS receives CLOSURE_INITIATED and CLOSURE_CONFIRMED from the Closure OS event stream. Suppression logic is event-driven, not timer-based.

**RECOVERY_SUPPRESSED logging protocol *(v1.2 — 1D.4):***

When Recovery OS suppresses a case opening on receipt of QUALITY_STATE_CHANGED (or any proactive SQ trigger), it MUST log the suppression with a structured reason code:

| Suppression reason | Log code | Re-evaluation trigger |
|---|---|---|
| CAEO BLOCKED status active | `RECOVERY_SUPPRESSED(reason=CAEO_BLOCKED)` | None — re-evaluate on next QUALITY_STATE_CHANGED once CAEO unblocks |
| CLOSURE_INITIATED active | `RECOVERY_SUPPRESSED(reason=CLOSURE_IN_PROGRESS)` | RECALL_CANCELLED → re-evaluate suppression; resume normal triggering |
| CLOSURE_FINAL | `RECOVERY_SUPPRESSED(reason=CLOSURE_IN_PROGRESS)` | None — permanent. No re-evaluation path. |

**Purpose of logging:** Prevents silent suppression from masking operational gaps. Ops can audit RECOVERY_SUPPRESSED counts to verify suppression is firing correctly and not hiding legitimate unmet recovery obligations. Logged per service_instance_id + trigger_event_id + suppression_reason + suppressed_at.

---

## §5 — STATES & TRANSITIONS

### 5.1 Multi-Dimensional State Model

Recovery OS does NOT have a single linear state machine. It tracks independently-progressing recovery dimensions, integrated at decision-time to produce coherent closure and restoration state.

**Primary dimensions (per recovery case):**

| Dimension | States | Authored by |
|---|---|---|
| **Workflow** | triggered → acknowledged → in_progress → verification_pending → complete → closed *(v1.1: hold added)* | Support / system per governed rules |
| **Technical** | degraded → restored | Telemetry (canonical) — SQ emission consumed |
| **Communication** | Per-event obligation and delivery tracking *(implementation-layer tracking codes — see implementation spec)* | Recovery OS emits obligations; Communications layer delivers; A16 confirms delivery |
| **Experiential verification** | Customer-side evidence input *(internal — see implementation spec)* | Customer asserts evidence; not state-authoring. Cross-OS output is closure_readiness (derived). |

**Derived dimensions (computed from primary):**

| Dimension | States | Derivation |
|---|---|---|
| **Closure readiness** | blocked → low_confidence → sufficient | Integration via 3-of-4 evidence rule (2-of-3 during transfer-suspension) |
| **Escalation** | normal → auto_escalated → manager_escalated → discretionary_escalated | Rule-triggered or bounded override |

**Aggregate dimension (cross-case):**

| Level | Purpose |
|---|---|
| Per service_instance_id | Recovery Debt — compounding damage tracking |
| Per CSP cluster / zone | Cluster-degradation pattern detection |

**Hold state (v1.1; v1.2: plan_expiry_hold added):**

| State | Entry | Exit | Closure-readiness impact |
|---|---|---|---|
| **hold** | TRANSFER_IN_PROGRESS (AMD-REC-06) or CLOSURE_INITIATED suppression window or RESERVATION_EXPIRED with open case (AMD-REC-07) | TRANSFER_COMPLETED / TRANSFER_CANCELLED / RECALL_CANCELLED / CLOSURE_CONFIRMED / CP-REC-19 expiry / customer recharge | Closure rules switch to 2-of-3 (transfer-suspension); or case closes on closure-confirmed; or normal rules continue during plan-expiry hold |

### 5.2 Workflow State Transitions

| From | To | Trigger | Evidence required |
|---|---|---|---|
| — | triggered | SQ emission (proactive) or customer complaint (reactive) or billing error or B2I failure or activation watchdog (P7) | Trigger signal received |
| triggered | acknowledged | Support/system posts acknowledgment | Trigger confirmed; owner assigned |
| acknowledged | in_progress | Investigation/action started | Work initiated |
| in_progress | verification_pending | Operational work believed complete | Technical evidence + workflow evidence |
| verification_pending | complete | Evidence rule satisfied (3-of-4 standard; 2-of-3 transfer-suspension) | Per applicable closure rule |
| complete | closed | Closure finalization | Compensation processed (if applicable); communication obligations fulfilled |
| triggered or acknowledged | closed | Customer confirms no issue exists, OR SQ Driver retracts the fault signal (state returns to healthy) — pre-work only, before `in_progress` began *(added Jul 1 2026)* | None — nothing to verify. `closure_reason = no_issue_confirmed`. No RECOVERY_COMPENSATION_DETERMINED is ever emitted for a case that closes this way — see §8.2 compensation formula note. If the same signal arrives after work has started (`in_progress` or later), it is NOT a false positive — it means the fix worked, and the case proceeds through the normal `verification_pending → complete` evidence path instead. |
| Any open state | hold | TRANSFER_IN_PROGRESS detected | AMD-REC-06 transfer-suspension trigger |
| Any open state | hold | RESERVATION_EXPIRED with open case | AMD-REC-07 plan-expiry hold trigger |
| hold | in_progress | TRANSFER_CANCELLED (resume) or RECALL_CANCELLED | Exit from hold; resume normal rules |
| hold | in_progress | Customer recharges during plan-expiry hold | Plan active again; no exit pressure; continue case normally |
| hold | closed | TRANSFER_COMPLETED (obligation carry) or CLOSURE_CONFIRMED | Transfer complete with carry-out or closure confirmed |
| hold | in_progress (with exit pressure) | CP-REC-19 expires — case still open | Hold released; RESERVATION_EXPIRED handoff proceeds; obligations carry per AMD-REC-06 |
| Any open state | auto_escalated | Stagnation timeout or contradiction detected | Rule-triggered per §7.1 (escalation timeouts — CP-REC-20 / CP-REC-21 / CP-REC-22) |
| Any open state | (Failed Recovery Re-entry) | Same root cause + same service_instance_id within recurrence window | System auto-detected; escalates posture |

### 5.3 Closure: 3-of-4 Evidence Rule (standard), Transfer-Suspension Variant, Transfer-Requested Variant, and Delivery-Status Closure Rule *(v1.1 AMD-REC-06; v1.2 1D.5 + 1D.6)*

**Standard closure rule (3-of-4):**

Completion requires positive evidence from at least 3 of 4 layers:

| Evidence layer | Positive = | Negative = |
|---|---|---|
| Operational | Action completed (when physical work involved) | Work not done or incomplete |
| Technical | Telemetry confirms state healthy | Telemetry still shows degradation |
| Workflow | Customer informed of restoration — see delivery-status rule below (v1.2) | Customer not informed per delivery-status evaluation |
| Experiential | No recurrence + (positive customer confirmation OR customer non-response with healthy telemetry maintained) | Active contradiction or unresolved recurrence |

**Closure condition #2 — Delivery-status evaluation rule *(v1.2 — 1D.5):***

Closure condition #2 (customer informed / Workflow layer) is evaluated using COMMUNICATION_DELIVERY_STATUS_UPDATED:

| Delivery status received | Condition #2 evaluation |
|---|---|
| **DELIVERED** | Condition satisfied immediately |
| **FAILED** | Condition NOT satisfied. Alternate channel must be attempted before condition can be satisfied. Condition may not be waived. |
| **UNKNOWN** | Condition not yet satisfied. Recovery OS retries same channel after T+4 hours. If second attempt returns UNKNOWN or FAILED → condition treated as FAILED; alternate channel required. |

The condition may not be waived regardless of status. "Message sent" alone does not satisfy condition #2 — delivery confirmation is required.

**Transfer-Suspension Variant (2-of-3) — v1.1, AMD-REC-06:**

When TRANSFER_IN_PROGRESS is active on a service_instance_id, any open recovery cases switch to the 2-of-3 closure variant:

| Evidence layer | Transfer-suspension status | Rationale |
|---|---|---|
| Operational | Required | Physical work must be completed |
| Technical | Required | Telemetry restoration remains required |
| Workflow | Required | Customer must be informed of transfer context |
| Experiential | **PAUSED** | Customer is in transition; experiential evidence is structurally unavailable during transfer |

Closure under 2-of-3 requires: Operational + Technical + Workflow (all three non-paused layers).

**On TRANSFER_COMPLETED (A17):**
- Open case is closed with closure_reason = transfer_complete
- Recovery obligation carry is emitted: recovery history + Recovery Debt context transferred to new service_instance_id on the new SI record
- New SI is flagged with obligation_carry_active = true for the carry window (CP-REC-28)
- Compensation obligations outstanding at transfer are resolved against new SI (not abandoned)

**On TRANSFER_CANCELLED (A18):**
- Hold state exits; case resumes normal 3-of-4 rule
- Paused experiential evidence window restarts from TRANSFER_CANCELLED received_at

**SERVICE_TRANSFER_REQUESTED Transfer-Closure Checklist Variant *(v1.2 — 1D.6):***

When SERVICE_TRANSFER_REQUESTED is received for a service_instance_id with an open Recovery case, Recovery OS applies the transfer-closure checklist variant:

1. **Skip standard closure condition #4 (SQ verified Healthy)** — SQ monitoring on the old service_instance_id is terminal when a transfer is requested; the old SI's SQ health is no longer a valid closure gate.
2. **Replace condition #4 with:** "Any undischarged Recovery obligations (compensation outstanding, communication commitments unfulfilled) are entered into CM OS person-level obligation ledger and linked to the new service_instance_id."
3. **Standard conditions #1, #2, #3, #5 apply unchanged** — Operational completion, customer informed (delivery-status rule), no unresolved recurrence, no repeat complaint / exit request.

**Rationale:** When a customer requests a service transfer, the old SI's technical health becomes irrelevant — the customer is moving to new hardware. Blocking case closure on an SQ health reading from a connection that is being decommissioned would trap obligations indefinitely. The correct substitute is ensuring obligations are carried, not that the old connection is healthy.

**Relationship to Transfer-Suspension Variant:** SERVICE_TRANSFER_REQUESTED triggers this checklist variant. TRANSFER_IN_PROGRESS (the system state following the transfer request) triggers the 2-of-3 Transfer-Suspension Variant. Both can apply to the same case — the checklist variant governs condition composition; the transfer-suspension variant governs evidence sufficiency. They are additive, not alternatives.

**Edge case: structurally absent evidence (standard rule)**
If an evidence layer is permanently pending (e.g., customer never responds), timeout applies: if 3 of 4 layers are positive and the 4th has been pending for > CP-REC-12 days with no contradiction → closure readiness = sufficient. Without this, some cases remain open indefinitely.

**Customer silence vs contradiction asymmetry:** Customer contradiction matters strongly (reduce confidence, trigger investigation). Customer silence matters weakly (ambiguous, not negative). Without this, every non-responsive customer permanently weakens recovery state.

### 5.4 State Design Principles

1. Dimensions progress independently — no global synchronization requirement
2. Integration happens at decision-time (closure, posture, audit), not continuously
3. No state authored by a single actor's authority alone — multi-evidence integration for completion
4. "Trust restored" is NEVER directly authored — inferred over time from absence of Recovery Debt, owned by Relationship-State OS
5. Cases can close while Recovery Debt remains active — these are different layers with different owners

---

### 5.7 Open Case + Plan Expiry Deadlock Protection *(v1.2 — AMD-REC-07)*

**Context:** When a customer's plan expires (RESERVATION_EXPIRED fires) while a Recovery case is open, without this rule Continuity OS would route the customer to Closure OS — causing the customer to receive an exit handoff while their legitimate quality complaint is actively being processed. Recovery OS waits for plan recharge to close the case; Continuity routes to exit because the plan expired. Circular wait.

**Trigger:** CONTINUITY_STATE_CHANGED event received (or direct state check) showing RESERVATION_EXPIRED for a service_instance_id with an OPEN Recovery case.

**Recovery OS position:**

Recovery OS MUST NOT allow a recovery case to auto-close when plan expires. The case outlives the plan expiry for a governed hold period (CP-REC-19 days) to allow Continuity OS to decide on exit vs. hold.

| Condition | Recovery OS action |
|---|---|
| RESERVATION_EXPIRED while Recovery case is OPEN | Emit `RECOVERY_CASE_HOLD_FLAG` to Continuity OS with hold_reason = plan_expiry_hold: "Recovery case open — exit hold requested for CP-REC-19 days." Set case hold_reason = plan_expiry_hold. Continue case work. |
| Continuity OS honors hold (Recovery-Hold sub-variant per AMD-CON-16) | Continue case to normal closure. On closure → emit RECOVERY_CASE_HOLD_FLAG with hold_lifted = true; Continuity OS resumes normal RESERVATION_EXPIRED countdown from where it was paused. |
| Customer recharges during hold | Plan active again — no exit pressure. Case continues normally. Remove plan_expiry_hold. |
| CP-REC-19 expires — case still open | Release hold. RESERVATION_EXPIRED handoff to Closure OS proceeds. All open Recovery obligations carry to CM OS person-level ledger per AMD-REC-06 (obligation carry rule). Exit does not discharge Recovery obligations. |

**Recovery obligation carry rule (referenced):** If the case cannot complete before exit, all open Recovery obligations carry to CM OS person-level ledger per AMD-REC-06 (Transfer-Closure Variant). Exit does not discharge Recovery obligations.

**Paired amendment:** AMD-CON-16 defines the Continuity OS response to RECOVERY_CASE_HOLD_FLAG(plan_expiry_hold). Recovery OS emits the hold request; Continuity OS decides whether and how long to honor it. Recovery OS must NOT assume the hold is honored — it continues case work regardless, and the hold protects against premature exit, not against case work stalling.

---

## §6 — FACTS, SIGNALS & DECISION INPUTS

### 6.1 Four Evidence Categories

| Category | Source examples | Role |
|---|---|---|
| Operational | CSP/technician work performed; equipment swapped | Assert execution evidence |
| Technical | Telemetry restoration; ping/uptime restored | Assert technical evidence (canonical for "technically restored") |
| Workflow | Acknowledged/communicated/dispatched timestamps | Assert process evidence |
| Experiential | Customer reports; absence of recurrence; positive/negative feedback | Assert customer-side evidence (contributes, doesn't dominate) |

Integration produces: Recovery integrity assessment (stable / unstable / awaiting evidence).

### 6.2 Cost-Tiered Triggering

Recovery actions must be cost-proportional to evidence strength:

| Tier | Action | Cost | Confidence threshold |
|---|---|---|---|
| 1 | Internal logging only | ~0 | Any signal |
| 2 | App nudge / SMS with response option | ~0 | Low (rate-limited per service_instance_id — CP-REC-26) |
| 3 | Automated voice / chat outreach | Low | Medium |
| 4 | Human-initiated call inquiry | Medium | Medium+ corroboration OR sustained signal |
| 5 | CSP dispatch / field visit | High | Customer-side signal AND multi-source corroboration |

**CSP dispatch hard floor:** Never authorized by telemetry alone. Requires either (a) explicit customer signal, or (b) overwhelming multi-source evidence with sustained duration.

**Tier 2 dual purpose:** acknowledgment to customer + evidence-gathering (customer response converts low-confidence telemetry into confirmed multi-source signal). False positives at Tier 2 are cheap; they don't compound into CSP cost.

### 6.3 Four Failure Families

| Family | Includes | Impact rank |
|---|---|---|
| **Ownership** | Authority vacuum, stagnation, case bouncing, "no one owns this" | #1 — destroys meta-trust ("can this system recover at all?") |
| **Communication** | No acknowledgment, clarity vacuum, update vacuum, restoration-confirmation vacuum, notification theater | #2 — orientation collapse |
| **Restoration-integrity** | Premature closure, restoration without compensation, closure-readiness stall, false closure | #3 — "fixed but not really" |
| **Recurrence/debt** | Failed Recovery Re-entry, repeat unfixed root cause, invisible Recovery Debt accumulation | #4 — compounding damage |

**Team evidence:** Reopen cases show 10.5pp lower R30 and 2× exit rate (analytics). Repeat-failure customers average 3.62 tickets/90d vs 1.59 for promoters (NPS data). 33% of incidents occur during night hours with zero automation (Divi). RDNI (Recharge Done, No Internet) is the highest trust-damage preventable failure — customer pays, service doesn't resume. **RDNI ownership split:** SQ detects (STATE=Unusable, FAULT_DOMAIN=platform_system); Recharge/Platform prevents (H8 fix); Recovery orchestrates customer-facing response.

### 6.4 Decision Inputs (Recovery-specific)

Recovery does not use Constraint/Intent/Belief primitives. Its decision inputs are:

| Input | Source | Purpose |
|---|---|---|
| SQ canonical emission | SQ Driver | Trigger source + technical state for restoration verification |
| Customer complaint (post-classification) | Issue Classification Layer | Reactive trigger + experiential evidence |
| Failed Recovery Re-entry detection | Self-computed (cross-case correlation) | Escalation + Recovery Debt increment |
| Compensation policy rules | Architecture / deployment | Rule-based compensation determination |
| DEPENDENT flag | State Machine v1.1 overlays | Recovery effort weighting per operating model C3 |
| Recovery Debt history | Self-maintained per service_instance_id | Longitudinal context for escalation and posture |

---

## §7 — PERSONALIZATION / CALIBRATION CONTRACT

### 7.1 What Can Be Calibrated

| Parameter | Default | Calibrated by | Input |
|---|---|---|---|
| Compensation formula weights | Equal weight per factor | Operating data | Severity × recurrence × DEPENDENT weighting |
| Communication update cadence | CP-REC-07 hours | Operating data | Case complexity, customer response pattern |
| Escalation timeouts per workflow transition | CP-REC-20, CP-REC-21, CP-REC-22 (workflow state timeouts); CP-REC-06, CP-REC-07 (communication SLAs) | Operating data | Current operational cadence |
| DEPENDENT cohort weighting (CP-REC-25) | 2× baseline | Operating data | Observed DEPENDENT-vs-baseline fragility ratios |
| Recovery Debt severity weights (CP-REC-24) | Equal (1×/2×/3× per severity tier) | Operating data | Which severities most predict repeat complaints, exit requests, and usage drops |

### 7.2 What Must NOT Be Personalized Per Customer

- Closure evidence requirements (3-of-4 rule) — same for all
- Recovery Doctrine — same for all
- Compensation eligibility rules — same for all (amounts may vary by incident, not by customer profile)
- Communication obligation types — same for all
- Constitutional protections (C1-C4) — same for all
- Whether Failed Recovery Re-entry is detected — same threshold for all

---

## §8 — INTERFACE CONTRACT

### 8.1 Reads-From *(v1.1: nine new consumed events; v1.2: SERVICE_TRANSFER_REQUESTED + CONTINUITY_STATE_CHANGED added)*

| Source | Signal / Event | Purpose |
|---|---|---|
| SQ Driver | QUALITY_STATE_CHANGED | Recovery trigger (proactive); technical restoration evidence. *(v1.2: pre-check suppression protocol applies — §4.4)* |
| SQ Driver | CLUSTER_DEGRADATION_DETECTED | Area-wide recovery trigger |
| B2I OS | BOOKING_DROPPED (attribution = CSP-execution or system) | Install-failure recovery trigger |
| Issue Classification Layer | Complaint classified as recovery_related | Reactive trigger + experiential evidence |
| Billing system | Payment error events | Billing-error recovery trigger |
| Credit Ledger | Compensation issuance confirmation | Update compensation tracking on issuance confirmation |
| State Machine v1.1 | DEPENDENT flag per service_instance | DEPENDENT weighting |
| Closure OS | CLOSURE_INITIATED | *(v1.1 — AMD-REC-04)* MANDATORY. Suppress new case creation (except b2i-failure). Existing cases continue. |
| Closure OS | CLOSURE_CONFIRMED | *(v1.1 — AMD-REC-04; v2.0: corrected from EXIT_CONFIRMED — rename cascade miss)* MANDATORY. Close all open cases with closure_reason = closure_confirmed. Settle outstanding compensation obligations. |
| Closure OS | RECALL_CANCELLED | *(v1.1)* MANDATORY. Lift new-case suppression. Resume normal Recovery triggering. |
| CL OS | TRANSFER_COMPLETED (A17) | *(v1.1 — AMD-REC-06)* MANDATORY. Close open cases with transfer-suspension closure; emit obligation carry to new SI. |
| CL OS | TRANSFER_CANCELLED (A18) | *(v1.1 — AMD-REC-06)* MANDATORY. Exit hold state; resume 3-of-4 standard closure rule. |
| CM OS | SERVICE_TRANSFER_REQUESTED | *(v1.2 — 1D.6)* MANDATORY. Apply transfer-closure checklist variant to open cases: skip SQ-Healthy condition, enter obligation carry to CM OS person-level ledger. |
| Communications layer | **COMMUNICATION_DELIVERY_STATUS_UPDATED (A16)** | ***(v1.1 — AMD-REC-05)* MANDATORY. Update delivery confirmation tracking. Distinguishes sent vs. delivered. SLA: update communication_state within 2 min of A16 receipt. *(v1.2 — 1D.5): Also governs closure condition #2 evaluation — DELIVERED=satisfied, FAILED=not satisfied, UNKNOWN=retry at T+4h.*** |
| CM OS | **IDENTITY_RESOLUTION_COMPLETED (A10)** | ***(v1.1 — I-CM-IDN-01, AMD-CM-16)* MANDATORY. SLA: governed by CP-CM-24 (SPR canonical) — 30 min. Update service_instance context for cases on this SI. Exception: DEVICE_REPLACED is NOT identity change and does not affect Recovery case context.** |
| Continuity OS / CAEO | ACTIVATION_WATCHDOG_ALERT (P7) | ***(v1.1 — Phase 2)* EXPECTED. Open activation-failure recovery case. Urgency: HIGH — customer paid but service not confirmed.** |
| **Continuity OS** | **CONTINUITY_STATE_CHANGED (showing RESERVATION_EXPIRED)** | ***(v1.2 — AMD-REC-07)* MANDATORY. When received for SI with open case: emit RECOVERY_CASE_HOLD_FLAG(plan_expiry_hold) to Continuity OS; set hold_reason = plan_expiry_hold; continue case work.** |
| **CRV / Payment infrastructure** | **RECHARGE_CONFIRMED (23b)** | ***(v2.0)* MANDATORY. When received for SI with open case in plan_expiry_hold: release hold. Emit RECOVERY_CASE_HOLD_FLAG(hold_lifted=true) to Continuity OS. Case continues under normal rules — plan is active again, no exit pressure. No action if no plan_expiry_hold active on this SI.** |
| Refund system | REFUND_FAILED (P3) | *(v1.1 — Phase 2)* EXPECTED. Update compensation state on refund failure. Re-trigger compensation pathway. |
| Refund system | REFUND_WRITTEN_OFF (P4) | *(v1.1 — Phase 2)* EXPECTED. Update compensation state on write-off. Log in recovery case history. |
| **B2I OS / Architecture** | **W1 WORK_ORDER_CANCELLED** | ***(Step 6 audit Jun 16 2026)* MANDATORY. Close any open pre-activation recovery cases tied to this service_instance_id. No activation = no entitlement to continued recovery on this SI. (Architecture v2.2 §1E.11 — SI mint unwind)** |
| **Payment OS** | **A3 OBLIGATION_SETTLEMENT_STATUS_UPDATED** | ***(Step 6 audit Jun 16 2026)* MANDATORY. Update case state if the obligation settlement affects an open recovery case (e.g. COMPLETED = close obligation leg; FAILED = re-escalate).** |
| **SQ Driver (T3 → T4)** | **CROSS_OS_FLAG_EMITTED** | ***(Step 6 audit Jun 16 2026)* MANDATORY (T4). Act on recovery flag when flag_type targets Recovery OS tier. SQ Driver T3 flag triggers T4 Recovery OS action. Governed by Constitution Steward audit.** |
| **Recovery OS (self)** | **A16 CASE_SLA_BREACHED (self-consumption)** | ***(Step 6 audit Jun 16 2026)* MANDATORY. On receipt of own A16 emission: auto-escalate case to next tier per CP-REC-SLA-T1–T5 ladder. At Tier 5: notify central ops immediately (CP-REC-SLA-T5). Escalation is automatic — no agent gate.** |
| **CL OS** | **A1 CONNECTION_CHANGED** | ***(Step 6 completeness check Jun 16 2026)* MANDATORY. Re-evaluate all open recovery cases against the new connection_id context. Connection change may affect root cause attribution, restoration evidence, and technical state tracking.** |

### 8.2 Writes-To (Semantic Event Contracts)

**RECOVERY_CASE_STATE_CHANGED** *(v1.1: consumer list updated — Continuity OS replaces Recharge OS; v1.2: version bumped to 1.2)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | recovery_case (attached to service_instance) |
| Partition key | service_instance_id |
| Authoritative emitter | Recovery OS |
| Semantic guarantee | The canonical recovery workflow state for this case has changed. Consumers can trust this as the authoritative recovery status. Technical state is authored by telemetry (SQ), not by Recovery workflow progression. Workflow advancement does NOT imply technical restoration. |
| Idempotency key | recovery_case_id + workflow_state + changed_at |
| Version | 1.2 |
| Required payload | recovery_case_id, service_instance_id, workflow_state, technical_state, communication_state, closure_readiness, escalation_state, changed_at |
| Optional payload | hold_reason, closure_reason |
| Consumer list | **Continuity OS (posture decision — AMD-CON-03: Recovery-first clearing rule; must confirm all cases closed before clearing normal posture)**, Relationship-State OS (classification input), Support tools (case visibility), Analytics, CM OS (INFORMATIONAL — store recovery case closure and Recovery Debt in person-level history; update obligation ledger on case closure) |

**RECOVERY_COMPENSATION_DETERMINED**

| Field | Value |
|---|---|
| Event class | COMMAND |
| Entity scope | recovery_case |
| Partition key | service_instance_id |
| Authoritative emitter | Recovery OS |
| Semantic guarantee | Recovery OS has determined compensation eligibility and amount per governing rules. At MVP: rule-recommended, human-approved before Credit Ledger execution. At maturity: auto-issued for calibrated standard cases. |
| Sequencing rule | **Standard cases:** must follow technical restoration confirmation — prevents compensating before knowing final severity. **Prolonged confirmed incidents** (multi-day, mass outages exceeding CP-REC-13 duration): interim restorative acknowledgment permitted while incident is ongoing ("we know this is ongoing, here's interim credit"). Final proportional compensation follows restoration. Interim and final are different mechanisms — interim is acknowledgment, final is proportional restoration. |
| Required payload | recovery_case_id, service_instance_id, compensation_type, amount, rule_applied, override_flag, approved_by, **compensation_stage** (interim / final), **incident_status** (ongoing / technically_restored), **proportionality_basis** (duration / severity / recurrence / dependent_weight — which factors drove the amount) |
| `compensation_type` values *(defined Jul 1 2026 — was previously an undefined enum, only ever filled in on the tech HTML, never in this spec)* | `EXTENSION` (primary) — service-period days added to the customer's plan, proportional to the outage per the compensation formula; not a cash refund. `COUPON` (secondary) — a discount/credit voucher applied toward a future recharge; also not cash. Consistent with this system's broader restorative-compensation pattern (see CM OS G9 / ARR OS D-018A): Wiom-caused-harm compensation is Wiom-created value, not money out. |
| `amount` formula inputs *(A-02, resolved Jul 1 2026)* | `outage_duration` = `triggered_at` (case opened) to `closed_at` (case closed) — but **only for cases that close via the normal `complete → closed` path.** A case that closes via `no_issue_confirmed` (§5.2, added Jul 1 2026) never emits this event at all, so a false-positive detection is never measured or compensated. `severity` = the SQ Driver quality state (`Degraded` / `Intermittent` / `Unusable`) recorded on the case at the time it was triggered — the same three values `CP-REC-24`'s tier weights are already defined against (1x/2x/3x), so this is a direct lookup, not a separate judgment call. |
| Consumer list | Credit Ledger (execution — must distinguish interim vs final for accounting), Continuity OS (cycle adjustment — interim may not trigger full cycle extension; final does), Constitution Steward (C3 audit — proportionality_basis enables proportionality review) |

**FAILED_RECOVERY_REENTRY_DETECTED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | Recovery OS |
| Semantic guarantee | Same root cause has recurred on the same service instance within the recurrence window. This is NOT a fresh incident — it is damage-compounding failure. Consumers should treat this as structurally more severe than a first-time incident. Recovery Debt has been incremented. |
| Idempotency key | service_instance_id + root_cause + detected_at |
| Version | 1.0 |
| Required payload | service_instance_id, original_case_id, new_case_id, root_cause_match_confidence, recovery_debt_current, detected_at |
| Consumer list | Continuity OS (Recovery-first posture), Relationship-State OS (fragility classification review), SQ Driver (root cause investigation trigger), Analytics |

**RECOVERY_COMMUNICATION_OBLIGATION**

| Field | Value |
|---|---|
| Event class | COMMAND |
| Entity scope | recovery_case |
| Partition key | service_instance_id |
| Authoritative emitter | Recovery OS |
| Semantic guarantee | Recovery OS has determined that a specific communication must be sent to preserve customer orientation. Recovery owns what must be sent and when. Communications layer owns how and through which channel. |
| Required payload | recovery_case_id, service_instance_id, communication_type (acknowledgment / eta / update / restoration_confirmed / closure_confirmed), content_requirements, urgency |
| Consumer list | Communications layer (delivery), Continuity OS (posture context) |

**RECOVERY_CASE_HOLD_FLAG (P6)** *(v1.1 — new event; v1.2: plan_expiry_hold reason + hold_lifted field added)*

| Field | Value |
|---|---|
| Event class | REQUEST |
| Entity scope | recovery_case |
| Partition key | service_instance_id |
| Authoritative emitter | Recovery OS |
| Semantic guarantee | Recovery OS is requesting that mandatory consumers apply hold posture for this recovery case. Continuity OS must suppress RESERVATION_EXPIRED while hold is active. Hold does NOT mean abandonment — case is suspended, ownership maintained, obligation carry pending. When hold_lifted = true, mandatory consumers must resume normal processing. |
| Idempotency key | service_instance_id + recovery_case_id + flagged_at |
| Version | 1.1 |
| Required payload | recovery_case_id, service_instance_id, hold_reason (transfer_in_progress / closure_suppression / plan_expiry_hold), flagged_at, expected_resolution_trigger (TRANSFER_COMPLETED / TRANSFER_CANCELLED / RECALL_CANCELLED / CLOSURE_CONFIRMED / CP-REC-19_expiry / RECHARGE_CONFIRMED), hold_lifted (boolean — true when emitting hold-release) |
| Consumer list | CM OS (notification suppression during hold — do not send routine communications on a held case), **Continuity OS (MANDATORY for plan_expiry_hold — suppresses RESERVATION_EXPIRED trigger per AMD-CON-16; do not reset posture during hold)**, ARR OS (do not escalate held case), Analytics |

**CASE_SLA_BREACHED (A16)** *(Phase 1A — Step 6 audit Jun 16 2026; SLA governance referenced in §19 CP-REC-16/17/18 and CP-REC-SLA-T1–T5)*

| Field | Value |
|---|---|
| Event class | FACT |
| Authoritative emitter | Recovery OS (when case age exceeds governed SLA threshold per CP-REC-16 / CP-REC-17 / CP-REC-18) |
| Entity scope | `service_instance_id` |
| Partition key | `service_instance_id` |
| Semantic guarantee | A recovery case has exceeded its governed SLA threshold. Compensation is mandatory, automatic, and immediate. No agent gate, no discretion, no delay. The escalation ladder (Tier 1–5) governs both the compensation amount and the internal Recovery OS response. |
| Idempotency key | case_id + sla_parameter + breach_timestamp |
| Schema version | 1.0 |
| Required payload | customer_id, service_instance_id, case_id, case_tier (1–5), sla_parameter (CP-REC-SLA-T1 through CP-REC-SLA-T5), sla_deadline, breach_timestamp, breach_duration_hours, cumulative_tier_time_hours |
| Consumers | CM OS (MANDATORY — trigger COMPENSATION_TRIGGERED immediately; default form: Restorative credit; exception: Financial Obligation SLA breach escalates existing refund obligation), Recovery OS self (MANDATORY — auto-escalate case to next tier; at Tier 5: notify central ops immediately per CP-REC-SLA-T5) |
| Compensation amount by tier *(added Jul 1 2026 — closes CM OS G9)* | T1/T2: `CP-REC-SLA-CREDIT-AMOUNT` flat credit only. T3: `CP-REC-SLA-CREDIT-AMOUNT` + pro-rata (daily_rate × affected-days, capped at pro-rata for the billing period — same methodology as D-P05, ARR OS §5.2). T4: same as T3 + ops escalation. T5: full D-P05 rate card (`CP-ARR-16/17/18`) — does not use `CP-REC-SLA-CREDIT-AMOUNT`. `CP-REC-SLA-CREDIT-AMOUNT` value: TBD, pending product pricing decision. |

### 8.3 Write-Back Prohibition

Recovery OS never writes to:
- SQ Driver (never reinterprets quality truth)
- Relationship-State OS (emits evidence; does not author classification)
- Continuity OS (emits signals; does not decide posture)
- Billing system (triggers Credit Ledger via compensation command; does not modify billing directly)
- Any customer-facing surface directly (emits communication obligations; Communications layer delivers)

---

## §9 — REQUIRED OUTPUTS & DEPENDENCIES

### 9.1 Required Outputs (Recovery builds these)

| # | Output | What it produces |
|---|---|---|
| 1 | **Canonical recovery state-of-record** per service_instance_id | Unified, authoritative recovery case tracking — not derived from CRM tickets |
| 2 | **Governed closure verification** | 3-of-4 evidence integration (2-of-3 during transfer-suspension) — no closure without multi-evidence confirmation |
| 3 | **Failed Recovery Re-entry detection** | Cross-case correlation: same root cause + same service_instance within window = damage-compounding signal |
| 4 | **Recovery Debt tracking** | Per-service_instance longitudinal damage accumulation with severity weighting |
| 5 | **Communication obligation emission** | Structured obligations per recovery stage + delivery confirmation tracking |
| 6 | **Compensation determination** | Rule-based eligibility + amount + override governance |
| 7 | **Recovery history visibility** | Support + Continuity OS + Relationship-State OS can query recovery state per service_instance |
| 8 | *(v1.1)* **Recovery Case Hold Flag** | Communicates hold state to consumers when cases are suspended |
| 9 | *(v1.1)* **Obligation carry on transfer** | Recovery history context carried to new SI on TRANSFER_COMPLETED |
| 10 | *(v1.2)* **RECOVERY_SUPPRESSED log** | Structured audit record when suppression fires on QUALITY_STATE_CHANGED (1D.4) |
| 11 | *(v1.2)* **Plan-expiry hold request** | RECOVERY_CASE_HOLD_FLAG(plan_expiry_hold) to Continuity OS on RESERVATION_EXPIRED with open case (AMD-REC-07) |
| 12 | *(Phase 1A)* **CASE_SLA_BREACHED (A16)** | Automatic SLA-breach signal emitted per CP-REC-SLA-T1–T5 ladder; triggers mandatory compensation at CM OS and auto-escalation within Recovery OS (Step 6 audit Jun 16 2026) |

### 9.2 Required Dependencies (Recovery does NOT build or own)

| # | Dependency | Owned by |
|---|---|---|
| 1 | **SQ Driver canonical emission** | SQ Driver — must be live for proactive triggers |
| 2 | **Issue Classification Layer** | Neutral infrastructure — routes complaints before Recovery |
| 3 | **Credit Ledger** | Infrastructure — executes compensation commands |
| 4 | **Communications layer** | Infrastructure — delivers communication obligations |
| 5 | **IE team telemetry** | IE team — technical restoration evidence source |

---

## §10 — CONFLICT RESOLUTION

### 10.1 Evidence Hierarchy for Recovery State

| Rank | Evidence source | Authority |
|---|---|---|
| 1 | Telemetry (for technical restoration) | Canonical — authors TECHNICAL_STATE |
| 2 | System/workflow events | Authors workflow progression |
| 3 | Structured customer evidence | Contributes to experiential verification — does NOT author state unilaterally |
| 4 | Support-entered evidence | Workflow progression (bounded); enrichment |
| 5 | CSP-entered evidence | Operational evidence assertion — does NOT author restoration |

**Ticket closure by any actor is NOT evidence of recovery completion.** Only governed 3-of-4 verification = complete.

### 10.2 Customer Silence vs Contradiction Asymmetry

Customer contradiction matters strongly → reduce confidence, trigger investigation, case stays open.
Customer silence matters weakly → ambiguous, not negative. Stable telemetry + customer silence over time → confidence can rise.

Without this asymmetry, every non-responsive customer permanently weakens recovery state — creating perverse architecture where the system gets weaker as customers ignore it.

---

## §11 — METRICS & FALSIFICATION

### 11.1 Metric Separation

| Category | Metric | Role |
|---|---|---|
| Business outcome (reported) | Structural amplification rate — share of quality-caused lapses with recovery-failure signatures in preceding window (F4 measurement) | Validates Recovery prevents temporary → permanent conversion |
| **OS integrity (governing)** | **% of recovery cases satisfying all five closure-integrity conditions within evaluation window** | Governs Recovery OS health |

**"Stable recovery" = ALL of:** operational restoration completed + customer informed + no unresolved recurrence + no Failed Recovery Re-entry + no repeat complaint, exit/refund request, or usage drop (while telemetry healthy) within window. Decomposed, observable.

### 11.2 Secondary Metrics (with anti-Goodhart pairings)

| Metric | Anti-Goodhart pair |
|---|---|
| Time-to-acknowledgment | Must be substantive, not auto-bot (performative acknowledgment = failure) |
| Time-to-resolution | Must satisfy stable-recovery definition, not just system-closed |
| Ownership-continuity rate | Context-preservation across handoffs, not just single-owner |
| Proportional-restoration compliance | Compensation not performative (token credits to close tickets) |
| Repeat-incident rate (same root cause) | Distinguish unrelated from same-cause recurrence |
| Recovery Debt distribution across active stock | High-debt customers may not be complaining; absence ≠ healthy |
| Failed Recovery Re-entry rate | High rate = systemic failure |
| Recovery Communication Coverage | % of cases where required updates reached reporter AND creating person |
| Orientation integrity | Customer can articulate state / expectation / action — NOT message count (anti-notification-theater) |

**Explicitly dropped:** customer recharges after failure (trust outcome, not recovery quality), CSAT about recovery alone (emotional, gameable), single composite "recovery score" (Decomposed-Truth-Only), trust trajectory prediction (Observed-Truth-Only).

### 11.3 Architecture Falsification

| Failure mode | Signature |
|---|---|
| Silent abandonment persists | Cases open but no acknowledgment, no communication, no owner |
| Fake closure persists | Closure rate high but repeat-complaint rate also high |
| Recovery Debt invisible | No longitudinal tracking; each incident treated in isolation |
| Notification theater | Many messages but customer orientation metric low |
| Compensation politics | Override rate increasing; standard cases getting discretionary treatment |
| Administrative closure optimization | Agents rewarded for throughput; closure without evidence integration |

---

## §12 — INVARIANTS

| Code | Name | Rule |
|---|---|---|
| INV-REC-01 | Ticket Closure ≠ Recovery | Ticket closure by support, CSP, or any actor is NOT evidence of recovery completion. Only governed 3-of-4 evidence verification = complete. |
| INV-REC-02 | Trust Not Authored | Recovery OS never directly authors "trust restored" or "trust decayed." It emits Tier 1 evidence; Relationship-State OS classifies. |
| INV-REC-03 | SQ Truth Never Rewritten | Recovery consumes SQ canonical emission. Recovery may NOT reinterpret outages, reinterpret attribution, soften severity, or redefine fault domains. One-directional: SQ → Recovery. |
| INV-REC-04 | Owner Always Assigned | Every open recovery case must have a non-null owner_id at all times. Ownership gap = architectural failure. |
| INV-REC-05 | Recovery Debt Coexists with Closure | Cases can close while Recovery Debt remains active. They are different layers. Recovery Debt is longitudinal memory, not closure prevention. |
| INV-REC-06 | Compensation Rule-Based | Compensation determined by policy rules, not agent discretion alone. All overrides audit-logged. Constitution Steward audits C3 compliance. |
| INV-REC-07 | CSP Dispatch Requires Customer Signal | CSP dispatch (Tier 5) never authorized by telemetry alone. Requires customer-side signal OR overwhelming multi-source evidence with sustained duration. |
| INV-REC-08 | Deterministic Composites Only | Recovery uses rule-based multi-signal synthesis. Statistical inference / ML models are outside Recovery's scope. |
| INV-REC-09 | Communication Is Obligatory | Communication obligations (acknowledgment, ETA, updates, restoration confirmation, closure confirmation) are architectural requirements, not optional best-practice. |
| INV-REC-10 | No Emotional State Authoring | "Customer sounded upset," agent judgment of trust, tone analysis, subjective sentiment — forbidden as state-authoring or Recovery Debt inputs. |
| INV-REC-11 | Silence ≠ Contradiction | Customer silence is ambiguous, not negative. Customer contradiction matters strongly. Without this asymmetry, every non-responsive customer weakens recovery state. |
| INV-REC-12 | Failed Recovery Re-entry Is First-Class | Repeat case within recurrence window is damage-compounding failure, NOT a fresh incident. Different escalation posture, compensation logic, urgency weighting. |
| INV-REC-13 | 24/7 Recovery | Recovery detection and case management must operate continuously. Night incidents (33% of all incidents per team data) cannot be excluded. |
| INV-REC-14 | Extensions Before Coupons | Plan extensions are the primary C3 compensation mechanism (proportional, directly experienced). Coupons are secondary. Team data confirms extensions produced strong results in experiments despite being operationally dormant currently — fix the extension mechanism, don't accept coupon-only. |
| INV-REC-15 | No ETA Optimism | Agents may extend ETA conservatively; cannot shorten below baseline rule (CP-REC-27). No false precision ETAs. Low-confidence cases get "next update by X" rather than "resolved by Y." |
| INV-REC-16 | Closure Window Suppression | Recovery OS must NOT open new recovery cases (except b2i-failure category) when CLOSURE_INITIATED is active on the service_instance_id. Existing open cases continue to completion. Violation = contradictory obligations on closing SI. (AMD-REC-04, v1.1) |
| INV-REC-17 | Transfer Obligation Carry | On TRANSFER_COMPLETED (A17), Recovery OS must emit obligation carry context to new service_instance_id within CP-REC-28 window. Recovery history must NOT be lost at transfer. Violation = new SI starts with no recovery debt awareness despite history. (AMD-REC-06, v1.1) |
| INV-REC-18 | Communication Delivery Confirmation | Recovery OS must update communication_state delivery tracking within 2 min of receiving A16 COMMUNICATION_DELIVERY_STATUS_UPDATED. Failure to track delivery status separately from sent status = fake communication compliance. (AMD-REC-05, v1.1) |
| INV-REC-19 | Hold State Ownership Non-Null | Owner_id must remain non-null while a case is in hold state. Hold is not an abandonment state — it is a supervised suspension. INV-REC-04 applies in hold. (v1.1) |
| INV-REC-20 | CAEO Suppression Exception | Recovery OS suppression rules (AMD-REC-04) apply to service quality failure cases. They do NOT suppress b2i-failure cases (install failures, activation failures). ACTIVATION_WATCHDOG_ALERT (P7) is an EXPECTED trigger regardless of CAEO BLOCKED status — the watchdog fires precisely when activation is failing. (AMD-REC-04 exception, v1.1) |
| INV-REC-21 | Plan-Expiry Hold Emission | When RESERVATION_EXPIRED is received for a service_instance_id with an OPEN recovery case, Recovery OS MUST emit RECOVERY_CASE_HOLD_FLAG(plan_expiry_hold) to Continuity OS before the RESERVATION_EXPIRED handoff to Closure OS can proceed. Recovery OS must NOT silently close or abandon a case on plan expiry. Violation = customer exits with live Recovery obligation discharged without compensation or closure. (AMD-REC-07, v1.2) |
| INV-REC-22 | CLOSURE_FINAL Permanent Suppression | Recovery OS must NEVER open a new Recovery case on a service_instance_id in CLOSURE_FINAL state. This suppression has no re-evaluation path. Any RECOVERY_SUPPRESSED log on CLOSURE_FINAL must be tagged as permanent. Violation = phantom Recovery obligations on a terminated SI. (1D.4, v1.2) |
| INV-REC-23 | Delivery-Status Closure Non-Waivable | Closure condition #2 (customer informed) MUST be evaluated using COMMUNICATION_DELIVERY_STATUS_UPDATED. The condition may NOT be waived regardless of delivery status. "Message sent" alone is never sufficient. If DELIVERED: satisfied. If FAILED or UNKNOWN: alternate channel required. (1D.5, v1.2) |

---

## §13 — TRADE-OFFS

| Code | Trade-Off | Chosen | Why Acceptable |
|---|---|---|---|
| TRD-REC-01 | Multi-dimensional state model vs single linear workflow | Multi-dimensional | More complex but captures independent progression. Single workflow forces false synchronization. |
| TRD-REC-02 | Governed closure vs agent-discretion closure | Governed (3-of-4 evidence) | Slower closure but prevents fake closure. Administrative optimization is the dominant current failure. |
| TRD-REC-03 | Rule-recommended + human-approved compensation vs auto-issuance | Human-approved at MVP | Slower but prevents false-positive compensation from uncalibrated system. Auto-issue at maturity. |
| TRD-REC-04 | Recovery Debt as longitudinal memory vs closure-blocking | Longitudinal memory (coexists with closure) | Prevents infinite-open-case drift while preserving compounding-damage tracking. |
| TRD-REC-05 | Cost-tiered triggering vs flat response | Cost-tiered (5 tiers) | More complex rules but prevents false-positive CSP dispatch. Evidence threshold scales with cost. |
| TRD-REC-06 | Recovery emits communication obligations vs Recovery sends directly | Emits obligations (Communications layer delivers) | Preserves one-direction-flow. Prevents Recovery from duplicating Continuity OS's customer communication channel. |

---

## §14 — STRUCTURAL ASSUMPTIONS

| Code | Assumption | Detail |
|---|---|---|
| ASM-REC-01 | SQ Driver Operational | SQ Driver must be emitting canonical quality state for proactive Recovery triggers. Without SQ, Recovery operates reactively only. |
| ASM-REC-02 | Credit Ledger Available | Credit Ledger can execute compensation commands programmatically. Team data confirms extensions are dormant — extension mechanism must be restored before Recovery compensates via extensions (INV-REC-14). |
| ASM-REC-03 | Communications Layer Available | A channel-delivery infrastructure exists for push, SMS, chat, voice. Recovery emits obligations; delivery is not Recovery's build. |
| ASM-REC-04 | Support Tool Supports Recovery State | Support tools can display and progress Recovery case state — not just CRM ticket status. |
| ASM-REC-05 | Issue Classification Layer Routes | Non-recovery complaints exit before Recovery processing. |
| ASM-REC-06 | Telemetry-Pipe Health Verification Available | SQ Driver can distinguish "router dead" from "telemetry pipe broken" — critical for Recovery to trust technical restoration signal. |

---

## §15 — FAILURE MODES & ROLLBACK

| Code | Failure | Response |
|---|---|---|
| FM-REC-01 | Acknowledgment vacuum (nobody acknowledges to customer) | Auto-acknowledgment for proactive cases. For reactive: workflow timeout at CP-REC-20 → auto-escalation. |
| FM-REC-02 | Orphaned detection (system knows, nothing happens) | Tier 2 nudge triggered automatically. Case opened in Recovery OS even without customer complaint. |
| FM-REC-03 | Silent workflow (ticket open, customer never informed) | Communication obligation engine triggers ack-sent check. Missing ack within CP-REC-06 → auto-send + flag. |
| FM-REC-04 | Premature restoration declaration | Technical_state authored by telemetry only. Workflow cannot advance to verification_pending without telemetry confirmation. |
| FM-REC-05 | Restoration without compensation | Restoration-integrity check: if C2 obligation exists (Wiom-side fault) and no RECOVERY_COMPENSATION_DETERMINED has been emitted → flag for compensation review. |
| FM-REC-06 | Closure without evidence | 3-of-4 evidence rule prevents. System auto-rejects closure request when insufficient evidence. |
| FM-REC-07 | Failed Recovery Re-entry undetected | Cross-case correlation runs on every new case creation. Same root cause + same service_instance within window = auto-detected. |
| FM-REC-08 | Night incident unhandled | INV-REC-13 enforces 24/7 operation. Night telemetry processing must generate same emissions as daytime. |
| FM-REC-09 | RDNI (Recharge Done, No Internet) | SQ detects (STATE=Unusable, FAULT_DOMAIN=platform_system). Recovery opens case proactively. Highest urgency — customer demonstrated payment intent + zero delivery. H8 integration prevents this category entirely. |
| FM-REC-10 | Compensation override abuse | All overrides audit-logged. Constitution Steward reviews override rate. Override rate increasing = policy or rule gap, not healthy discretion. |
| FM-REC-11 | Agent closes case prematurely | System auto-rejects if 3-of-4 evidence not met. Agent can submit closure request; system verifies. |
| FM-REC-12 | New case opened during CLOSURE_INITIATED window (suppression violated) | Contradictory obligations on closing SI. Investigate suppression logic. Close the erroneously opened case with closure_reason = suppression_violation. |
| FM-REC-13 | A16 delivery status not consumed; sent ≠ delivered confusion | Communication compliance is falsely recorded. Orientation integrity metric is contaminated. Diagnose A16 consumer SLA. Audit cases where communication_state shows sent but no delivery confirmation received. |
| FM-REC-14 | Transfer obligation carry not emitted | New SI starts with no recovery debt context. Returning / transferred customer's history is invisible. Chase Recovery OS obligation carry emission. |
| FM-REC-15 | REFUND_FAILED (P3) not consumed; compensation obligation not re-triggered | Customer believes compensation was processed; actual refund failed. Investigate refund-failure pathway. Re-trigger compensation obligation. |
| FM-REC-16 | RESERVATION_EXPIRED fires with open case; RECOVERY_CASE_HOLD_FLAG not emitted | Customer routed to exit while Recovery case is active. Obligation carry to CM OS does not happen. Investigate AMD-REC-07 trigger logic. Audit CONTINUITY_STATE_CHANGED consumption. |
| FM-REC-17 | RECOVERY_SUPPRESSED log not written on suppression | Suppression fires silently; ops cannot audit whether suppression is masking real obligations. Diagnose §4.4 logging path. Audit SIs with CAEO_BLOCKED or CLOSURE_IN_PROGRESS flags where QUALITY_STATE_CHANGED arrived. |
| FM-REC-18 | Closure condition #2 waived without DELIVERED status | Fake closure — condition treated as satisfied on sent status only. INV-REC-23 violated. Audit cases where closure condition #2 was marked satisfied without DELIVERED confirmation from A16. |

---

## §16 — FEEDBACK LOOPS

### Recovery OS Participates In

| Loop | Recovery Role |
|---|---|
| SQ emission → Recovery trigger → restorative pathway | Primary operational flow |
| Recovery signals → Continuity OS posture | Recovery emits case state + closure readiness + recurrence; Continuity OS adjusts posture |
| Recovery signals → Relationship-State OS classification | Recovery emits Tier 1 trust-impact evidence; Relationship-State OS classifies |
| Recovery compensation → Credit Ledger → Continuity cycle | Recovery determines; Credit Ledger executes; Continuity OS adjusts |
| Failed Recovery Re-entry → escalated posture + Recovery Debt | Cross-case compounding detection |

### Does NOT Participate In

| Loop | Why |
|---|---|
| Quality truth production | SQ Driver — Recovery consumes, never produces |
| Continuity OS posture decisions | Continuity OS — Recovery emits, Continuity OS decides |
| Customer relationship classification | Relationship-State OS — Recovery emits evidence, Relationship-State OS classifies |
| Infrastructure repair | IE team — Recovery routes, IE executes |

---

## §17 — DEFERRED DECISIONS

### 17.1 Build-Blocking

| Decision | Owner |
|---|---|
| Extension mechanism restoration (currently dormant) | Engineering — must work before INV-REC-14 can be enforced |
| SQ Driver emission availability timeline | SQ Owner + Engineering |
| Support tool Recovery-state interface | Engineering + PM |

### 17.2 Launch-Blocking

| Decision | Owner |
|---|---|
| Compensation formula factor weights | Architecture review with operating data |
| Recovery Debt calibration (window CP-REC-23, severity weights CP-REC-24, recurrence threshold) | Recovery Owner + Architecture |
| Communication update cadence intervals (CP-REC-07) | Recovery Owner + Communications team |
| Cost-tier threshold calibration (Tier 2 rate limit CP-REC-26, Tier 5 evidence threshold) | Recovery Owner + Architecture |
| **Ownership continuity operational protocols** — shift-change handoff rules, ownership-transfer conditions, CSP-vs-support dispute resolution, escalation-ownership chain, "when does owner become null" prevention | Recovery Owner + Support lead. Architecture defines INV-REC-04 (never null); operations define the procedures that enforce it. |
| Obligation carry window (CP-REC-28) *(v1.1)* | Recovery Owner — how long after transfer to surface prior-SI recovery history to agents |
| **RECOVERY_COMPENSATION_DETERMINED approval mechanism** *(added Jul 1 2026)* | Spec says "human-approved before Credit Ledger execution" at MVP but never defines: who is authorized to approve (any Recovery agent? a specific role?), what interface they use, whether there's a timeout, and what happens if a case sits unapproved. The number being approved is rule-computed (not agent-invented) — `override_flag` exists separately for the rare case where an approver corrects an outlier. Recovery Owner + Engineering — until resolved, this event cannot reach Credit Ledger execution in production. |
| REFUND_WRITTEN_OFF recovery path *(v1.1)* | Recovery Owner + Finance — what Recovery obligation remains when refund is written off |

### 17.3 Post-Launch Tunable

| Decision | Owner |
|---|---|
| Recovery Debt full formula (weighted + decay) | Tune from operating data after MVP count formula validates |
| Auto-compensation for calibrated standard cases | Tune after false-positive rate calibrates |
| DEPENDENT cohort weighting multipliers | Tune from observed fragility ratios |
| Closure evidence timeout for absent experiential layer (CP-REC-12) | Tune from operating data |

### 17.4 Future-OS Dependency

| Decision | Which OS |
|---|---|
| Customer trust state classification from Recovery signals | Relationship-State OS |
| **Silent fragility detection** — customers who experience bad recovery but never complain, never exit, silently lose trust with no behavioral signal visible to Recovery. This is structurally outside Recovery's detection capability and is acknowledged, not a defect. Relationship-State OS owns this detection when it exists. Until Relationship-State OS is live, silent fragility is a known system-wide gap — same structural gap as SQ's silent quality failures. | Relationship-State OS |
| Cluster/locality Recovery Debt rollups | Future sophistication |
| Full five-tier cost model | Target-state, not MVP |
| Multi-dimensional quality measurement per recovery | Target-state |

---

## §18 — VERSION HISTORY

| Version | Date | Key Changes |
|---|---|---|
| v1.0 | May 18, 2026 | Initial spec from first-principles (2,600 lines) + team data. Multi-dimensional state model (4 primary + 2 derived + 1 aggregate). Recovery Debt with severity-weighted MVP. 3-of-4 evidence closure + experiential-absence timeout. Cost-tiered triggering (5 tiers). 4 semantic event contracts. MVP scope locked. Team data grounded: 704K/21% notification, reopen 10.5pp R30 drop, night 33%, RDNI, extension dormancy. **Pre-lock amendments:** (1) Metric reworded to "five closure-integrity conditions" — avoids self-reference. (2) Trust-inference language replaced with observable behaviors throughout. (3) Operational theater added as third Recovery Doctrine corollary. (4) Restorative proportionality doctrine added (C3 anchor). (5) Interim compensation for prolonged incidents added as separate mechanism (CP-REC-14). (6) Customer-orientation integrity examples (good vs bad communication). (7) Ownership continuity operational protocols added to launch-blocking. (8) Silent fragility acknowledged as Relationship-State OS dependency, not Recovery gap. Total: 15 invariants, 6 trade-offs, 6 assumptions, 11 failure modes, 15 parameters, 4 semantic event contracts, 7 outputs, 5 dependencies. |
| **v1.1** | **June 8, 2026** | **Roll-in — Gate A GO (Satyam). §4.1: four-tier entity hierarchy + product_id (AMD-EH). §4.4 new: Recovery Case Suppression Rules — no new cases on CLOSURE_INITIATED or CAEO BLOCKED, except b2i-failure (AMD-REC-04). §5.3: Transfer-Suspension Variant — 2-of-3 closure when TRANSFER_IN_PROGRESS; obligation carry on A17; resume on A18 (AMD-REC-06). §8.1: nine new consumed events — A16 COMMUNICATION_DELIVERY_STATUS_UPDATED (delivery tracking, AMD-REC-05), A10 IDENTITY_RESOLUTION_COMPLETED (SLA: CP-CM-24 / 30 min per SPR — OS-spec local CP-REC-16 / 15 min superseded, AMD-CM-16), CLOSURE_INITIATED (suppression), CLOSURE_CONFIRMED (close all), RECALL_CANCELLED (resume), A17 TRANSFER_COMPLETED + A18 TRANSFER_CANCELLED (transfer-suspension), P7 ACTIVATION_WATCHDOG_ALERT (activation-failure case), P3 REFUND_FAILED + P4 REFUND_WRITTEN_OFF (compensation state). §8.2: RECOVERY_CASE_HOLD_FLAG (P6) new emitted event; consumer list updated — Continuity OS replaces Recharge OS throughout. "Recharge OS" → "Continuity OS" systemwide. INV-REC-16–20 added. FM-REC-12–15 added. CP-REC-16 (identity SLA — OS-spec local 15 min; SPR canonical CP-CM-24 = 30 min), CP-REC-17 (2-of-3 transfer rule), CP-REC-18 (obligation carry window, TBD) added. Locked by Satyam — Gate A GO (8 Jun 2026).** |
| **v1.2** | **June 11, 2026** | **Phase 1D + Phase 2 roll-in. §4.4: RECOVERY_SUPPRESSED logging protocol — reason codes CAEO_BLOCKED and CLOSURE_IN_PROGRESS; CLOSURE_FINAL handling explicit (permanent suppression, no re-evaluation path) (1D.4). §5.3: closure condition #2 delivery-status evaluation rule — DELIVERED=satisfied, FAILED=not satisfied, UNKNOWN=retry T+4h (1D.5). §5.3: SERVICE_TRANSFER_REQUESTED transfer-closure checklist variant — skip SQ-Healthy condition, replace with obligation-carry to CM OS person-level ledger (1D.6). §5.7 NEW: Open Case + Plan Expiry Deadlock Protection — RECOVERY_CASE_HOLD_FLAG(plan_expiry_hold) emitted to Continuity OS on RESERVATION_EXPIRED with open case; hold for CP-REC-19 days; obligations carry on hold expiry (AMD-REC-07). §8.1: SERVICE_TRANSFER_REQUESTED (from CM OS) + CONTINUITY_STATE_CHANGED added as consumed events. §8.2: RECOVERY_CASE_HOLD_FLAG payload extended (hold_lifted field; plan_expiry_hold reason). §9.1: outputs 10–11 added. INV-REC-21–23 added. FM-REC-16–18 added. §19: CP-REC-19 added (default 7 days, range 3–14). Locked June 11, 2026.** |
| **v1.3** | **June 12, 2026** | **Rename cascade only: EXIT_INITIATED → CLOSURE_INITIATED, Exit OS → Closure OS, EXITED_FINAL → CLOSURE_FINAL, exit_suppression → closure_suppression throughout. Rename cascade miss: EXIT_CONFIRMED → CLOSURE_CONFIRMED was NOT applied in v1.3 — corrected in v2.0. No new spec content.** |
| **v2.0** | **June 15, 2026** | **Consolidation. All v1.1/v1.2/v1.3 amendments fully integrated into single authoritative document. All placeholder "(Unchanged from v1.0)" sections expanded verbatim from source versions (§4.3, §5.4, §6, §7, §9.2, §10, §11, §13, §14, §16, §17, Appendix B). Rename cascade miss fixed: EXIT_CONFIRMED → CLOSURE_CONFIRMED throughout (§4.4, §5.1, §5.2, §8.1, §8.2 P6 event). hold_reason enum: exit_suppression → closure_suppression applied (§4.2, §8.2). §18 v1.3 row and v2.0 row added. Cross-OS deps updated to v2.0. §19 fully canonicalized to SPR v2.7 IDs (Step 4C complete). 9 new SPR params CP-REC-20–28 added. CP-REC-19 = 7 days canonical. All SPR IDs cited inline in OS body (Step 4D complete).** |
| **v2.0** | **June 16, 2026** | **Step 6 post-consolidation registry audit + completeness check. 6A (1 gap): A16 CASE_SLA_BREACHED contract added to §8.2 — referenced 12× in §19 SLA params but §8.2 contract never written during v1.1 amendments. §9.1 output 12 added. 6B (5 gaps total): §8.1 rows added for W1 WORK_ORDER_CANCELLED (close pre-activation cases), A3 OBLIGATION_SETTLEMENT_STATUS_UPDATED (update case state), CROSS_OS_FLAG_EMITTED (T4 recovery flag), A16 self-consumption (auto-escalate tier ladder), A1 CONNECTION_CHANGED (re-evaluate cases against new connection context — found in completeness check). 6C: CLEAN. Also: RR A10 Recovery OS restored to MANDATORY — consuming OS self-commitment (§8.1) overrides emitter floor expectation; ESR/CM OS EXPECTED is the emitter's view, not the consuming OS's obligation.** |
| **v3.0 addendum** | **July 1, 2026** | **CP-REC-SLA-CREDIT-AMOUNT added (closes CM OS G9 readiness-eval gap): a single flat restorative-credit parameter for CASE_SLA_BREACHED Tiers 1–4 (T1/T2 = credit only; T3/T4 = credit + pro-rata, reusing the existing D-P05 daily_rate × affected-days methodology from ARR OS §5.2 — no new formula invented). T5 unaffected, still uses the full D-P05 rate card. Value: TBD, pending product pricing decision — parameter now has a canonical home, the number itself is a separate, still-open call. §8.2 CASE_SLA_BREACHED contract and §19 both updated. *(Note: this file has no other v3.0-dated changelog entry above this one — the June 22 2026 filename bump to v3.0 was not accompanied by a §18 row at the time; not addressed here, out of scope for this change.)*** |
| **v3.0 addendum 2** | **July 1, 2026** | **Readiness-eval fixes (Recovery OS v3.0 eval, 2026-06-23) — `compensation_type` formally defined for `RECOVERY_COMPENSATION_DETERMINED` (§8.2): `EXTENSION` (primary — service-period days added, proportional to outage) or `COUPON` (secondary — discount/credit toward future recharge). Neither is cash. This closes a real gap — the value was previously only ever defined in the tech HTML, never in this spec. §17.2 — added "RECOVERY_COMPENSATION_DETERMINED approval mechanism" as a launch-blocking deferred decision: the spec says approval is required at MVP but never defines who approves, what interface, or what happens on timeout; left open pending Recovery Owner + Engineering decision (not resolved in this pass).** |
| **v3.0 addendum 3** | **July 1, 2026** | **Closes A-02 (compensation formula gaps) and a new state-machine gap discovered while resolving it. §5.2: new transition — `triggered`/`acknowledged` → `closed` on customer-confirmed-no-issue or SQ Driver fault retraction, pre-work only (before `in_progress`); `closure_reason = no_issue_confirmed`; no `RECOVERY_COMPENSATION_DETERMINED` is ever emitted for a case closing this way. This closes a real gap the original eval didn't catch: previously there was no defined path for a proactively-opened case that turns out to be a false positive — every case had to traverse the full evidence-based close. §8.2 `amount` formula inputs resolved: `outage_duration` = `triggered_at` to `closed_at`, only for cases closing via the normal `complete → closed` path (false positives are filtered out structurally, never measured); `severity` = SQ Driver's quality state (Degraded/Intermittent/Unusable) at trigger time, a direct lookup against `CP-REC-24`'s existing tier weights, not a separate signal.** |

### Cross-OS Version Dependencies

| This OS Version | Requires |
|---|---|
| Recovery OS v2.0 | SQ Driver v1.1 (QUALITY_STATE_CHANGED v1.1 — connection_id primary; proactive trigger, technical restoration evidence) |
| Recovery OS v2.0 | B2I OS v3.3 (BOOKING_DROPPED for install-failure trigger) |
| Recovery OS v2.0 | Credit Ledger (compensation execution) |
| Recovery OS v2.0 | Communications layer (obligation delivery + A16 COMMUNICATION_DELIVERY_STATUS_UPDATED) |
| Recovery OS v2.0 | Closure OS v1.3 (CLOSURE_INITIATED suppression, CLOSURE_CONFIRMED close-all, RECALL_CANCELLED resume — AMD-REC-04) |
| Recovery OS v2.0 | CL OS (TRANSFER_COMPLETED A17, TRANSFER_CANCELLED A18 — AMD-REC-06 transfer-suspension) |
| Recovery OS v2.0 | CM OS v1.3 (IDENTITY_RESOLUTION_COMPLETED A10 — AMD-CM-16, CP-CM-24 / 30-min SLA; SERVICE_TRANSFER_REQUESTED — 1D.6 transfer-closure checklist) |
| Recovery OS v2.0 | ESR v2.3 (RECOVERY_CASE_HOLD_FLAG P6 schema) |
| Recovery OS v2.0 | Continuity OS v1.3+ (CONTINUITY_STATE_CHANGED — AMD-REC-07 plan-expiry hold; Continuity OS must implement AMD-CON-16 to honor hold request) |

---

## §19 — PARAMETERS & THRESHOLDS

> **Step 4C complete (v2.0 — June 15, 2026).** All OS-spec local IDs replaced with SPR v2.5 canonical IDs. For values and ranges, see SPR v2.5 Section 3. 9 new params (CP-REC-20–28) added to SPR v2.5 for OS concepts previously unregistered. CP-REC-19 canonical value = 7 days (OS spec authoritative). Three entries below have no SPR param by design (doctrinal / structural rules).

### 19.1 — SPR Canonical Parameters (SPR v2.5 Section 3)

| SPR ID | Name | OS body reference |
|---|---|---|
| **CP-REC-01** | Recovery case auto-open DEGRADED duration | §6.2 cost-tiered triggering |
| **CP-REC-02** | Recovery case auto-open CRITICAL duration | §6.2 cost-tiered triggering |
| **CP-REC-03** | Recurrence window for failed-recovery detection | §4.2 schema; §6.3 FAILED_RECOVERY_REENTRY_DETECTED trigger |
| **CP-REC-04** | Recovery Debt increment per recurrence | §4.3 Recovery Debt |
| **CP-REC-05** | Recovery Debt maximum threshold | §4.3 Recovery Debt |
| **CP-REC-06** | Communication obligation SLA — initial acknowledgment | §8.2 RECOVERY_COMMUNICATION_OBLIGATION; FM-REC-03 |
| **CP-REC-07** | Communication obligation SLA — update cadence | §7.1 calibration |
| **CP-REC-08** | Escalation tier auto-advance window | §5.2 escalation transitions |
| **CP-REC-09** | Interim compensation eligibility threshold | §8.2 RECOVERY_COMPENSATION_DETERMINED sequencing rule |
| **CP-REC-10** | Root cause match confidence — high | §4.2 schema (root_cause_match_confidence) |
| **CP-REC-11** | Root cause match confidence — medium | §4.2 schema |
| **CP-REC-12** | Case closure readiness window (experiential-absence timeout) | §5.3 closure rule #4 |
| **CP-REC-13** | Prolonged incident auto-interim threshold | §8.2 RECOVERY_COMPENSATION_DETERMINED: cases exceeding CP-REC-13 → interim acknowledgment permitted |
| **CP-REC-14** | Prolonged incident compensation rule trigger | §8.2 RECOVERY_COMPENSATION_DETERMINED |
| **CP-REC-15** | Recovery case max active per service_instance | §4.2 schema |
| **CP-REC-16** | SLA Tier 1 case duration limit | CASE_SLA_BREACHED (A16) Tier 1 threshold |
| **CP-REC-17** | SLA Tier 2 case duration limit | CASE_SLA_BREACHED (A16) Tier 2 threshold |
| **CP-REC-18** | SLA Tier 3 case duration limit | CASE_SLA_BREACHED (A16) Tier 3 threshold |
| **CP-REC-SLA-T1** | Tier 1 compensation on SLA breach | CASE_SLA_BREACHED auto-trigger |
| **CP-REC-SLA-T2** | Tier 2 compensation on SLA breach | CASE_SLA_BREACHED auto-trigger |
| **CP-REC-SLA-T3** | Tier 3 compensation on SLA breach | CASE_SLA_BREACHED auto-trigger |
| **CP-REC-SLA-T4** | Tier 4 compensation on SLA breach | CASE_SLA_BREACHED auto-trigger |
| **CP-REC-SLA-T5** | Tier 5 compensation on SLA breach | CASE_SLA_BREACHED auto-trigger |
| **CP-REC-SLA-CREDIT-AMOUNT** *(added Jul 1 2026 — closes CM OS G9)* | Flat restorative-credit amount for CASE_SLA_BREACHED Tiers 1–4 | CASE_SLA_BREACHED auto-trigger; CM OS COMPENSATION_TRIGGERED (§8.2, CM OS v2.1 §6.1). Single flat value, not tier-differentiated — escalation across T1→T4 comes from *adding* the pro-rata component (T3+) and ops escalation (T4), not from scaling this amount. T5 does not use this param — it uses the full D-P05 rate card instead (CP-ARR-16/17/18). Pro-rata component for T3/T4 reuses the existing daily_rate × affected-days methodology already defined for D-P05 (ARR OS §5.2), capped at pro-rata for the billing period — no new formula needed. **Value: TBD — pricing/policy decision pending (product).** |
| **CP-REC-19** | Recovery-Hold expiry window (plan-expiry hold) | §5.1 hold state exit; §5.2 hold transitions; §5.7 deadlock protection; §8.2 P6 payload. **Canonical value: 7 days (OS spec authoritative).** |
| **CP-REC-20** | Workflow: triggered → acknowledged timeout | FM-REC-01; §7.1 escalation timeouts. Value TBD — needs Satyam confirmation. |
| **CP-REC-21** | Workflow: acknowledged → in_progress timeout | §7.1 escalation timeouts. Value TBD. |
| **CP-REC-22** | Workflow: in_progress → verification_pending timeout | §7.1 escalation timeouts. Value TBD. |
| **CP-REC-23** | Recovery Debt rolling window | §4.3 Recovery Debt |
| **CP-REC-24** | Recovery Debt severity weights (Unusable / Intermittent / Degraded) | §4.3 Recovery Debt; §7.1 calibration |
| **CP-REC-25** | DEPENDENT cohort weighting multiplier | §4.3 Recovery Debt; §7.1 calibration |
| **CP-REC-26** | Tier 2 nudge rate limit per service_instance | §6.2 cost-tiered triggering (Tier 2 nudge) |
| **CP-REC-27** | ETA baseline per trigger type | §5.2 workflow transitions |
| **CP-REC-28** | Obligation carry window after TRANSFER_COMPLETED | §5.3 transfer-suspension variant; INV-REC-17; §17.2 |

### 19.2 — Cross-OS Parameter Reference

| SPR ID | Name | Context |
|---|---|---|
| **CP-CM-24** | IDENTITY_RESOLUTION_COMPLETED — Recovery OS SLA | §8.1 A10: update SI context within CP-CM-24 (30 min). Owned by CM OS. |

### 19.3 — Non-Param Entries (no SPR registration — by design)

| Item | Why no SPR param |
|---|---|
| Attribution-uncertainty restoration bias | DOCTRINAL — applies uniformly, not a tunable threshold. See §Appendix B. |
| Transfer-suspension closure evidence rule (2-of-3) | STRUCTURAL rule — fixed by architecture (AMD-REC-06). Not tunable. See §5.3. |
| Compensation baseline formula | STRUCTURAL formula (outage_duration × severity × DEPENDENT weight). Individual factors governed by CP-REC-24, CP-REC-25. See §8.2. |

---

## APPENDIX A — MVP Scope

**MVP objective:** Can we prevent recovery cases from going silent, falsely closing, or losing ownership?

**MVP includes:**
1. Recovery case tied to service_instance_id
2. Core workflow states (triggered → acknowledged → in_progress → verification_pending → complete → closed)
3. Owner assigned per case at every stage
4. Communication obligations (ack-sent, restored-sent, closed-sent)
5. No closure without minimum evidence (simplified 3-of-4 with human approval)
6. Failed Recovery Re-entry detection (authoritative at MVP)
7. Recovery history visible to support + Continuity OS
8. Two-tier escalation (low-cost auto / governed-review)
9. Recovery Debt (MVP: severity-weighted count per service_instance within 30-day window)
10. Compensation: rule-recommended, human-approved

**MVP excludes (target-state):**
Full multi-dimensional primary/derived/aggregate model, Recovery Debt full weighted formula, five-tier cost model, auto-closure, cluster/locality rollups, full communication-obligation engine, auto-compensation.

**Sequencing:** Make recovery visible → create canonical continuity → detect recurrence → add governed escalation → gradually automate as confidence matures.

**v1.1 additions to MVP scope:**
- Recovery Case Suppression Rules (AMD-REC-04): suppression logic on CLOSURE_INITIATED + CAEO BLOCKED
- Communication delivery tracking (AMD-REC-05): A16 consumption for _delivered variants
- Transfer-suspension hold state (AMD-REC-06): RECOVERY_CASE_HOLD_FLAG + 2-of-3 closure variant

**v1.2 additions to MVP scope:**
- RECOVERY_SUPPRESSED logging (1D.4): structured audit log on suppression firing
- Delivery-status closure evaluation (1D.5): A16 evaluation gates closure condition #2
- Transfer-requested checklist variant (1D.6): obligation carry on SERVICE_TRANSFER_REQUESTED
- Plan-expiry deadlock protection (AMD-REC-07): RECOVERY_CASE_HOLD_FLAG(plan_expiry_hold) + CP-REC-19 (plan-expiry hold) period

---

## APPENDIX B — Why NPS Cannot Govern Recovery OS

*This appendix exists because future PMs will ask: "Why not just use NPS? It's simpler and customers care about it." This reasoning is load-bearing. Removing NPS from the governing metric was a deliberate architectural decision, not an oversight.*

### The question

Should Recovery OS optimize for Customer NPS (Net Promoter Score)?

### The short answer

NPS is a valuable **audit signal.** It is dangerous as a **governing metric.** Recovery uses NPS to validate its architecture, not to drive its decisions.

### What happens when NPS governs Recovery (the 12-month drift)

| Month | What happens |
|---|---|
| 1-3 | Recovery team optimizes for NPS. Compensates generously. Apologizes effusively. Sends many "we care" messages. NPS improves. |
| 4-6 | Customers learn that complaining = free service days. Complaint volume inflates. Strategic complaints become indistinguishable from genuine complaints. |
| 6-9 | CSPs observe that Wiom absorbs all quality failures through compensation. CSP execution quality degrades — no consequence for poor service. Root causes stop being fixed because the system rewards compensation speed, not root-cause resolution. |
| 9-12 | Costs escalate. At ₹23/day plans, generous compensation on every case burns through margins. NPS stays high (customers like free stuff) while Recovery Debt accumulates silently — same issues recurring, root causes unfixed, system integrity degrading. The internet keeps breaking. Recovery keeps paying. |

**The endpoint:** a system that produces high NPS and broken internet simultaneously. This is not hypothetical — it is a common failure mode of support organizations that optimize for satisfaction scores.

### Why this corruption is structural, not just behavioral

NPS measures customer emotion at survey time. Emotion is influenced by:
- How generous the compensation was (gameable)
- How apologetic the communication was (gameable)
- How many follow-up messages were sent (gameable)
- How recently the issue was resolved vs how recently the survey was sent (timing-gameable)

NPS is NOT influenced by:
- Whether the root cause was fixed (invisible to customer at survey time)
- Whether the same issue will recur next week (unknowable at survey time)
- Whether the compensation was proportional to harm or just emotionally soothing (indistinguishable to customer)
- Whether the system is accumulating Recovery Debt across the customer base (invisible to individual customer)

**Optimizing for NPS optimizes for what's gameable and ignores what's structural.** This is not a team-discipline problem — it is a measurement-target problem. Even well-intentioned teams will drift toward gaming because the metric rewards it.

### The Recovery Doctrine alternative

Recovery optimizes for **restoration integrity** — five closure-integrity conditions, each independently verifiable:

1. Operational restoration completed (telemetry confirms)
2. Customer informed (communication obligation fulfilled)
3. No unresolved recurrence (same root cause doesn't return)
4. No Failed Recovery Re-entry (no repeat case within window)
5. No repeat complaint, exit request, or usage drop within window

These are NOT gameable through emotional manipulation. You can't fake telemetry confirmation. You can't prevent recurrence through apology. You can't eliminate usage drops through generous coupons.

### Where NPS belongs

| Role | How NPS is used | Authority |
|---|---|---|
| **Audit signal** | Does NPS correlate with Recovery's integrity metrics? If good recovery integrity produces low NPS → investigate what the integrity metrics are missing. If bad recovery integrity produces high NPS → compensation may be buying silence (theater detection). | Constitution Steward reviews quarterly |
| **Cross-OS input** | NPS feeds into Relationship-State OS for relationship-state classification alongside Recovery Debt, SQ state, recharge patterns. Relationship-State OS may use NPS; Recovery does not. | Relationship-State OS Owner |
| **NOT governing metric** | Recovery does NOT optimize NPS directly. Recovery does NOT track NPS as a KRA. Recovery does NOT adjust recovery actions based on NPS trends. | Permanent architectural boundary |

### What about "compensate generously under uncertainty"?

This instinct is valid and is addressed through **CP-REC-15 (Attribution-uncertainty restoration bias):** when attribution is uncertain AND customer is materially impacted AND cost is proportional → default to pro-customer restoration. This is NOT NPS optimization — it is C2 (benefit of doubt) operationalized as a strategic category-building choice. The distinction:

| NPS optimization | C2 pro-customer bias |
|---|---|
| Compensate to make customer happy | Compensate because system responsibility cannot be ruled out and customer impact is material |
| Applies to all cases regardless of attribution | Applies only when attribution is genuinely uncertain |
| Amount driven by what improves survey response | Amount driven by proportionality to incident severity |
| No natural bound — generosity escalates over time | Naturally tightens as attribution system matures (fewer unknown cases) |
| Rewards theater | Rewards honest uncertainty acknowledgment |

### The test for future PMs

If you're considering making NPS a Recovery governing metric, ask:

1. **Can this metric be improved through emotional manipulation without improving restoration quality?** If yes → it cannot govern.
2. **Does optimizing this metric create incentives to NOT fix root causes?** If yes → it cannot govern.
3. **Would a competitor who optimizes this metric while letting internet quality degrade outperform us on this metric?** If yes → the metric is measuring the wrong thing.

NPS fails all three tests. Restoration integrity passes all three.

---

*End of Recovery OS v3.0 — DRAFT*
*Recovery does not need to prove trust survived. It needs to prevent and expose the damage that silence creates.*
