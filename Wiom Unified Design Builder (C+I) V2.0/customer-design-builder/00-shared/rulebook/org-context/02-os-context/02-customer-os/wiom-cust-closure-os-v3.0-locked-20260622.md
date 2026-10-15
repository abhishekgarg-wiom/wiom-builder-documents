# WIOM CUSTOMER SYSTEM
# CUSTOMER CLOSURE OS
## Version 3.0 — DRAFT

**Date:** June 22, 2026
**Locked by:** Satyam (v1.0 May 19 2026) | v1.0.1 May 28 2026 | v1.1 Gate A GO June 8 2026 | v1.2 Phase 2 June 11 2026 | v1.3 Exit→Closure rename June 12 2026 | v2.0 consolidation June 16 2026
**Category:** Integrity Steward — governs irreversible continuity dissolution and custody finalization under maximum power asymmetry
**Identity:** Closure OS finalizes custody. It does not judge departure.

**v1.0 (May 19, 2026):** Initial spec. Two orthogonal state machines. 8 exit reason codes. Five closure conditions for CLOSURE_FINAL. Bond-Refund Doctrine. Memory tiering. 26 doctrines.
**v1.0.1 (May 28, 2026):** Rename cascade (Retention OS → At-Risk Resolution OS). `external-life-event` added as exit reason code 9.
**v1.1 (June 8, 2026 — Gate A GO):** §4.1 four-tier entity hierarchy + product_id (AMD-EH). §5.4 `customer-relocation` code 10 (AMD-EXIT-11). §5.9 NEW Transfer Mode (AMD-EXIT-12). §5.10 NEW Pro-Rata Auto-Trigger (AMD-EXIT-18). §8.1/8.2 consumer list updates + schema updates (SQ Driver, Recovery OS). INV-EXIT-22–26. FM-EXIT-09–12. CP-CLOSURE-DEPOSIT-REFUND-SLA (now CP-CLOSURE-05) / CP-CLOSURE-PRO-RATA-THRESHOLD (now CP-CLOSURE-25) / CP-CLOSURE-TRANSFER-SUPPRESS-MAX (now CP-CLOSURE-26) added.
**v1.2 (June 11, 2026 — Phase 2):** §5.11 NEW Custody Refund Lifecycle four stages (AMD-EXIT-19). §5.5 CUSTOMER_REFUSED D-007C filter (AMD-EXIT-20). §5.12 NEW Bond Write-Off Protocol (AMD-EXIT-21). §5.13 NEW Reversal Trigger Path (AMD-EXIT-22). §5.3 Condition 2 updated. §8.2 RECALL_CANCELLED + CUSTODY_STATE_CHANGED schema v1.2. INV-EXIT-27–29. FM-EXIT-13–15. 5 new params.
**v1.3 (June 12, 2026):** Exit→Closure rename cascade throughout. CLOSURE_INITIATED (was EXIT_INITIATED), CLOSURE_FINAL (was EXITED_FINAL), CLOSURE_HANDOFF (was EXIT_HANDOFF). closure_initiation_reason, closure_attribution, closure_initiated_at. CP-CLOSURE-* (was CP-EXIT-*). closure-initiation / closure-conclusion communications. CLOSURE_IN_PROGRESS suppression reason.
**v2.0 (June 16, 2026):** Full consolidation. All versions integrated into single authoritative document. Verbatim body text restored (v1.1–v1.3 used diff format). §19 OS-spec params preserved pending Step 4C SPR canonicalization.

---

## §1 — OBJECTIVE

Customer Closure OS governs the boundary where a customer's service relationship dissolves and physical custody finalizes. It ensures every exit is procedurally correct, custody-complete, refund-triggered, communication-delivered, and reason-classified — regardless of why the customer left.

It is an Integrity Steward — not a retention system, not a churn classifier, not a save engine. At exit, Wiom holds the asset, the money, the operational machinery, and the communication channels. Closure OS governs the use of that asymmetric power.

**One-line lock:** Closure OS finalizes custody. It does not judge departure. Silence, not exit itself, is the primary harm-prevention target.

**Two orthogonal state machines:**
- **Relationship-side:** ACTIVE_ENTITLED → RESERVATION_EXPIRED → CLOSURE_INITIATED → CLOSURE_FINAL
- **Custody-side:** [custody recovery process] → DEVICE_RECOVERED / DEVICE_NOT_RECOVERED

Each owns its own truth. Collapsing them is prohibited.

**CLOSURE_FINAL requires five closure conditions:** (1) custody resolved, (2) refund/bond treatment resolved, (3) closure communication delivered, (4) if non-return: trust signal emitted, (5) open restorative obligations resolved or carried.

**Business outcome metric:** None. Exit rate, write-off rate, save rate, recovery speed are explicitly excluded from Closure OS KRAs. (Doctrine #2)

**Governing OS integrity metric:** Exit integrity — procedural correctness audit: % of exits where all five closure conditions were met, reason was classified, communication was delivered, and custody was resolved per doctrine. Audit-based, not outcome-based.

**Kill test:** If after one cycle: closure-condition compliance <80% AND silent exits detected (no-bookend-communication) AND custody limbo accumulating (CLOSURE_INITIATED without CLOSURE_FINAL beyond CP-CLOSURE-19 + CP-CLOSURE-22) → Closure OS is failing its integrity mandate. Diagnose.

**Buildability evidence (from operating team ground truth, May 2026):**
- 27% of 3PL contacts confirm CSP already picked up device but never updated system — the canonical custody-truth failure that the custody-side state machine solves
- 45.7% successful refund rate on eligible cases; 524 orders stuck at NO_UPI (device taken, money held) — validates refund closure as the #1 dignity failure and Doctrine #25
- 19.5% recall salvage rate (4,180 recharges after PUT raised, April nPayG) — validates bounded reversibility (Doctrine #18)
- 95.3% of returners came back before recall trigger — validates T+15 timing (CP-CLOSURE-18)
- 15,812 truly silent unrecovered devices (38.5% of PUT tickets) — validates `non_recovery_reason` taxonomy as diagnostic infrastructure
- ~25-30% pure ROUTER_RECOVERED by CSP; ~60% pickup-period success (including recharge salvage + 3PL) — validates three-path recovery model
- No end-to-end exit integrity owner today — exit is system-triggered, CSP-executed, 3PL-escalated but not governed as custody + refund closure. Closure OS is greenfield + has migration stock.

---

## §2 — SCOPE & BOUNDARY

### 2.1 What This OS Does

1. Authors CLOSURE_INITIATED and CLOSURE_FINAL on the relationship-side state machine
2. Rolls up custody outcomes from CSP Asset Custody OS on the custody-side state machine
3. Classifies closure reason per **10-code** `closure_initiation_reason` taxonomy (mandatory)
4. Composes closure attribution per 5-value `closure_attribution` taxonomy (from upstream evidence)
5. Classifies non-recovery reason per 7-code `non_recovery_reason` taxonomy (mandatory)
6. Emits person-level trust signal to Customer Management OS on device non-return
7. Triggers refund to Payment OS per Bond-Refund Doctrine
8. Delivers two mandatory bookend communications (closure-initiation + closure-conclusion) per No-Silent-Exit doctrine
9. Manages RESERVATION_EXPIRED → CLOSURE_INITIATED → CLOSURE_FINAL transitions
10. Manages bounded reversibility (RECALL_CANCELLED on customer positive-intent signal before pickup)
11. Hands off netbox to Asset Management OS exactly once (NETBOX_RETURNED_TO_POOL or NETBOX_LOST)
12. Adjudicates custody disputes per fixed evidence hierarchy (Doctrine #11, separated from CSP Asset Custody OS)
13. Ensures restorative obligations are resolved or formally carried at exit (C3 compliance)
14. *(v1.1 — AMD-EXIT-12)* Suppresses CLOSURE_INITIATED during TRANSFER_IN_PROGRESS — Transfer Mode
15. *(v1.1 — AMD-EXIT-17)* Auto-triggers DEPOSIT refund on DEVICE_RECOVERED within SLA
16. *(v1.1 — AMD-EXIT-18)* Auto-triggers pro-rata refund on `explicit-choice` / `customer-relocation` exits when remaining days > threshold
17. *(v1.2 — AMD-EXIT-19)* Manages four-stage custody refund lifecycle (ELIGIBLE → PROVISIONED → FINALIZED → EXECUTED) with customer-visible commitment at each stage
18. *(v1.2 — AMD-EXIT-20)* Applies D-007C filter before CUSTOMER_REFUSED non_recovery_reason can be set
19. *(v1.2 — AMD-EXIT-21)* Runs governed Bond Write-Off Protocol (4 phases A–D) before financial obligation can be written off
20. *(v1.2 — AMD-EXIT-22)* Processes REVERSAL_REQUESTED → RECALL_CANCELLED via governed Path 2 in Zone 2

### 2.2 What This OS Does NOT Do

- Orchestrate retention or save attempts (→ At-Risk Resolution OS)
- Author recovery substates or field workflow (→ CSP Asset Custody OS; Doctrine #4)
- Adjudicate CSP performance (→ CSP-side systems)
- Classify relationship-state (→ Relationship-State OS)
- Optimize exit rate, write-off rate, save rate, or recovery speed (Doctrine #2)
- Contact the customer post-exit except to discharge obligations (Doctrine #24)
- Infer exit cause independently — composes attribution from upstream evidence only (Doctrine #19)
- Author or resolve customer_id identity (→ Customer Management OS)
- Process refunds (→ Payment OS; Closure OS triggers)
- Track post-recovery netbox lifecycle (→ Asset Management OS; Doctrine #12)
- Use "lost customer" framing internally or externally (Doctrine #2 Dignity Sub-Clause)

---

## §3 — CONSTITUTION / DOCTRINE

### 3.1 The 26 Constitutional Doctrines

Full text locked in companion doctrine document (Exit OS Scoping Questionnaire v1.0 LOCKED, May 2026). Constitution Steward enforces.

**Three load-bearing doctrines (if all else must be cut, these three preserve the system's essential character):**

| # | Doctrine | Protects |
|---|---|---|
| **#2** | Integrity-Not-Rate (+Dignity Sub-Clause) | The anti-corruption center — Closure OS never optimizes outcomes |
| **#25** | No-Silent-Exit (+Non-Accusatory-Closure Sub-Clause) | The primary harm-prevention — silence is the failure mode |
| **#1** | Custody-Finalization-Defines-Final-Exit | The definitional anchor — five closure conditions |

**Doctrine categories (26 total):**

| Category | Doctrines | Count |
|---|---|---|
| Exit identity & boundaries | #1 Custody-Finalization, #2 Integrity-Not-Rate, #5 Orthogonal-State-Machines | 3 |
| Custody operations | #4 Recovery-Ops-Are-Not-Exit-OS, #6 Non-Recovery-Reason-Mandatory, #7 Non-Return-Trust-Signal, #11 Custody-Dispute-Adjudicated, #12 Asset-Management-Single-Handoff, #13 Self-Return-First-Class, #16 Recovery-Exhaustion-vs-Financial-Closure | 7 |
| Reason & attribution | #3 Exit-Reason-Mandatory, #19 Exit-Attribution (5 clauses) | 2 |
| Customer treatment | #8 Non-Customer-Exit-Requires-Pathway, #9 CSP-Exit-Uniform-Treatment, #10 Wiom-Asset-Reallocation-Guardrails, #17 Recall-Informational-Not-Persuasive, #18 Late-Response-Frictionless | 5 |
| Communication | #14 Multi-Channel-Never-App-Only, #22 Re-entry-Recognition-Not-Surveillance, #24 Post-Exit-Obligation-Only, #25 No-Silent-Exit | 4 |
| Memory & identity | #20 Memory-Is-Tiered, #21 Fresh-Start-Per-Service-Instance, #23 Trust-Signal-Requires-Confident-Identity | 3 |
| Financial | #15 Bond-Refund (Clause A good-faith + Clause B independence), #26 Exit-Does-Not-Extinguish-Restorative-Obligations | 2 |

---

## §4 — GOVERNED ENTITY

### 4.1 Four-Tier Entity Hierarchy *(v1.1 — AMD-EH)*

```
customer_id (person — permanent, CM OS owns)
  └── service_instance_id (contract — Closure OS PRIMARY key for both state machines)
        └── connection_id (physical delivery channel — custody-side context)
              └── netbox_id (specific hardware — the physical asset managed by custody-side state machine)
```

**Closure OS role per tier:**

| Identifier | Meaning | Closure OS Role |
|---|---|---|
| customer_id | Person identity, durable | Trust signal emitted at person level (DEVICE_NON_RETURN_SIGNAL). Memory persists per customer_id. |
| **service_instance_id** | **Customer-side stock** | **PRIMARY key for both state machines. CLOSURE_INITIATED and CLOSURE_FINAL are per service_instance_id.** |
| connection_id | Physical delivery channel | Context for custody operations; used in netbox mapping |
| **netbox_id** | **Physical device** | **PRIMARY key for custody-side operations. NETBOX_RETURNED_TO_POOL / NETBOX_LOST handoffs are per netbox_id.** |

**product_id (AMD-EH-05):** V1 = HOME_INTERNET. Closure OS reads product_id for context. No behavior change at V1 — exit doctrine is product-uniform.

### 4.2 Service Instance (dual-axis)

Governed entity: one service_instance_id, tracked across two orthogonal state machines.

| Axis | States | Authority |
|---|---|---|
| Relationship-side | ACTIVE_ENTITLED, RESERVATION_EXPIRED, CLOSURE_INITIATED, CLOSURE_FINAL | Continuity OS authors first two; Closure OS authors last two |
| Custody-side | DEVICE_RECOVERED, DEVICE_NOT_RECOVERED | Terminal custody outcomes Closure OS authors. Internal states (default with-customer, recovery-in-progress, disputed) are tracked at implementation layer — see workflow-level doc. |

Consumer OSes read whichever axis is relevant: Continuity/At-Risk Resolution → relationship-side. Asset Management/Finance/CSP ops → custody-side. Analytics → both. Customer Management OS → relationship-side + trust signal.

---

## §5 — STATES & TRANSITIONS

### 5.1 Relationship-Side State Machine

| State | Authored by | Entry trigger |
|---|---|---|
| ACTIVE_ENTITLED | Continuity OS | Default during service |
| RESERVATION_EXPIRED | Continuity OS | T+15 with no reaffirmation and no AT_RISK |
| **CLOSURE_INITIATED** | **Closure OS** | 10 paths → 10 `closure_initiation_reason` codes (§5.4) |
| **CLOSURE_FINAL** | **Closure OS** | All five closure conditions met (§5.3) |

### 5.2 Custody-Side State Machine

| State | Meaning |
|---|---|
| DEVICE_RECOVERED | Physical return confirmed. **Pickup-proof requirements:** same netbox_id as mapped to service_instance + physical condition check (intact) + pickup confirmation (scan/photo/OTP) + system marking by CSP/agent. Incomplete proof → dispute adjudication required (Doctrine #11); custody outcome deferred until adjudicated. Handoff to Asset Management OS (NETBOX_RETURNED_TO_POOL). |
| DEVICE_NOT_RECOVERED | All recovery paths exhausted. Carries mandatory `non_recovery_reason` + `recovery_resolution_status` (EXHAUSTED / WRITTEN_OFF) + `trust_signal_confidence` + `refund_treatment`. **EXHAUSTED** = recovery paths concluded without device; case may reopen if customer resurfaces. **WRITTEN_OFF** = financial closure booked, device removed from inventory. The gap between EXHAUSTED and WRITTEN_OFF is administrative limbo — must be monitored, not allowed to persist silently (Doctrine #16). CLOSURE_FINAL on the relationship side requires WRITTEN_OFF. **Dispute resolution:** If conflicting claims arise during recovery, Closure OS adjudicates per Doctrine #11 evidence hierarchy within CP-CLOSURE-20 SLA. Bounded adjudication only — no open-ended investigation, fraud adjudication, or evidentiary discovery. If irresolvable within SLA → DEVICE_NOT_RECOVERED with non_recovery_reason = DISPUTE_UNRESOLVED. |

### 5.3 CLOSURE_FINAL — Five Closure Conditions *(v1.2: Condition 2 updated — AMD-EXIT-19)*

| # | Closure condition | Standard | Notes |
|---|---|---|---|
| 1 | Custody resolved | DEVICE_RECOVERED or DEVICE_NOT_RECOVERED (custody disputes must resolve to DEVICE_NOT_RECOVERED before Condition 1 is met) | DEVICE_NOT_RECOVERED still requires recovery_resolution_status = WRITTEN_OFF per §5.2 before Condition 1 is met |
| **2** | **Refund/bond treatment resolved** | **Four-stage lifecycle initiated (Stage 1 REFUND_ELIGIBLE confirmed) AND (Stage 4 REFUND_EXECUTED OR obligation formally carried at Stage 3 with Payment OS processing). CLOSURE_FINAL does NOT require Stage 4 completion — it requires Stage 3 initiation (REFUND_FINALIZED). Payment OS async execution cannot block CLOSURE_FINAL indefinitely. See §5.11 for stage definitions.** | ***(v1.2 — AMD-EXIT-19)* Four-stage lifecycle replaces binary decided/executed model.** |
| 3 | Closure communication delivered | Both bookend communications (closure-initiation + closure-conclusion), multi-channel (Doctrines #14, #25) | |
| 4 | Trust signal emitted (if non-return) | DEVICE_NOT_RECOVERED → trust signal to Customer Management OS (Doctrine #7) | Required if DEVICE_NOT_RECOVERED (including DISPUTE_UNRESOLVED cases) |
| 5 | Restorative obligations resolved | Settled OR formally acknowledged, frozen, and carried as live person-level obligation with audit trail and settlement pathway (Doctrine #26, C3). **Gates on obligation resolution, not settlement execution** — an acknowledged, frozen obligation does not block closure. Failed payout rails, UPI mismatch, unreachable customer accounts, KYC delays, and async payment failures cannot block CLOSURE_FINAL indefinitely. | |

### 5.4 `closure_initiation_reason` — 10 Codes *(v1.0.1: code 9; v1.1: code 10 — AMD-EXIT-11)*

| # | Code | Trigger | Customer pathway | Trust signal | Refund |
|---|---|---|---|---|---|
| 1 | `explicit-choice` | Customer declares exit | None (customer chose) | None | Per policy + pro-rata if remaining_days > CP-CLOSURE-PRO-RATA-THRESHOLD (v1.1 AMD-EXIT-18) |
| 2 | `non-reaffirmation` | T+25, no response | Consent window (CP-CLOSURE-18) | None unless non-return | Per policy |
| 3 | `deterioration-unresolved` | At-risk resolution failed | Consent window via At-Risk Resolution OS | None unless non-return | Per policy |
| 4 | `b2i-failure` | B2I CLOSURE_HANDOFF | Per B2I attribution | Per attribution | Per attribution |
| 5 | `fraud-security` | Trust & Safety | None (immediate) | HIGH | Forfeited |
| 6 | `system-termination` | Platform/regulatory | None (immediate) | None | Per policy |
| 7 | `wiom-asset-reallocation` | Wiom needs asset elsewhere | Consent window required (CP-CLOSURE-23, Doctrine #10) | None unless non-return | Full |
| 8 | `service-unavailability` | Wiom can't serve location | Advance notification only | NONE (Wiom-caused, Doctrine #9) | Full (C2) |
| 9 | `external-life-event` | Customer death, incapacitation, or other catastrophic external life event | Dignified silence — no outreach, no "come back," no recharge reminders. Obligation discharge to next-of-kin if identifiable. | NONE | Full refund of any unused balance |
| **10** | **`customer-relocation`** | **Customer is moving to a different location (may or may not be in Wiom service area)** | **Advance notification + return process. If relocation is to a Wiom-served area, offer re-connection at new address via B2I.** | **NONE — relocation is not a trust event** | **Pro-rata refund if remaining_days > CP-CLOSURE-PRO-RATA-THRESHOLD (AMD-EXIT-18). Full deposit return on device recovery.** |

**`external-life-event` handling (added from At-Risk Resolution OS Block J):**

Customer death is NOT `customer-choice`. It is a categorical exit requiring dignified handling. The system must: (a) immediately cease all customer-facing communication; (b) discharge any outstanding obligations to next-of-kin if identifiable; (c) process full refund of unused balance; (d) close custody with zero friction. No win-back, no survey, no "we miss you." Dignified silence is the only appropriate response.

**`customer-relocation` vs `service-unavailability` vs `explicit-choice` (AMD-EXIT-11 doctrine):**

| | `service-unavailability` | `customer-relocation` | `explicit-choice` |
|---|---|---|---|
| Trigger | Wiom cannot serve THIS location | Customer moves from their current location | Customer decides to leave Wiom |
| Trust signal | NONE (Wiom-caused) | NONE (logistics event) | NONE |
| Wiom action | Apologize, full refund | Offer re-connect at new address | Honor decision, frictionless closure |
| Re-entry framing | Wiom failed the customer | Customer may return at new address | Customer-chosen departure |
| Pro-rata refund | Full (Wiom-caused) | Yes, if remaining > threshold | Yes, if remaining > threshold |

**`wiom-asset-reallocation` hard guardrails (Doctrine #10, inline for visibility):**

CANNOT trigger while:
- Service instance is ACTIVE_ENTITLED with funded continuity
- CUSTOMER_PAUSED classification is active
- AT_RISK classification is active with unresolved At-Risk Resolution OS handoff
- Recovery case is open or restorative obligation unresolved
- Standard CP-CLOSURE-18 consent window has not elapsed
- CP-CLOSURE-23 consent window has not been opened and elapsed
- Customer has signaled positive intent during either consent window

CAN ONLY trigger when ALL true: RESERVATION_EXPIRED fired and not reverted + CP-CLOSURE-18 elapsed with no intent signal + CP-CLOSURE-23 elapsed with no intent signal + no competing customer-favored classification active.

Constitution Steward audits quarterly for: threshold lowering, window shortening, application expansion, routing customer-cause cases through this code.

### 5.5 `non_recovery_reason` — 7 Codes *(v1.2: CUSTOMER_REFUSED updated — AMD-EXIT-20)*

| Code | Trust signal confidence | Refund treatment |
|---|---|---|
| `CUSTOMER_REFUSED` | HIGH (ONLY after D-007C filter passes — see below) | ₹0 — forfeited (ONLY after D-007C filter passes) |
| `CUSTOMER_UNREACHABLE` | AMBIGUOUS | Bond HELD → resolves at CP-CLOSURE-BOND-HOLD-LONGSTOP |
| `CSP_OPERATION_FAILURE` | NONE | Full refund (₹300) |
| `THIRD_PARTY_UNAVAILABLE` | NONE | Full refund (₹300) |
| `DISPUTE_UNRESOLVED` | AMBIGUOUS | Provisional hold → resolves per evidence |
| `COST_WRITE_OFF` | NONE | Full refund (₹300) |
| `UNKNOWN` | AMBIGUOUS | Bond held; default toward refund |

**CUSTOMER_REFUSED — D-007C Filter mandatory before setting (AMD-EXIT-20):**

Before setting `CUSTOMER_REFUSED` as non_recovery_reason, operator/system MUST verify both:

| Check | Required answer to proceed | What to do if answer is NO |
|---|---|---|
| **D-007C Check 1:** Was the customer's non-return conditioned on Wiom delivering an unresolved obligation? (e.g., "Show me my refund amount," "Confirm pickup date first," "Fix my billing dispute") | NO — customer's refusal was unconditional, not conditioned on Wiom action | If YES: Wiom owes first. Customer's conditional non-return is NOT CUSTOMER_REFUSED. Document the unresolved Wiom obligation. Resolve it (Stage 2 REFUND_PROVISIONED per AMD-EXIT-19 eliminates most of these). Re-attempt recovery. |
| **D-007C Check 2:** Has Wiom completed all actions it committed to before this pickup attempt? (e.g., confirmed refund amount at Stage 2, confirmed pickup window, sent pickup confirmation) | YES — Wiom fulfilled its preceding obligations | If NO: Wiom is at fault. Set non_recovery_reason = `CSP_OPERATION_FAILURE` or `THIRD_PARTY_UNAVAILABLE` per actual cause, not CUSTOMER_REFUSED. |

**CUSTOMER_REFUSED is only valid when:**
- Customer had clear, unconditional refusal (e.g., "I'm keeping the router," "I don't intend to return it")
- OR repeated no-shows after pickup was confirmed, no Wiom-side failures documented
- AND D-007C filter passed (both checks above answered correctly)

**Audit:** Every CUSTOMER_REFUSED setting requires D-007C filter evidence log (check results + operator reference). Constitution Steward audits quarterly for filter bypass.

**Note:** AMD-EXIT-19 Stage 2 (REFUND_PROVISIONED) eliminates the most common source of false CUSTOMER_REFUSED settings: customer conditional non-return awaiting refund amount commitment. Once Wiom provisions the amount at Stage 2, customers who cooperate conditionally have no reason to refuse.

**COST_WRITE_OFF Guard (Doctrine #6 Sub-Clause):** COST_WRITE_OFF only for Wiom economic decisions without confirmed customer-side cause. Laundering customer-side causes into COST_WRITE_OFF is a corruption signal. Constitution Steward audits quarterly.

### 5.6 `closure_attribution` — 5 Values (composed roll-up, Doctrine #19)

**Closure OS composes attribution from upstream evidence. It does not independently infer causal truth.** Closure OS reads SQ emissions, Recovery Debt, RS classifications, and open Recovery cases at exit time and maps them to the 5-value taxonomy. If upstream evidence doesn't support a specific attribution, the default is `unknown` — Closure OS never fills the gap with its own inference. This keeps Closure OS an Integrity Steward, not a classifier or causal intelligence engine.

| Value | Evidence required |
|---|---|
| `customer-choice` | **Positive evidence required** — explicit customer-stated reason, proactive self-return, or clean SQ/Recovery history alongside customer-initiated exit. Never inferred from absence of Wiom-failure evidence. |
| `wiom-service-failure` | Constituent SQ quality-failure emissions, Recovery Debt, open Recovery cases |
| `wiom-infrastructure` | Infrastructure events (CSP loss, geographic withdrawal) |
| `external` | External event records (regulatory, force majeure) |
| `unknown` | Honest default. V1 expected unknown-heavy. Not a KRA. |

Attribution never affects refund or dignity (Doctrine #19 Clause E).

### 5.7 Reversibility Model *(v1.2: Zone 2 updated — AMD-EXIT-22)*

| Zone | Window | Reversibility | Customer cost |
|---|---|---|---|
| 1 — Calm | T+15 to T+25 | Full, trivial | Just recharge |
| 2 — Bounded | T+25 to physical pickup | Bounded; CSP dispatched | Path 1: Recharge → RECALL_CANCELLED. Path 2: REVERSAL_REQUESTED → RECALL_CANCELLED (v1.2). Wiom absorbs CSP cost. |
| 3 — Irreversible | Post-pickup | None | Re-entry via B2I (new service_instance_id) |

**Zone 2 — Two paths to RECALL_CANCELLED (v1.2):**

| Path | Trigger | Outcome |
|---|---|---|
| **Path 1 — Recharge** | Customer recharges during exit window | RECALL_CANCELLED, relationship reverts to ACTIVE_ENTITLED |
| **Path 2 — REVERSAL_REQUESTED (v1.2 — AMD-EXIT-22)** | Customer explicitly signals reversal intent (call, WhatsApp, app) → CM OS captures → REVERSAL_REQUESTED event emitted (Phase 1A A14) | RECALL_CANCELLED conditional on no physical pickup having occurred. Zero friction, zero fee. Wiom absorbs CSP dispatch cost. |

See §5.13 for full Path 2 processing protocol.

Late-response reversal is frictionless: zero fee, zero posture penalty, no re-onboarding, one clear confirmation (Doctrine #18).

### 5.8 Refund Matrix (DEVICE_RECOVERED cases)

| | In time (by CP-CLOSURE-19) | Late |
|---|---|---|
| **Self-return** (walks to CSP) | ₹300 (full) | ₹200 |
| **Assisted pickup** (CSP/third-party/Wiom-direct) | ₹250 (−₹50 pickup charge) | ₹150 |

Self-return earns maximum tier (Doctrine #13). Pickup charge uniform ₹50.

**v1.1 deposit auto-trigger addition (AMD-EXIT-17):**

On DEVICE_RECOVERED: Closure OS MUST auto-trigger REFUND_TRIGGERED (type = DEPOSIT) within CP-CLOSURE-DEPOSIT-REFUND-SLA. This is automatic — no manual step, no agent approval.

If auto-trigger fails (Payment OS returns error, UPI not available): Closure OS must NOT suppress the trigger. Re-queue with retry logic. Flag to Finance. Do not allow device recovery to complete without deposit trigger attempt recorded.

**v1.2 four-stage lifecycle (AMD-EXIT-19):** DEVICE_RECOVERED → Stage 3 REFUND_FINALIZED. See §5.11.

### 5.9 Transfer Mode *(v1.1 — AMD-EXIT-12)*

When TRANSFER_IN_PROGRESS is active on a service_instance_id, Closure OS enters Transfer Mode.

**Transfer Mode rules:**

| Event | Closure OS action |
|---|---|
| TRANSFER_IN_PROGRESS detected | Enter Transfer Mode. CLOSURE_INITIATED is SUPPRESSED — do not fire for normal triggers (RESERVATION_EXPIRED, deterioration-unresolved). Customer is actively transferring service, not exiting. |
| TRANSFER_COMPLETED (A17) | Exit old service_instance_id with closure_initiation_reason = `service-transfer` (internal closure code — not surfaced to customer as "exit"). Five closure conditions apply as normal. Custody-side: route to new SI rather than device pickup. Refund: pro-rata carries to new SI (not triggered as independent refund). |
| TRANSFER_CANCELLED (A18) | Exit Transfer Mode. Resume normal exit eligibility. If RESERVATION_EXPIRED was pending, resume from current state. |
| Transfer window timeout (CP-CLOSURE-TRANSFER-SUPPRESS-MAX) | If TRANSFER_COMPLETED or TRANSFER_CANCELLED not received within this window → emit alert. Do NOT auto-exit Transfer Mode without a governing event. Alert Constitution Steward. |

**`service-transfer` vs standard exit:**

| Attribute | Standard exit | service-transfer |
|---|---|---|
| Customer experience | Exit process | Continuous service (new SI) |
| Device pickup | YES (standard recovery) | NO — device continues with customer at new connection |
| Refund trigger | Per standard matrix | Obligation carry to new SI |
| Communication | Two bookend communications | Single "transfer complete" confirmation |
| Trust signal | Per non_recovery_reason | NONE |
| CLOSURE_FINAL on old SI | YES (all 5 conditions, adapted) | YES (all 5 conditions, adapted for transfer context) |

**Transfer Mode does NOT suppress:** `fraud-security`, `b2i-failure`, or `external-life-event` exits. These override Transfer Mode and fire immediately.

### 5.10 Pro-Rata Auto-Trigger *(v1.1 — AMD-EXIT-18)*

On exit with reason `explicit-choice` or `customer-relocation`, Closure OS evaluates pro-rata refund eligibility:

| Condition | Action |
|---|---|
| remaining_days_at_exit > CP-CLOSURE-PRO-RATA-THRESHOLD (default 7 days) | Auto-trigger REFUND_TRIGGERED (type = PRO_RATA) for (remaining_days / total_plan_days) × plan_amount |
| remaining_days_at_exit ≤ CP-CLOSURE-PRO-RATA-THRESHOLD | No pro-rata trigger. Standard refund matrix applies. |

**Calculation:** pro_rata_amount = FLOOR(remaining_days / plan_days × plan_amount) *(CP-CLOSURE-06)*. Minimum payable = ₹1 (prevent ₹0 triggers on rounding).

**Timing:** REFUND_TRIGGERED (type = PRO_RATA) is emitted at CLOSURE_INITIATED, not at CLOSURE_FINAL. Customer should know at the start of the exit process what refund they'll receive.

**Exit reasons NOT eligible for pro-rata:** `non-reaffirmation`, `deterioration-unresolved`, `fraud-security`, `system-termination`, `wiom-asset-reallocation`, `service-unavailability`, `external-life-event`, `b2i-failure`. These have their own refund logic.

### 5.11 Custody Refund Lifecycle — Four Stages *(v1.2 — AMD-EXIT-19)*

The refund/bond resolution process runs through four stages per D-007A. Each stage is customer-visible. Stage advancement = system commitment. Visible commitment breaks the custody-refund deadlock.

| Stage | Name | Meaning | Customer-visible? | What triggers advancement |
|---|---|---|---|---|
| **Stage 1** | REFUND_ELIGIBLE | Customer's refund/bond eligibility confirmed. Amount determined. Conditions stated clearly. | YES — customer sees "You are eligible for ₹X refund. Return your device to receive it." | Custody recovery dispatched to CSP Asset Custody OS |
| **Stage 2** | REFUND_PROVISIONED | Wiom commits the refund amount into a provisional hold. Amount is reserved. | YES — customer sees "₹X is reserved and will be released when device is confirmed received." | Recovery dispatched to CSP + eligibility confirmed |
| **Stage 3** | REFUND_FINALIZED | Device confirmed received (DEVICE_RECOVERED). Refund instruction sent to Payment OS. | YES — customer sees "Device received. ₹X transfer initiated." | DEVICE_RECOVERED custody state (AMD-EXIT-17 auto-trigger) |
| **Stage 4** | REFUND_EXECUTED | Payment OS confirms execution. Money in customer account. | YES — customer sees "₹X credited to your account." | Payment OS emits REFUND_EXECUTED |

**Deadlock break mechanism:**
- **Stage 2 (REFUND_PROVISIONED)** is the key: Wiom commits the amount BEFORE device is returned.
- Customer sees the reservation → eliminates "I won't return without seeing money" problem.
- Stage 2 does NOT release money — it reserves it. If customer ultimately does not return device → provisional hold released per §5.12 write-off rules (AMD-EXIT-21).

**CLOSURE_FINAL Condition 2 application (AMD-EXIT-19):**
- CLOSURE_FINAL requires Stage 3 (REFUND_FINALIZED) initiation — not Stage 4 completion.
- Payment OS async execution cannot block CLOSURE_FINAL indefinitely.
- If Stage 4 fails post-CLOSURE_FINAL → §5.12 Bond Write-Off Protocol applies.

**Stage tracking:**
- `refund_lifecycle_stage` field on CUSTODY_STATE_CHANGED carries: NOT_TRIGGERED / ELIGIBLE / PROVISIONED / FINALIZED / EXECUTED / FAILED / WRITTEN_OFF.
- CM OS must expose current stage to customer-facing surfaces.

### 5.12 Bond Write-Off Protocol *(v1.2 — AMD-EXIT-21)*

Applies to: `CUSTOMER_UNREACHABLE` cases at CP-CLOSURE-BOND-HOLD-LONGSTOP expiry AND `NO_UPI` payment failure cases (including 524 stuck cases).

**Phase A — Automated (Days 0 to CP-CLOSURE-WO-AUTO-WINDOW):**
- Payment OS attempts UPI collection automatically
- On UPI success: REFUND_EXECUTED — case closes
- On UPI failure: log failure reason (UPI_NOT_LINKED / UPI_BLOCKED / ACCOUNT_CLOSED / BENEFICIARY_REJECTED)

**Phase B — Ops Fallback (Days CP-CLOSURE-WO-AUTO-WINDOW to CP-CLOSURE-WO-OPS-WINDOW):**
- CM OS escalates to ops team with customer contact attempt
- Ops attempts: call + WhatsApp + physical address (if available)
- If customer reachable: collect alternate UPI / bank transfer / cash via CSP
- If customer unreachable after CP-CLOSURE-WO-OPS-ATTEMPTS attempts: proceed to Phase C

**Phase C — Alternative Payout (Days CP-CLOSURE-WO-OPS-WINDOW to CP-CLOSURE-BOND-HOLD-LONGSTOP):**
- Offer: credit to Wiom wallet (usable on future recharge)
- If customer accepts: REFUND_EXECUTED with payout_method = WALLET_CREDIT
- If no contact or no acceptance: Phase D

**Phase D — Write-Off (at CP-CLOSURE-BOND-HOLD-LONGSTOP expiry):**
- Conditions for write-off: Phase A failed + Phase B attempted CP-CLOSURE-WO-OPS-ATTEMPTS times with no contact + Phase C offered and no response
- Action: CM OS emits `REFUND_WRITTEN_OFF` (P4). Obligation classified as FINANCIAL — written off in CM OS obligation ledger with write_off_reason = UNREACHABLE_AFTER_EXHAUSTED_PROTOCOL. Closure OS consumes P4 to record the outcome.
- **Value never silently absorbed:** write-off is explicit and auditable — not a silent forfeiture. CM OS records write-off as a customer-level obligation event (in case customer resurfaces with re-entry).
- **Re-entry exception:** If customer resurfaces (CUSTOMER_REENTRY_INITIATED) after write-off → written-off obligation reactivates per D-P07 / AMD-CM-18.

**Prohibited:** Writing off BEFORE exhausting Phases A, B, C. CP-CLOSURE-BOND-HOLD-LONGSTOP is the hard deadline for write-off, not the soft deadline. Steward audits quarterly for premature write-offs.

### 5.13 Reversal Trigger Path *(v1.2 — AMD-EXIT-22)*

**Two paths to RECALL_CANCELLED (both valid per D-P09):**

| Path | Trigger | Zone | Outcome |
|---|---|---|---|
| **Path 1 — Recharge** | Customer recharges during exit window | Zone 1 (trivial) or Zone 2 (bounded) | RECALL_CANCELLED, relationship reverts to ACTIVE_ENTITLED |
| **Path 2 — REVERSAL_REQUESTED** | Customer explicitly signals reversal intent (call, WhatsApp, app) → CM OS captures → REVERSAL_REQUESTED event emitted (Phase 1A A14) | Zone 2 (bounded) ONLY | RECALL_CANCELLED conditional on no physical pickup having occurred |

**Path 2 processing rule (REVERSAL_REQUESTED → RECALL_CANCELLED):**

On REVERSAL_REQUESTED received by Closure OS:

1. Confirm zone: is physical pickup complete? (Check CSP Asset Custody OS — custody_state)
   - If custody_state = DEVICE_RECOVERED → Zone 3 (irreversible). Reversal cannot proceed. Initiate B2I re-entry path (D-012). Communicate to customer: "Device already collected. Start fresh connection anytime: [link]."
   - If physical pickup not yet complete (device not confirmed recovered) → Zone 2. Reversal can proceed.

2. Emit RECALL_CANCELLED to CSP Asset Custody OS (cancel pickup dispatch)

3. Revert relationship-side state: CLOSURE_INITIATED → ACTIVE_ENTITLED
   - **Same service_instance_id** (D-P09: before completion = same SI; no new SI created)
   - Continuity OS resumes normal posture
   - RS OS: no classification reset (D-023 — facts carry; classification re-evaluates from current evidence)

4. Communicate reversal confirmation to customer (per D-018 Late-Response-Frictionless)
   - Zero friction, zero fee, zero posture penalty
   - One clear confirmation

**Zone 2 ONLY invariant:** REVERSAL_REQUESTED is only processable in Zone 2. Zone 1 customers don't need a reversal event — just recharge. Zone 3 is irreversible.

**N-loop protection:** If customer triggers REVERSAL_REQUESTED → RECALL_CANCELLED more than CP-CLOSURE-RECALL-LOOP-THRESHOLD times within CP-CLOSURE-RECALL-LOOP-WINDOW → Closure OS flags for Steward review. RECALL_CANCELLED reversal remains available (doctrine preserved) but ops team is notified.

---

## §6 — FACTS, SIGNALS & DECISION INPUTS

### 6.1 Evidence Sources

| Source | What Closure OS receives | Use |
|---|---|---|
| Continuity OS | RESERVATION_EXPIRED trigger (T+15), customer-initiated exit signal | Entry into Closure authority |
| B2I OS | CLOSURE_HANDOFF command | Install-failure exit |
| CSP Asset Custody OS | Custody outcome events (DEVICE_RECOVERED, DEVICE_NOT_RECOVERED, and dispute resolution outcomes) | Custody roll-up (one-directional: CSP → Closure OS) |
| Recovery OS | Open recovery cases at exit time, Recovery Debt, compensation status | Restorative obligation assessment + attribution composition |
| Relationship-State OS | Classifications at exit time (AT_RISK, Fragile, etc.) | Attribution composition |
| SQ Driver | Quality-failure emissions at exit time | Attribution composition |
| ARR OS | RESOLVING_STATE_CHANGED (MANDATORY on FAILED — AMD-CLOSURE-05 Step 6B) | `deterioration-unresolved` entry |
| Payment infrastructure | Refund eligibility, deposit status | Refund processing |
| Support / Customer Interaction Log | Explicit exit declarations, verbatim exit-language | `explicit-choice` classification |
| Trust & Safety | Fraud/security events | `fraud-security` classification |

**v1.1 additions:**

| Source | What Closure OS receives | Use |
|---|---|---|
| CL OS | TRANSFER_COMPLETED (A17) | Transfer Mode closure trigger (AMD-EXIT-12) |
| CL OS | TRANSFER_CANCELLED (A18) | Transfer Mode resume trigger (AMD-EXIT-12) |
| Payment OS | REFUND_EXECUTED (P2) | Confirm refund processed; advance to Stage 4 REFUND_EXECUTED |
| Payment OS | REFUND_FAILED (P3) | Re-trigger refund per §5.12 Phase A–C protocol or escalate |
| CM OS | REFUND_WRITTEN_OFF (P4) | Record in exit closure; flag to Constitution Steward |

**v1.2 addition:**

| Source | What Closure OS receives | Use |
|---|---|---|
| CM OS / Customer channel | REVERSAL_REQUESTED (A14 — Phase 1A) | Path 2 reversal trigger → RECALL_CANCELLED processing per §5.13 |

### 6.2 Prohibited Inputs

- Customer verbal claims as constituent exit-attribution evidence (context only, Doctrine #19 Clause C)
- Relationship-State OS classifications as direct exit triggers (RS classifies; Closure OS reads at exit time for attribution composition)
- Exit rate / write-off rate / recovery speed as decision inputs (Doctrine #2)

---

## §7 — PERSONALIZATION / CALIBRATION CONTRACT

### 7.1 What Can Be Calibrated

| Parameter | Tunable by | Notes |
|---|---|---|
| Recall window (CP-CLOSURE-18) | Operating data | Custody-economics-anchored; currently 10 days |
| Recovery windows (CP-CLOSURE-19, CP-CLOSURE-22) | Operating data | CSP + third-party timelines |
| Dispute SLA (CP-CLOSURE-20) | Operating data | Currently 7 days |
| Refund target (CP-CLOSURE-21) | Operating data | Target, not hard SLA |
| Bond-hold long-stop (CP-CLOSURE-BOND-HOLD-LONGSTOP) | Operating data | Currently 60 days |
| Communication templates | Content team | Within doctrine constraints |

**v1.2 addition to calibration (AMD-EXIT-21):**

| Parameter | Tuning basis |
|---|---|
| CP-CLOSURE-WO-AUTO-WINDOW | Operating data — average UPI retry success time |
| CP-CLOSURE-WO-OPS-WINDOW | Operating data — average ops contact success timeline |
| CP-CLOSURE-WO-OPS-ATTEMPTS | Operating data — contact exhaustion point |

### 7.2 What Must NOT Be Personalized

- Refund amount per customer "value" — uniform per effort × timing (Doctrine #15)
- Recall urgency per customer "risk" — uniform process
- Communication tone per exit-attribution — informational for all (Doctrine #17)
- Trust-signal emission per customer tenure — signal is evidence-based, not value-based

---

## §8 — INTERFACE CONTRACT

### 8.1 Reads-From

Per §6.1. All custody flows one-directional: CSP Asset Custody OS → Closure OS.

**v1.1 additions consumed:** A17 TRANSFER_COMPLETED (AMD-EXIT-12 trigger), A18 TRANSFER_CANCELLED (resume), P2 REFUND_EXECUTED (Stage 4 advance), P3 REFUND_FAILED (re-trigger/escalate), P4 REFUND_WRITTEN_OFF (record + Steward flag).

**v1.2 addition consumed:** REVERSAL_REQUESTED (A14 from Phase 1A) — Path 2 reversal trigger, processed per §5.13.

**Step 6B additions — events consumed per RR v2.3 (Jun 16 2026):**

**RESOLVING_STATE_CHANGED read contract (MANDATORY on FAILED — Step 6B; AMD-CLOSURE-05):**

> Closure OS consumes RESOLVING_STATE_CHANGED from ARR OS as **MANDATORY — on FAILED disposition only**. When RESOLVING_STATE = FAILED with applicable D26 payload, Closure OS initiates exit with closure_initiation_reason = `deterioration-unresolved` (§5.4 code 3). D26 schema governs the attribution composition at this transition. Closure OS MUST NOT initiate exit on RESOLVING_STATE = IN_PROGRESS or RESOLVED — FAILED disposition is the only trigger. Match via case_id in D26 payload. *(ARR OS §8.2 Event 35; RR v2.3)*

**ARR_D26_CORRECTION_EMITTED read contract (MANDATORY — Step 6B; ESR v2.3 Event 40):**

> Closure OS consumes ARR_D26_CORRECTION_EMITTED from ARR OS as **MANDATORY**. When received: update closure_attribution composition with the corrected D26 field value for this case_id. The D26 payload governs attribution at the Closure OS intake boundary — if D26 attribution is corrected post-emission, Closure OS must reflect the correction to maintain attribution integrity. Dual authorisation (OS Owner + Constitution Steward) is required before ARR OS emits this event. *(ARR OS v2.0 §8.2 Event 40; ESR v2.3; RR v2.3)*

**W1 WORK_ORDER_CANCELLED read contract (MANDATORY — Step 6B; AMD-CLOSURE-06):**

> Closure OS consumes W1 WORK_ORDER_CANCELLED as **MANDATORY**. On W1 received: record service_instance_id as NEVER_ACTIVATED in closure record. CLOSURE_INITIATED must NOT fire for a NEVER_ACTIVATED SI — there is no entitlement to exit from. No custody recovery, no refund trigger (unless Payment OS independently flags a payment obligation per W1 routing). *(Architecture v2.2 §1E.11; RR v2.3)*

### 8.2 Writes-To (Semantic Event Contracts)

**CLOSURE_INITIATED** *(v1.1: consumer list updated — SQ Driver + Recovery OS added)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Semantic guarantee | Closure process has begun. Relationship-side state entered CLOSURE_INITIATED. Reversible until physical pickup (RECALL_CANCELLED path). Carries mandatory structured `closure_initiation_reason` from 10-code taxonomy. |
| Idempotency key | service_instance_id + closure_initiation_reason + closure_initiated_at |
| Schema version | 1.1 (v1.1 — 10-code taxonomy; `service-transfer` internal code added) |
| Required payload | service_instance_id, closure_initiation_reason (10 codes), consent_pathway_type (consent_window / advance_notification / none), closure_initiated_at |
| Consumers | Continuity OS (MANDATORY — stop posture), Relationship-State OS (MANDATORY — reflect), Customer Management OS (MANDATORY — memory), SQ Driver (MANDATORY — SUSPEND monitoring per Phase 1C), Recovery OS (MANDATORY — new case creation suppression per AMD-REC-04), Analytics |

**CLOSURE_FINAL** *(v1.1: SQ Driver MANDATORY HALT added; Step 6A — AMD-CLOSURE-01: trial_conversion_status added from ESR B4 Satyam D1 ruling; schema 1.0→1.2; SR OS MANDATORY added from D1 ruling; Payment OS obligation level corrected to EXPECTED)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Semantic guarantee | All five closure conditions met. Terminal. Service instance lifecycle complete. Carries full closure record. |
| Idempotency key | service_instance_id (one per service instance, ever) |
| Schema version | 1.2 (B1: closure_initiation_reason added — carries same 10-code taxonomy as CLOSURE_INITIATED; B4: trial_conversion_status added per Satyam D1 ruling Jun 11 2026) |
| Required payload | service_instance_id, customer_id, closure_initiation_reason, closure_attribution, custody_outcome (DEVICE_RECOVERED / DEVICE_NOT_RECOVERED), recovery_mode (if recovered), non_recovery_reason (if not recovered), trust_signal_confidence, refund_treatment, refund_amount, restorative_obligation_status (settled / carried), trial_conversion_status (TRIAL_NON_CONVERTED / ESTABLISHED / FIRST_CYCLE — Step 6A: added from ESR B4; RS OS must not weight SERVICE_TRANSFER or EXTERNAL_LIFE_EVENT as negative evidence; TRIAL_NON_CONVERTED gets distinct lower weight per D1), finalized_at |
| Consumers | Relationship-State OS (MANDATORY — reflects EXITED; apply B1 closure_initiation_reason + B4 trial_conversion_status per D1 ruling), Customer Management OS (MANDATORY — person-level memory), SQ Driver (MANDATORY — HALT monitoring permanently per Phase 1C), SR OS (MANDATORY — update service-request eligibility gate; CLOSURE_FINAL = ineligible for new SR OS intake on this SI; service-instance lifecycle scoped per SR OS v1.7; Satyam D1 ruling Jun 11 2026 — Step 6A: AMD-CLOSURE-01), Analytics, Payment OS (EXPECTED — confirm all refund obligations for this SI settled or formally written off; terminal completion signal) |

**CUSTODY_STATE_CHANGED** *(v1.1: refund_lifecycle_stage field added — AMD-ESR-03; v1.2: stage values extended to 7-value enum)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Semantic guarantee | Custody-side state changed. Rolled up from CSP Asset Custody OS outcome events. Carries full custody attributes when terminal. |
| Idempotency key | service_instance_id + prior_custody_state + new_custody_state + changed_at *(Step 6A: split into prior + new per ESR canonical — OS had single custody_state which was ambiguous; AMD-CLOSURE-02)* |
| Schema version | 1.2 (v1.2 — refund_lifecycle_stage 7-value enum: NOT_TRIGGERED / ELIGIBLE / PROVISIONED / FINALIZED / EXECUTED / FAILED / WRITTEN_OFF) |
| Required payload | service_instance_id, prior_custody_state, new_custody_state (5 values each: DEVICE_WITH_CUSTOMER / RECOVERY_IN_PROGRESS / DEVICE_RECOVERED / CUSTODY_DISPUTED / DEVICE_NOT_RECOVERED), changed_at, refund_lifecycle_stage (v1.2 7-value enum: NOT_TRIGGERED / ELIGIBLE / PROVISIONED / FINALIZED / EXECUTED / FAILED / WRITTEN_OFF) *(Step 6A: split custody_state into prior + new per ESR canonical; AMD-CLOSURE-02)* |
| Required when DEVICE_NOT_RECOVERED | non_recovery_reason, recovery_resolution_status (EXHAUSTED / WRITTEN_OFF), trust_signal_confidence, refund_treatment, recovery_paths_attempted |
| Required when DEVICE_RECOVERED | recovery_mode, pickup_timestamp |
| Consumers | Asset Management OS (MANDATORY — terminal states), CSP dispatch, Finance, Analytics |

**DEVICE_NON_RETURN_SIGNAL** *(unchanged from v1.0)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | customer_id (person-level) |
| Partition key | customer_id |
| Semantic guarantee | Device was not recovered. Trust signal emitted as historical evidence, NOT enforcement decision. Carries structured reason and confidence. Consumers own their own action thresholds (Hybrid Authority per Doctrine #7). |
| Idempotency key | customer_id + service_instance_id + emitted_at |
| Schema version | 1.0 |
| Required payload | customer_id, service_instance_id, netbox_id, non_recovery_reason, trust_signal_confidence (HIGH / AMBIGUOUS / NONE), recovery_paths_attempted, emitted_at |
| Correction | Device returned late → revision event appended (original preserved) |
| Consumers | Customer Management OS (MANDATORY — stores as person-level history), Re-entry OS (future — eligibility), Payment OS (future — deposit policy) |

**REFUND_TRIGGERED** *(v1.1: deposit auto-trigger + pro-rata type + schema v1.1 — AMD-EXIT-17/18)*

| Field | Value |
|---|---|
| Event class | COMMAND |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Semantic guarantee | Closure OS has determined refund treatment per Bond-Refund Doctrine. Payment OS processes. |
| Schema version | 1.1 (v1.1 — refund_type field, auto_triggered flag, pro_rata_calculation added) |
| Required payload | service_instance_id, customer_id, refund_amount, refund_type (DEPOSIT / PRO_RATA / BOND_RESOLUTION / WIOM_FAULT / FORFEITED), refund_reason (recovered-in-time / recovered-late / wiom-fault-non-recovery / held-bond-resolution / forfeited / deposit-auto-triggered / pro-rata-explicit-choice / pro-rata-customer-relocation), recovery_mode (if applicable), triggered_at, auto_triggered (boolean — true for AMD-EXIT-17/18 auto-triggers) |
| Conditional payload | pro_rata_calculation REQUIRED when refund_type = PRO_RATA — object: `{ days_used, days_total, daily_rate, deductions, net_refund_amount }` *(F-6-S2 resolved: field names updated to match Satyam A2 ruling Jun 11 2026 — ESR canonical; prior OS names remaining_days/total_plan_days/plan_amount/calculated_amount retired)* |
| Consumers | Payment OS / Credit Ledger (MANDATORY — execute), CM OS (MANDATORY — log refund against correct obligation class: PRO_RATA → financial obligation with days calculation; DEPOSIT → financial obligation with hardware linkage; BOND_RESOLUTION/WIOM_FAULT → OS-determined recovery refund; FORFEITED → trust forfeit post D-007C filter only; Step 6A per RR+ESR: AMD-CLOSURE-03), Analytics (INFORMATIONAL — Step 6A per RR+ESR) |

**Deposit auto-trigger rule (AMD-EXIT-17):** On every DEVICE_RECOVERED event received from CSP Asset Custody OS, Closure OS MUST emit REFUND_TRIGGERED with refund_type = DEPOSIT within CP-CLOSURE-DEPOSIT-REFUND-SLA. This is automatic — no manual gate. Failure to emit within SLA = FM-EXIT-09.

**Pro-rata auto-trigger rule (AMD-EXIT-18):** On CLOSURE_INITIATED with closure_initiation_reason ∈ {`explicit-choice`, `customer-relocation`}, if remaining_days_at_exit > CP-CLOSURE-PRO-RATA-THRESHOLD: emit REFUND_TRIGGERED with refund_type = PRO_RATA at CLOSURE_INITIATED time (not at CLOSURE_FINAL).

**RECALL_CANCELLED** *(v1.1: SQ Driver added; v1.2: Recovery OS added, `customer_reversal_request` cancellation_reason added — AMD-EXIT-22)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Semantic guarantee | Previously initiated recall cancelled because customer recharged or responded. Custody reverts to DEVICE_WITH_CUSTOMER. Relationship reverts to ACTIVE_ENTITLED. Explicit cancellation — without this, reversal is implicit and unauditable. |
| Required payload | service_instance_id, cancellation_reason (customer_recharge / customer_reversal_request / admin_override — `customer_reversal_request` added v1.2 for Path 2 per AMD-EXIT-22), original_recall_initiated_at, cancelled_at |
| Consumers | CSP Asset Custody OS (MANDATORY — stop dispatch), Continuity OS (MANDATORY — clock restart), SQ Driver (MANDATORY — RESUME monitoring, restore prior baseline per Phase 1C), Recovery OS (MANDATORY — lift new-case suppression; resume normal Recovery triggering), Analytics |

*(patch note Jun 12 2026: Recovery OS added — Recovery OS v1.3 §8.1 reads-from table explicitly lists RECALL_CANCELLED MANDATORY. Emitter-side consumer list was behind. ESR and RR were already correct.)*

**NETBOX_RETURNED_TO_POOL** *(Step 6A: split from combined contract — AMD-CLOSURE-04; ESR 28b registered Jun 16 2026)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | netbox_id |
| Partition key | netbox_id |
| Semantic guarantee | Device physically recovered. Single handoff to Asset Management OS for pool re-entry. Post-handoff netbox lifecycle is exclusively Asset Management authority — Closure OS has no further authority over this netbox_id. |
| Idempotency key | netbox_id + last_service_instance_id |
| Schema version | 1.0 |
| Required payload | netbox_id, last_service_instance_id, customer_id, pickup_timestamp, pickup_condition_notes, recovery_mode |
| Consumers | Asset Management OS (MANDATORY — receive netbox into pool; evaluate condition per pickup_condition_notes; assign recovery_mode to asset record) |

**NETBOX_LOST** *(Step 6A: split from combined contract — AMD-CLOSURE-04; ESR 28c registered Jun 16 2026)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | netbox_id |
| Partition key | netbox_id |
| Semantic guarantee | Device not recovered after all recovery paths exhausted. Single handoff to Asset Management OS. Netbox marked lost. Post-handoff netbox lifecycle is exclusively Asset Management authority. |
| Idempotency key | netbox_id + last_service_instance_id |
| Schema version | 1.0 |
| Required payload | netbox_id, last_service_instance_id, customer_id, non_recovery_reason, pickup_condition_notes, recovery_mode |
| Consumers | Asset Management OS (MANDATORY — mark netbox as lost; write off asset; record against last_service_instance_id) |

### 8.3 Write-Back Prohibition

Closure OS never writes to: SQ Driver, Recovery OS, Continuity OS posture, Relationship-State OS classification. Closure OS reflects EXITED for RS consumption but does not author classifications.

---

## §9 — REQUIRED OUTPUTS & DEPENDENCIES

### 9.1 Required Outputs

| # | Output |
|---|---|
| 1 | Relationship-side terminal states (CLOSURE_INITIATED, CLOSURE_FINAL) with full closure record |
| 2 | Custody-side roll-up (5 custody states with mandatory attributes + refund_lifecycle_stage) |
| 3 | Person-level trust signal on device non-return |
| 4 | Refund trigger to Payment OS (including auto-triggers: DEPOSIT on DEVICE_RECOVERED, PRO_RATA on eligible exits) |
| 5 | Two mandatory bookend communications per exit (closure-initiation + closure-conclusion) |
| 6 | Three structured reason/attribution taxonomies (10 + 7 + 5 codes) |
| 7 | Netbox handoff to Asset Management OS |
| 8 | Restorative obligation resolution or formal carry (C3) |
| 9 | *(v1.1)* Transfer Mode management — suppress CLOSURE_INITIATED during TRANSFER_IN_PROGRESS |
| 10 | *(v1.2)* Four-stage refund lifecycle tracking (ELIGIBLE → PROVISIONED → FINALIZED → EXECUTED) with customer-visible stage state |
| 11 | *(v1.2)* D-007C filter evidence log on every CUSTOMER_REFUSED setting |
| 12 | *(v1.2)* Bond Write-Off Protocol execution audit (Phase A–D with evidence at each phase) |
| 13 | *(v1.2)* Reversal confirmation communication on Path 2 RECALL_CANCELLED |

### 9.2 Required Dependencies

| # | Dependency | Owner | Notes |
|---|---|---|---|
| 1 | CSP Asset Custody OS (physical recovery operations) | CSP-side | v1.2: DEVICE_RECOVERED triggers Stage 3 + deposit auto-refund |
| 2 | Payment OS (refund processing) | Payment infrastructure | v1.2: Phase A–C bond write-off protocol execution |
| 3 | Customer Management OS (person-level memory storage, identity resolution) | CM OS | v1.2: Phase B contact escalation; obligation write-off recording per AMD-CM-18 |
| 4 | Communications layer (multi-channel delivery) | Communications infrastructure | |
| 5 | Continuity OS (RESERVATION_EXPIRED trigger, positive-intent-signal definition) | Continuity OS | v1.1: Transfer Mode coordination; AMD-CON-16 suppresses RESERVATION_EXPIRED during Recovery case |
| 6 | Relationship-State OS v1.3 (classifications at exit time for attribution composition) | RS OS | v1.2: D-023 facts carry on Path 2 reversal — RS does NOT reset |
| 7 | Recovery OS v1.2 (open cases + Recovery Debt at exit time for obligation assessment) | Recovery OS | |
| 8 | *(v1.1)* CL OS (TRANSFER_COMPLETED A17, TRANSFER_CANCELLED A18) | CL OS | AMD-EXIT-12 Transfer Mode |

---

## §10 — CONFLICT RESOLUTION

### 10.1 Relationship-Side vs Custody-Side Divergence

The two state machines may diverge: CLOSURE_INITIATED on relationship-side while recovery is in progress on custody-side is normal. CLOSURE_FINAL requires BOTH machines to reach terminal. Divergence is operational reality, not conflict.

### 10.2 Custody Disputes

Custody disputes resolved by Closure OS per Doctrine #11. Structurally separated from CSP Asset Custody OS. Default favors customer when evidence sparse. Fixed evidence hierarchy (V1: simple; V2: full governed set). CP-CLOSURE-20 SLA = 7 days. Irresolvable within SLA → DEVICE_NOT_RECOVERED (non_recovery_reason = DISPUTE_UNRESOLVED).

### 10.3 Attribution Conflicts

When upstream evidence supports multiple attributions, Closure OS composes the highest-confidence attribution. Ambiguous → `unknown`. No forced resolution — `unknown` is the honest default.

---

## §11 — METRICS & FALSIFICATION

### 11.1 Metric Architecture

| Category | Metric | Role |
|---|---|---|
| **OS integrity (governing)** | **Exit integrity audit** — % of exits where all 5 closure conditions met + reason classified + communication delivered + custody resolved per doctrine | Governs Closure OS health |
| Audit metric | False-positive exit rate — % recall starts reversed by continuation signal | Constitution Steward tracks (NOT a business KPI) |
| Supporting metric | Pickup-period success rate — (CSP recovery + recharge salvage during recall + 3PL recovery) / total recall-triggered cases | Operational visibility. NOT a governing metric. |
| **No business outcome metric** | Exit rate, write-off rate, save rate, recovery speed explicitly excluded | Doctrine #2 |

### 11.2 Architecture Falsification

| Failure mode | Detection | Required response |
|---|---|---|
| Exit-rate optimization pressure | KRAs added that target lower exits; threshold changes correlate with board cycles | Constitution Steward investigation + threshold rollback |
| COST_WRITE_OFF customer-cause displacement | COST_WRITE_OFF volume rising while CUSTOMER_REFUSED declining | Quarterly audit per Doctrine #6 Sub-Clause |
| Wiom-asset-reallocation threshold drift | Reallocation windows shortened or application expanded | Quarterly audit per Doctrine #10 |
| Attribution-Unknown manufacturing | `unknown` declining faster than upstream evidence improving | Doctrine #19 Clause D enforcement |
| Trust-signal misapplication | Signal applied to low-confidence identity match | Doctrine #23 enforcement via Customer Management OS |
| Silent exits | CLOSURE_INITIATED without both bookend communications | Doctrine #25 violation — immediate investigation |
| Custody limbo accumulation | CLOSURE_INITIATED → CLOSURE_FINAL gap growing beyond CP-CLOSURE-19 + CP-CLOSURE-22 | Operational review + backward-remediation trigger |
| Restorative obligation escape | Obligations not resolved or formally carried at CLOSURE_FINAL | Doctrine #26 / C3 violation — immediate investigation |

---

## §12 — INVARIANTS

| Code | Name | Rule |
|---|---|---|
| INV-EXIT-01 | Five-Closure-Terminal | CLOSURE_FINAL requires ALL five closure conditions. No shortcut. |
| INV-EXIT-02 | Orthogonal-State-Machines | Relationship-side and custody-side are independent. Collapsing prohibited. (Doctrine #5) |
| INV-EXIT-03 | Integrity-Not-Rate | Closure OS optimizes integrity, never exit rate/write-off rate/save rate/recovery speed. (Doctrine #2) |
| INV-EXIT-04 | No-Silent-Exit | Every exit delivers two mandatory bookend communications. (Doctrine #25) |
| INV-EXIT-05 | Mandatory-Reason | Every CLOSURE_INITIATED carries structured `closure_initiation_reason`. No emission without reason. (Doctrine #3) |
| INV-EXIT-06 | Mandatory-Non-Recovery-Reason | Every DEVICE_NOT_RECOVERED carries structured `non_recovery_reason`. (Doctrine #6) |
| INV-EXIT-07 | Trust-Signal-Is-Evidence | Trust signal is historical evidence, not enforcement decision. Consumers own action thresholds. (Doctrine #7) |
| INV-EXIT-08 | Recovery-Ops-Not-Exit | Closure OS does not author recovery substates or orchestrate field workflow. (Doctrine #4) |
| INV-EXIT-09 | Attribution-Composed-Not-Authored | Closure OS composes attribution from upstream evidence. Does not independently infer. (Doctrine #19) |
| INV-EXIT-10 | Customer-Choice-Positively-Earned | `customer-choice` attribution requires positive evidence. Never inferred from absence of Wiom-failure evidence. (Doctrine #19C) |
| INV-EXIT-11 | Attribution-Never-Affects-Refund | Attribution drives learning + memory. Never affects refund or dignity. (Doctrine #19E) |
| INV-EXIT-12 | Self-Return-First | Self-return actively offered as first option in every exit communication. (Doctrine #13) |
| INV-EXIT-13 | Multi-Channel-Communication | Exit communications never app-only. SMS/WhatsApp fallback mandatory. (Doctrine #14) |
| INV-EXIT-14 | Frictionless-Reversal | Late response during reversibility → zero friction, zero fee, zero posture penalty. (Doctrine #18) |
| INV-EXIT-15 | Recall-Informational-SD-First | Recall communication states facts and options. No persuasion, no guilt, no urgency theatre. (Doctrine #17) **SD-first framing:** the security deposit must lead every recall communication — "Your ₹300 security deposit is still with Wiom. We do not want your money to remain blocked." Generic "return your device" language without SD context is prohibited. |
| INV-EXIT-16 | Announced-Pickup | No physical pickup without prior confirmation communication. (Doctrine #17 Sub-Clause) |
| INV-EXIT-17 | Post-Exit-Silence | After CLOSURE_FINAL, contact is obligation-only. CLOSURE_FINAL removes marketing addressability. (Doctrine #24) |
| INV-EXIT-18 | Bond-Independence | Trust signal confidence and refund treatment are independently derived. Neither computed from the other. (Doctrine #15B) |
| INV-EXIT-19 | No-Obligation-Escape | Exit does not extinguish restorative obligations. Settled or formally carried. (Doctrine #26) |
| INV-EXIT-20 | Memory-Tiered | Carried-forward (person-level, runtime-queryable) / archived (service-instance-level, never auto-applied) / dissolved. (Doctrine #20) |
| INV-EXIT-21 | Fresh-Start-Per-Instance | Quality/relationship memory resets per service_instance. Conduct memory persists per person. (Doctrine #21) |
| INV-EXIT-22 | Transfer-Mode-Suppression | CLOSURE_INITIATED must NOT fire for standard triggers (RESERVATION_EXPIRED, deterioration-unresolved) while TRANSFER_IN_PROGRESS is active. Exception: fraud-security, b2i-failure, external-life-event override regardless. (AMD-EXIT-12, v1.1) |
| INV-EXIT-23 | Customer-Relocation-Is-Not-Trust | `customer-relocation` closure_initiation_reason must NEVER generate a trust signal (DEVICE_NON_RETURN_SIGNAL confidence = NONE). Customer moving is not a conduct event. (AMD-EXIT-11, v1.1) |
| INV-EXIT-24 | Deposit-Auto-Trigger-On-Recovery | On every DEVICE_RECOVERED event, REFUND_TRIGGERED (type = DEPOSIT) MUST be emitted within CP-CLOSURE-DEPOSIT-REFUND-SLA. Manual approval is NOT required. Failure = FM-EXIT-09. (AMD-EXIT-17, v1.1) |
| INV-EXIT-25 | Pro-Rata-Declared-at-CLOSURE_INITIATED | REFUND_TRIGGERED (type = PRO_RATA) on eligible exits must be emitted at CLOSURE_INITIATED time, not deferred to CLOSURE_FINAL. Customer must know their refund entitlement at the start of the exit process. (AMD-EXIT-18, v1.1) |
| INV-EXIT-26 | Customer-Relocation-Re-Connection-Offer | On `customer-relocation` exit, Closure OS MUST surface the option to re-connect at new address (if Wiom-served) via B2I in the closure-initiation communication. C4 obligation. (AMD-EXIT-11, v1.1) |
| INV-EXIT-27 | Four-Stage-Lifecycle-Required-on-DEVICE_RECOVERED | On every DEVICE_RECOVERED event, Closure OS MUST initiate the four-stage refund lifecycle per §5.11. Stage 1 when recovery dispatched to CSP. Stage 2 before or when recovery dispatched. Stage 3 = DEVICE_RECOVERED + REFUND_TRIGGERED(DEPOSIT). CLOSURE_FINAL cannot fire without Stage 3 initiation on DEVICE_RECOVERED cases. (AMD-EXIT-19, v1.2) |
| INV-EXIT-28 | D-007C-Filter-Before-CUSTOMER_REFUSED | CUSTOMER_REFUSED non_recovery_reason MUST NOT be set without documented D-007C filter completion (both checks verified + operator reference logged). CUSTOMER_REFUSED set without filter = INV-EXIT-28 violation. Trust signal with HIGH confidence generated by un-filtered CUSTOMER_REFUSED = invalid trust signal per D-024. (AMD-EXIT-20, v1.2) |
| INV-EXIT-29 | Write-Off-Only-After-Phase-A-C-Exhaustion | REFUND_WRITTEN_OFF MUST NOT be emitted before Phase A (automated retry), Phase B (ops attempts ≥ CP-CLOSURE-WO-OPS-ATTEMPTS), and Phase C (alternative payout offer) have been executed and failed or declined. Re-entry exception: written-off obligation reactivates on CUSTOMER_REENTRY_INITIATED per AMD-CM-18. (AMD-EXIT-21, v1.2) |

---

## §13 — TRADE-OFFS

| Code | Trade-Off | Chosen | Why |
|---|---|---|---|
| TRD-EXIT-01 | Integrity vs speed | Integrity | Five closure conditions mean slower finalization but complete closure. Limbo is worse than delay. |
| TRD-EXIT-02 | Customer-default in disputes | Pro-customer | ₹300 downside bounded; trust damage unbounded. Asymmetric trust posture. (Doctrine #11) |
| TRD-EXIT-03 | Held-bond complexity vs simple forfeiture | Held bond with long-stop | Premature forfeiture punishes innocent unreachable customers. Held bond with CP-CLOSURE-BOND-HOLD-LONGSTOP balances fairness with accounting closure. |
| TRD-EXIT-04 | Bounded reversibility vs clean cut | Bounded (until physical pickup) | Friction-on-return punishes the exact outcome Closure OS wants — retained customer. (Doctrine #18) |
| TRD-EXIT-05 | Attribution at Exit vs deferred | At exit (composed) | Without attribution, quality-caused exits are invisible. Composition is cheap; independent inference is prohibited. |
| TRD-EXIT-06 | Self-return incentive vs pickup convenience | Self-return earns maximum tier | Aligns all parties: Wiom saves cost, customer gets full refund, fastest recovery. (Doctrine #13) |

---

## §14 — STRUCTURAL ASSUMPTIONS

| Code | Assumption | Detail |
|---|---|---|
| ASM-EXIT-01 | CSP Asset Custody OS operational | Physical recovery depends on CSP dispatch infrastructure |
| ASM-EXIT-02 | Payment OS processes refunds | Closure OS triggers; Payment executes |
| ASM-EXIT-03 | Customer Management OS stores trust signals | Person-level memory depends on CM OS |
| ASM-EXIT-04 | Multi-channel communication infrastructure | SMS/WhatsApp delivery survives app uninstall |
| ASM-EXIT-05 | Continuity OS defines "positive intent signal" | What counts as recharge/consent during reversibility window |
| ASM-EXIT-06 | Constitution Steward audit function independent | Quarterly reviews of COST_WRITE_OFF, reallocation, attribution |

---

## §15 — FAILURE MODES & ROLLBACK

| Code | Failure | Required response |
|---|---|---|
| FM-EXIT-01 | Silent exit detected | Immediate investigation. Trace communication failure. Retroactive bookend delivery. |
| FM-EXIT-02 | Custody limbo accumulating | **Current large-scale failure, not edge-case.** Operating data: 38.5% of PUT tickets are truly silent unrecovered; 27% of pickups happen but aren't marked; 45.7% refund success rate. Backward-remediation workstream mandatory at deployment. Formalize closure on stale CLOSURE_INITIATED using Closure OS infrastructure. |
| FM-EXIT-03 | COST_WRITE_OFF laundering | Freeze COST_WRITE_OFF classification. Constitution Steward audit. Reclassify affected cases. |
| FM-EXIT-04 | Trust signal on wrong person | Freeze signal application. Customer Management OS identity review. Revision event if confirmed wrong. |
| FM-EXIT-05 | Refund stuck (Payment OS failure) | Refund failure does not block CLOSURE_FINAL (Doctrine #26 gates on resolution, not execution). Retry. Escalate. |
| FM-EXIT-06 | Unannounced pickup | CSP Asset Custody OS violation. Flag. Retrain CSP. Compensate customer if applicable. |
| FM-EXIT-07 | Restorative obligation silently dropped | Doctrine #26 / C3 violation. Immediate recovery of obligation. Audit trail reconstruction. |
| FM-EXIT-08 | Reallocation threshold drift | Rollback to last audited threshold. Constitution Steward review. |
| FM-EXIT-09 | DEPOSIT auto-trigger not emitted within CP-CLOSURE-DEPOSIT-REFUND-SLA on DEVICE_RECOVERED | Violation of INV-EXIT-24. Immediate investigation. Queue missed auto-trigger. Audit all DEVICE_RECOVERED events without corresponding REFUND_TRIGGERED(DEPOSIT) within SLA. This is the 524 stuck-case failure mode — systematic breach = backward remediation workstream. |
| FM-EXIT-10 | CLOSURE_INITIATED fires during TRANSFER_IN_PROGRESS (INV-EXIT-22 violated) | Recall/cancel the erroneously fired CLOSURE_INITIATED if pickup not yet started. If pickup started — contact CSP to halt immediately. Log as Transfer Mode suppression failure. |
| FM-EXIT-11 | `customer-relocation` coded as `service-unavailability` | Audit-detected miscoding. Correct exit record. Customer may have received wrong refund treatment — investigate and remediate. |
| FM-EXIT-12 | Pro-rata not triggered at CLOSURE_INITIATED; deferred or missing | Customer informed of refund too late. Manual pro-rata calculation + Payment OS trigger. Flag as INV-EXIT-25 breach. |
| FM-EXIT-13 | Stage 2 (REFUND_PROVISIONED) not communicated to customer before pickup request | INV-EXIT-27 violation risk. Customer may refuse pickup conditionally (the deadlock AMD-EXIT-19 was designed to prevent). Immediately communicate Stage 2 provisional hold. Re-offer pickup appointment. Do NOT set CUSTOMER_REFUSED until D-007C filter applied. (AMD-EXIT-19) |
| FM-EXIT-14 | CUSTOMER_REFUSED set without D-007C filter evidence (INV-EXIT-28 violated) | Invalidate the CUSTOMER_REFUSED setting. Remove HIGH trust signal generated. Apply D-007C filter retroactively. If filter fails → reclassify non_recovery_reason per actual cause. Audit CUSTOMER_REFUSED cohort for systemic filter bypass. (AMD-EXIT-20) |
| FM-EXIT-15 | REFUND_WRITTEN_OFF emitted before Phases A–B–C exhaustion (INV-EXIT-29 violated) | Reinstate the written-off obligation. Execute Phases A–C from current state. Document as premature write-off. If customer resurfaces → AMD-CM-18 reactivation applies regardless. (AMD-EXIT-21) |

---

## §16 — FEEDBACK LOOPS

### Participates In

| Loop | Closure OS Role |
|---|---|
| Continuity → Closure (RESERVATION_EXPIRED trigger) | Receives entry trigger |
| CSP Asset Custody → Closure (custody outcomes) | Rolls up outcomes |
| Closure → Customer Management (trust signal, memory) | Emits person-level artifacts |
| Closure → Payment (refund trigger) | Triggers financial processing |
| Closure → Asset Management (netbox handoff) | Single terminal handoff |
| Closure → Analytics (exit record) | Feeds system learning |

### Does NOT Participate In

| Loop | Why |
|---|---|
| Closure → At-Risk Resolution | Closure does not trigger at-risk resolution (Doctrine #2). At-Risk Resolution OS feeds Closure, not reverse. |
| Closure → Continuity posture | Closure does not set posture. |
| Closure → SQ/Recovery truth | One-directional: reads at exit time, never writes back. |

---

## §17 — DEFERRED DECISIONS

### 17.1 Build-Blocking

| Decision | Owner |
|---|---|
| Multi-channel communication infrastructure (SMS/WhatsApp) | Engineering |
| CSP Asset Custody OS integration (outcome event contract) | CSP-side + Closure OS |
| Backward-remediation workstream for legacy limbo | Ops + Engineering |

### 17.2 Launch-Blocking

| Decision | Owner |
|---|---|
| CP-CLOSURE-23 value (wiom-asset-reallocation consent window) | Founder + Product |
| Communication templates (all 10 exit reasons × 2 bookends) | Continuity Owner + Communications |
| Dispute evidence hierarchy V1 | Closure OS Owner + Legal |
| Refund → Payment OS event interface validation | Closure OS + Payment |

### 17.3 Post-Launch Tunable

| Decision | Owner |
|---|---|
| CP-CLOSURE-22 calibration (third-party window) | Operating data |
| CP-CLOSURE-24 calibration (service-return-promise sunset) | Operating data |
| Full dispute evidence hierarchy (telemetry disconnect, geotag, OTP) | V2 |
| `customer-choice_subreason` decomposition | V2, from operating data |

### 17.4 Future-OS Dependency

| Decision | Owner |
|---|---|
| Re-entry orchestration | Re-entry OS (future) |
| Long-dormancy threshold for wiom-asset-reallocation trigger | Future work |
| Digital-service exit variant (no custody) | Multi-service readiness |
| Person-Level Obligation Ledger | Customer Management OS |
| Repeated-reversal pattern detection | Downstream (RS / Continuity) |

**Additional deferred decisions from v1.1:**

| Decision | Status | Owner | Blocks |
|---|---|---|---|
| CP-CLOSURE-DEPOSIT-REFUND-SLA / CP-CLOSURE-05 value (deposit refund auto-trigger SLA) | TBD | Closure OS Owner + Payment | AMD-EXIT-17 SLA enforcement |
| CP-CLOSURE-PRO-RATA-THRESHOLD / CP-CLOSURE-25 value (pro-rata threshold days) | Default 7 days | Closure OS Owner + Product | AMD-EXIT-18 eligibility cutoff |
| Customer-relocation new-address B2I handoff interface | Pending | B2I OS + Closure OS | INV-EXIT-26 re-connection offer |

---

## §18 — VERSION HISTORY

| Version | Date | Key Changes |
|---|---|---|
| **v3.0** | **June 22, 2026** | **OS Boundary Test Standard Process v1.1 cleanup. Custody-side workflow states removed from named state machine: DEVICE_WITH_CUSTOMER (default state, no cross-OS behavioral gate), RECOVERY_IN_PROGRESS (Workflow State — other OSes respond to CUSTODY_STATE_CHANGED event; Stage 2 is Closure OS internal action), CUSTODY_DISPUTED (Workflow State — CLOSURE_FINAL blocking is internal Closure OS invariant; other OSes gate on terminal states). 4 named OS states remain: CLOSURE_INITIATED, CLOSURE_FINAL, DEVICE_RECOVERED, DEVICE_NOT_RECOVERED. §8.2 event contracts untouched — CUSTODY_STATE_CHANGED payload enum retains all 5 state values.** |
| v2.0 | June 16, 2026 | Full consolidation. All versions v1.0 through v1.3 integrated into single authoritative document. Verbatim body text restored (v1.1–v1.3 used diff format with "Unchanged from v1.0.1" shorthand). Step 4C complete: §19 fully rewritten with SPR canonical IDs — OS-spec local IDs CP-CLOSURE-01–08/10/11 retired; 9 new SPR params registered (CP-CLOSURE-18–26); 28 body ref corrections; 3 new aliases added to SPR v2.9. Step 4D complete: CP-CLOSURE-06 cited alongside pro-rata formula in §5.10. 29 invariants (INV-EXIT-01–29, no gaps), 15 failure modes, 6 trade-offs, 6 assumptions, 7→8 event contracts, 13 required outputs, 16 SPR-canonical params in §19. **Step 6 post-consolidation registry audit (Jun 16 2026): 8 gaps resolved — 6A: CLOSURE_FINAL trial_conversion_status+schema+SR OS (AMD-CLOSURE-01); CUSTODY_STATE_CHANGED idempotency+payload prior/new split (AMD-CLOSURE-02); REFUND_TRIGGERED CM OS+Analytics consumers (AMD-CLOSURE-03); NETBOX split into two explicit contracts with idempotency keys (AMD-CLOSURE-04). 6B: RESOLVING_STATE_CHANGED MANDATORY read contract added (AMD-CLOSURE-05); W1 WORK_ORDER_CANCELLED MANDATORY read contract added (AMD-CLOSURE-06). ESR: CLOSURE_INITIATED initiated_at→closure_initiated_at; DEVICE_NON_RETURN_SIGNAL idempotency key added. Flags for Satyam: CLOSURE_FINAL closure_reason_structured field + Recovery OS consumer; REFUND_TRIGGERED pro_rata_calculation internal field names.** LOCKED. |
| v1.3 | June 12, 2026 | Exit→Closure canon rename cascade (Satyam Jun 12 2026). OS name: Exit OS → Closure OS throughout. Event names: CLOSURE_INITIATED (was EXIT_INITIATED), CLOSURE_FINAL (was EXITED_FINAL), CLOSURE_CONFIRMED (was EXIT_CONFIRMED), CLOSURE_HANDOFF (was EXIT_HANDOFF). Fields: closure_initiation_reason, closure_attribution, closure_initiated_at, closure_confirmed_at, closure_reason_structured. Param prefix: CP-CLOSURE-* (was CP-EXIT-*) throughout §19 + all body refs. Bookend comms: closure-initiation communication + closure-conclusion communication. Suppression reason: CLOSURE_IN_PROGRESS (was EXIT_IN_PROGRESS). File renamed wiom-cust-closure-os-v1.3-locked-20260612.md. LOCKED. |
| v1.2 | June 11, 2026 | Phase 2 roll-in. §5.3 Condition 2 updated: CLOSURE_FINAL requires Stage 3 initiation (not Stage 4 completion). §5.5 CUSTOMER_REFUSED: D-007C filter mandatory before setting — two checks (conditional non-return ≠ refusal; Wiom must complete its obligations first); audit required (AMD-EXIT-20). §5.7 Zone 2 updated: Path 2 REVERSAL_REQUESTED → RECALL_CANCELLED added. §5.11 NEW: Custody Refund Lifecycle four stages (ELIGIBLE/PROVISIONED/FINALIZED/EXECUTED) — Stage 2 provisional hold breaks 524-case custody-refund deadlock (AMD-EXIT-19). §5.12 NEW: Bond Write-Off Protocol Phase A–D (AMD-EXIT-21) — automated retry → ops fallback → wallet credit offer → write-off at CP-CLOSURE-BOND-HOLD-LONGSTOP; value never silently absorbed; re-entry exception via AMD-CM-18. §5.13 NEW: Reversal Trigger Path (AMD-EXIT-22) — Path 2 REVERSAL_REQUESTED processing: Zone 2 only, same SI (D-P09), zero friction, D-023 facts carry, N-loop protection. §8.2: RECALL_CANCELLED cancellation_reason updated (`customer_reversal_request` added); CUSTODY_STATE_CHANGED schema v1.2 (7-value refund_lifecycle_stage); Recovery OS added to RECALL_CANCELLED consumers (patch). INV-EXIT-27/28/29, FM-EXIT-13/14/15 added. 5 new params: CP-CLOSURE-WO-AUTO-WINDOW, CP-CLOSURE-WO-OPS-WINDOW, CP-CLOSURE-WO-OPS-ATTEMPTS, CP-CLOSURE-RECALL-LOOP-THRESHOLD, CP-CLOSURE-RECALL-LOOP-WINDOW. LOCKED June 11, 2026. |
| v1.1 | June 8, 2026 | Roll-in — Gate A GO (Satyam). §4.1: four-tier entity hierarchy + product_id (AMD-EH). §5.4: `customer-relocation` added as code 10 — distinct from `service-unavailability` and `explicit-choice`; trust signal NONE; pro-rata refund on AMD-EXIT-18 threshold; re-connection offer required (AMD-EXIT-11). §5.9 NEW: Transfer Mode — CLOSURE_INITIATED suppressed during TRANSFER_IN_PROGRESS; close with `service-transfer` on A17; resume on A18 (AMD-EXIT-12). §5.10 NEW: Pro-Rata Auto-Trigger — `explicit-choice` + `customer-relocation` exits with remaining_days > CP-CLOSURE-PRO-RATA-THRESHOLD trigger REFUND_TRIGGERED(PRO_RATA) at CLOSURE_INITIATED (AMD-EXIT-18). §8.1: A17/A18 consumed (transfer mode); P2 REFUND_EXECUTED + P3 REFUND_FAILED + P4 REFUND_WRITTEN_OFF consumed. §8.2: CUSTODY_STATE_CHANGED v1.1 adds refund_lifecycle_stage field (AMD-ESR-03); REFUND_TRIGGERED v1.1 adds refund_type + auto_triggered + pro_rata_calculation; deposit auto-trigger rule (AMD-EXIT-17); consumer lists updated — SQ Driver added to CLOSURE_INITIATED (MANDATORY SUSPEND), RECALL_CANCELLED (MANDATORY RESUME), CLOSURE_FINAL (MANDATORY HALT); Recovery OS added to CLOSURE_INITIATED (MANDATORY suppression). INV-EXIT-22–26, FM-EXIT-09–12, CP-CLOSURE-09/10/11 added. LOCKED by Satyam — Gate A GO (8 Jun 2026). |
| v1.0.1 | May 28, 2026 | Amendment: Rename cascade (Retention OS → At-Risk Resolution OS; RETENTION_ACTIVE → RESOLVING; retention-failed → at-risk-resolution-failed). Added `external-life-event` exit reason (code 9) from At-Risk Resolution OS Block J — customer death is not customer-choice; dignified silence, obligation discharge to next-of-kin, full refund. Taxonomy now 9 codes. LOCKED. |
| v1.0 | May 19, 2026 | Initial spec from Exit OS questionnaire (962 lines, 26 doctrines, independently verified). Two orthogonal state machines (4 relationship-side + 5 custody-side). Three reason taxonomies: `exit_initiation_reason` (8 codes), `non_recovery_reason` (7 codes), `exit_attribution` (5 values composed). Five closure conditions for EXITED_FINAL. Bond-Refund Doctrine (good-faith tracking + trust/refund independence). Memory tiering (carried-forward / archived / dissolved). 4-C Constitution audit passed. Pre-lock hardening: Consultant 5 must-fixes (obligation carry semantics, attribution composition, recovery_resolution_status, bounded adjudication, reallocation guardrails). Consumer obligation matrix + V1 gates (12) added. Operating team ground truth integrated. Pickup-proof requirements added. SD-first communication principle locked. Administrative limbo escalated from edge-case to large-scale current failure. 21 invariants, 6 trade-offs, 6 assumptions, 8 failure modes, 8 parameters, 7 semantic events, 12 V1 gates. LOCKED. |

### Cross-OS Version Dependencies

| This OS Version | Requires |
|---|---|
| Closure OS v2.0 | Continuity OS v1.1 (RESERVATION_EXPIRED trigger; Transfer Mode coordination; AMD-CON-16 suppresses RESERVATION_EXPIRED during Recovery case) |
| Closure OS v2.0 | CSP Asset Custody OS (custody outcome events — DEVICE_RECOVERED triggers Stage 3 + deposit auto-refund) |
| Closure OS v2.0 | Customer Management OS v1.2 (trust signal storage; identity; Phase B bond write-off contact escalation; AMD-CM-18 obligation reactivation on re-entry after write-off) |
| Closure OS v2.0 | Payment OS (refund processing — DEPOSIT auto-trigger + PRO_RATA auto-trigger + Phase A–C bond write-off protocol) |
| Closure OS v2.0 | Recovery OS v1.2 (obligation assessment at exit — AMD-REC-06 transfer closure; RECOVERY_CASE_HOLD_FLAG path per AMD-REC-07) |
| Closure OS v2.0 | Relationship-State OS v1.3 (attribution composition at exit; D-023 facts carry on Path 2 reversal — RS does NOT reset classification) |
| Closure OS v2.0 | CL OS (TRANSFER_COMPLETED A17 + TRANSFER_CANCELLED A18 — AMD-EXIT-12 Transfer Mode) |
| Closure OS v2.0 | SQ Driver v1.1 (CLOSURE_INITIATED → SUSPEND, RECALL_CANCELLED → RESUME, CLOSURE_FINAL → HALT — Phase 1C consumer obligations) |
| Closure OS v2.0 | ESR v2.x (CUSTODY_STATE_CHANGED v1.2 schema; REFUND_TRIGGERED v1.1; REVERSAL_REQUESTED A14 from Phase 1A) |
| Closure OS v2.0 | ARR OS v1.3 (D26 payload schema per AMD-ARR-12 received by Closure OS on at-risk-resolution-failed) |

---

## §19 — PARAMETERS & THRESHOLDS

*Step 4C complete (Jun 16 2026). All IDs are SPR canonical (SPR v2.9 Section 6). OS-spec local IDs CP-CLOSURE-01–08/10/11 retired — they were working labels only, never SPR-canonical. Engineers: use SPR v2.9 for all implementation values. Every param below has a 1:1 row in SPR Section 6.*

| SPR Canonical ID | Named alias | Name | V1 Default | Range | Unit | SPR Class | Status |
|---|---|---|---|---|---|---|---|
| CP-CLOSURE-05 | CP-CLOSURE-DEPOSIT-REFUND-SLA | Deposit refund SLA — auto-trigger on DEVICE_RECOVERED | 7 | 3–14 | days | SLA | LOCKED |
| CP-CLOSURE-11 | CP-CLOSURE-WO-AUTO-WINDOW | REFUND_WRITTEN_OFF protocol — Phase A UPI retry window | 7 | 3–14 | days | WINDOW | LOCKED |
| CP-CLOSURE-12 | CP-CLOSURE-WO-OPS-ATTEMPTS | REFUND_WRITTEN_OFF protocol — Phase B manual outreach attempts | 3 | 2–5 | count | THRESHOLD | LOCKED |
| CP-CLOSURE-13 | CP-CLOSURE-WO-OPS-WINDOW | REFUND_WRITTEN_OFF protocol — Phase B outreach window | 30 | 14–45 | days | WINDOW | LOCKED |
| CP-CLOSURE-16 | CP-CLOSURE-RECALL-LOOP-THRESHOLD | Recall loop threshold — max RECALL_CANCELLED reversals before Steward flag | 2 | 1–3 | count | THRESHOLD | LOCKED |
| CP-CLOSURE-17 | CP-CLOSURE-RECALL-LOOP-WINDOW | Recall loop window — window for counting RECALL_CANCELLED loops | 90 | 60–180 | days | WINDOW | LOCKED |
| CP-CLOSURE-18 | — | Reservation-expiry recall window — T+15 to CLOSURE_INITIATED (non-reaffirmation path) | 10 | 7–14 | days | WINDOW | LOCKED |
| CP-CLOSURE-19 | — | CSP recovery window before escalation — CLOSURE_INITIATED to third-party escalation | 15 | 10–21 | days | WINDOW | LOCKED |
| CP-CLOSURE-20 | — | Custody dispute resolution SLA — adjudication window | 7 | 7–14 | days | SLA | LOCKED |
| CP-CLOSURE-21 | — | Target refund window — standard cases (non-bond, non-write-off) | 10 | 7–14 | days | WINDOW | CALIBRATION |
| CP-CLOSURE-22 | — | Third-party / Wiom-direct recovery escalation window — post-T+40 | 30 | 21–45 | days | WINDOW | CALIBRATION |
| CP-CLOSURE-23 | — | Wiom-asset-reallocation advance consent window — notice before asset recall | TBD | TBD | days | WINDOW | PENDING |
| CP-CLOSURE-24 | — | Service-return-promise sunset — window within which Wiom must honour restoration promise | 12 | 6–24 | months | WINDOW | LOCKED |
| CP-CLOSURE-25 | CP-CLOSURE-PRO-RATA-THRESHOLD | Pro-rata refund threshold — minimum remaining days at exit to trigger pro-rata refund | 7 | 3–14 | days | THRESHOLD | LOCKED |
| CP-CLOSURE-26 | CP-CLOSURE-TRANSFER-SUPPRESS-MAX | Transfer Mode suppress maximum — max CLOSURE_INITIATED suppression during TRANSFER_IN_PROGRESS before Steward alert | TBD | 7–30 | days | WINDOW | CALIBRATION |
| CP-CLOSURE-BOND-HOLD-LONGSTOP | — | Bond-hold long-stop — maximum hold duration before write-off Protocol applies | 60 | 30–90 | days | WINDOW | LOCKED |

---

## APPENDIX A — Coupled State Machine View (representative exit)

| Phase | Relationship-side | Custody-side |
|---|---|---|
| Normal service | ACTIVE_ENTITLED | [with customer] |
| T+15, no recharge | RESERVATION_EXPIRED | [with customer] |
| Customer recharges by T+25 | ACTIVE_ENTITLED (reverted) | [with customer] |
| T+25, no response | CLOSURE_INITIATED | [recovery in progress] |
| Customer recharges before pickup | ACTIVE_ENTITLED (RECALL_CANCELLED) | [with customer] |
| CSP succeeds | CLOSURE_INITIATED | DEVICE_RECOVERED |
| All paths exhausted | CLOSURE_INITIATED | DEVICE_NOT_RECOVERED + trust signal |
| CSP/customer claim mismatch | CLOSURE_INITIATED | [dispute → adjudicated] |
| All five closures met | **CLOSURE_FINAL** | Terminal |

---

## APPENDIX B — Service-Instance Closure vs Person Memory

| Layer | What happens at CLOSURE_FINAL | Locus |
|---|---|---|
| **service_instance** | Closed. Terminal. | Closure OS |
| **customer_id** | Persists. Person outlives every service instance. | Customer Management OS |
| **Trust signals** | Persist at person level. Historical evidence, not enforcement. | Customer Management OS |
| **RS historical context** | Archived. Never auto-applied to new service_instance. | RS OS archive |
| **Quality/Continuity state** | Dissolved. Fresh start per new service_instance. (INV-EXIT-21) | — |
| **Live restorative obligations** | Carried as person-level liability until settled. (Doctrine #26) | Customer Management OS / Payment |
| **Archived service history** | Retrievable for audit/support/analytics. Never auto-applied. (Doctrine #20) | Respective OS archives |

**CLOSURE_FINAL closes the service_instance, not the person.** Device non-return is a factual trust signal, not permanent identity contamination. How much an old signal weighs in re-entry is a consumer-owned recency judgment (Re-entry OS), not Closure OS doctrine.

---

## APPENDIX C — Consumer Obligation Matrix *(v1.1: SQ Driver + Recovery OS added; v1.2: Recovery OS added to RECALL_CANCELLED)*

| Closure OS Event | Continuity OS | RS OS | Customer Mgmt OS | Payment OS | CSP Asset Custody | Asset Mgmt | SQ Driver | Recovery OS | Analytics |
|---|---|---|---|---|---|---|---|---|---|
| CLOSURE_INITIATED | MANDATORY (stop posture) | MANDATORY (reflect) | MANDATORY (memory) | — | — | — | MANDATORY (SUSPEND monitoring) | MANDATORY (suppress new cases per AMD-REC-04) | INFORMATIONAL |
| CLOSURE_FINAL | MANDATORY (close instance) | MANDATORY (reflect EXITED) | MANDATORY (carry-forward memory) | MANDATORY (refund confirm) | — | — | MANDATORY (HALT monitoring) | — | INFORMATIONAL |
| CUSTODY_STATE_CHANGED | — | — | — | — | EXPECTED | MANDATORY (terminal) | — | — | INFORMATIONAL |
| DEVICE_NON_RETURN_SIGNAL | — | — | MANDATORY (store as person-level history) | — | — | — | — | — | INFORMATIONAL |
| REFUND_TRIGGERED | — | — | — | MANDATORY (execute) | — | — | — | — | INFORMATIONAL |
| RECALL_CANCELLED | MANDATORY (restart clock) | — | — | — | MANDATORY (stop dispatch) | — | MANDATORY (RESUME monitoring) | MANDATORY (lift new-case suppression) | INFORMATIONAL |
| NETBOX_RETURNED/LOST | — | — | — | — | — | MANDATORY (receive) | — | — | INFORMATIONAL |

---

## APPENDIX D — V1 Implementation Gates

| Gate | Requirement | Owner |
|---|---|---|
| G-V1-01 | CSP Asset Custody OS integration — outcome event contract validated | CSP-side + Closure OS |
| G-V1-02 | Payment OS integration — REFUND_TRIGGERED event contract validated | Payment + Closure OS |
| G-V1-03 | Multi-channel communication infrastructure (SMS/WhatsApp survives app uninstall) | Engineering |
| G-V1-04 | Two bookend communication templates for all 10 exit reasons | Communications + Closure OS |
| G-V1-05 | Custody-side state machine implemented (5 states + mandatory attributes) | Engineering |
| G-V1-06 | Relationship-side state machine implemented (4 states + 5 closure conditions) | Engineering |
| G-V1-07 | Three reason taxonomies implemented (10 + 7 + 5 codes, mandatory, immutable post-emission) | Engineering |
| G-V1-08 | RECALL_CANCELLED event implemented (bounded reversibility — both Path 1 and Path 2) | Engineering |
| G-V1-09 | Dispute resolution sub-process with evidence hierarchy and CP-CLOSURE-20 SLA | Closure OS + Legal |
| G-V1-10 | Backward-remediation workstream for legacy limbo cases | Ops + Engineering |
| G-V1-11 | Restorative obligation carry mechanism (person-level, audit-trailed) | Engineering + Customer Management OS |
| G-V1-12 | Trust signal emission pipeline to Customer Management OS | Engineering |

---

*End of Customer Closure OS v3.0 — DRAFT*
*Closure OS finalizes custody. It does not judge departure. Silence, not exit itself, is the primary harm-prevention target.*
