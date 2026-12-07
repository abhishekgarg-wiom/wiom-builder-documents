# WIOM CUSTOMER SYSTEM
# CUSTOMER MANAGEMENT OS
## Version 2.1 — LOCKED

**Date:** July 1, 2026 *(v2.1 amendment; body dated June 15, 2026 for v2.0)*
**Consolidation author:** Adit Goel (consolidated from v1.0 + v1.1 + v1.2 + v1.3 rename pass)
**Locked versions consolidated:**
- v1.0 — May 20, 2026 (Satyam) — initial spec
- v1.1 — June 8, 2026 (Satyam, Gate A GO) — four-tier hierarchy + A10 event
- v1.2 — June 11, 2026 (Satyam, Phase 1D + Phase 2) — I-CM-IDN-01 + NO_UPI + Obligation Reactivation
- v1.3 — June 12, 2026 (rename-only) — Exit OS → Closure OS rename cascade
- **v2.1 — July 1, 2026 (Shail / PM) — SI-mint-at-identity (AMD-CM-19).** CM OS now **mints the `service_instance_id` at identity verification (OTP)** in a new `PROVISIONAL` state — previously B2I created it at `BOOKING_FINAL_INTENT_CAPTURED`. Adds provisional-SI mint authority, the purge-on-intent-timeout rule, the `SERVICE_INSTANCE_CREATED` / `SERVICE_INSTANCE_PURGED` events, invariants INV-CM-27–30, and the `CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN` parameter. B2I OS **adopts** the SI at `BOOKING_FINAL_INTENT_CAPTURED` (B2I OS v5.1, INV-B2I-14 amended).

**Category:** Semantic Integration OS — governs person-level identity, household truth, memory preservation, and dark-data governance at the `customer_id` level. Does NOT orchestrate actions.
**Identity:** CM OS remembers what Wiom observed and resolves who someone is at honest confidence — and is forbidden from manufacturing the rest.

**Purpose of this file:** Single self-contained document. All prior versions used "(Unchanged from vX.X)" shorthand. v2.0 contains the full text of every section. Use this file for all future reading, review, and build work.

---

## §1 — OBJECTIVE

Customer Management OS governs person-level identity truth, household context, cross-service memory, and dark-data governance. It is the system's answer to: "who is this person across all their service instances, past and present?"

It is an observable substrate — not a customer model, not a CRM, not a scoring engine, not a campaign platform. It stores what was observed, resolves identity at honest confidence, and serves memory at the moment of decision.

**One-line lock:** CM OS remembers and resolves. It does not score, rank, predict, or act.

**OS type:** Semantic Integration OS. Not Stock-Flow (no lifecycle), not Base-State (no quality/classification truth), not Integrity Steward (no custody). It is infrastructure that every service-instance OS reads from but none can replicate.

**Unique authority:** The ONLY OS that operates at `customer_id` level. Every other customer OS operates at `service_instance_id`. This is CM OS's architectural reason for existence.

**Architectural identity:** Person-level truth substrate that persists across service instances, exits, re-entries, and (future) cross-service expansion. Every other OS sees a slice of the customer's relationship through its governed entity; CM OS sees the person.

**Business outcome metric:** None. CM OS carries no outcome-keyed KRA — it does not optimize retention, recharge, NPS, LTV, or any downstream result. (CM-14)

**Governing OS integrity metric:** Identity integrity — resolution correctness audit: % of identity operations (creation, resolution, merge, correction) that meet CM-2 confidence requirements under audit review. Paired with: observable-substrate compliance rate (% of stored items that pass CM-4 traceability audit) and extraction-governance compliance rate (% of dark-data extraction rules that pass CM-12 Steward review).

**Kill test:** If after one cycle, ANY TWO of the following hold → CM OS is failing. Diagnose, not patch:
1. False-merge rate exceeds false-split rate (CM-2 conservative default inverted)
2. Non-traceable stored items detected (>10% of sampled items fail CM-4 source traceability)
3. Dark-data extraction producing non-observables (inference laundered as observables, CM-10 violation)
4. Consumers acting on disputed signals (CM-15 freeze-on-enforcement violated)
5. Value-ranking or scoring scalar found in CM OS data or emitted outputs (CM-4/CM-14 breach)
6. Identity resolution operating without confidence tiers (CM-2 degraded to binary)
7. Phone-change verification below HIGH-confidence bar after V1 hardening (CM-2/G4)

---

## §2 — SCOPE & BOUNDARY

### 2.1 What This OS Does

1. Creates and governs `customer_id` — the durable, person-level canonical identity (CM-1)
2. Resolves identity across phone changes, re-entry, and duplicate detection at honest confidence (CM-2)
3. Stores person-level observable history across five domains with mandatory metadata (§7)
4. Preserves carried-forward memory across exits and serves it at the moment of decision (CM-7)
5. Holds person-level obligation ledger for undischarged restorative obligations (CM-9)
6. Maintains known-household context from explicit system-recorded linkages (CM-5, CM-6)
7. Governs dark-data extraction pipeline — what can be extracted, what is prohibited (CM-10 through CM-13)
8. Supports identity corrections — merge reversal, trust-signal disputes, attribute fixes — as append-only revision events (CM-15)
9. Provides cross-service linking when second service launches (CM-1, F1)
10. Emits person-level truth to consumers (all service-instance OSes, personalization inputs, support tools) (CM-14)
11. *(v1.1)* Emits IDENTITY_RESOLUTION_COMPLETED (A10) per service_instance when identity is confirmed and ready for consumer use, within CP-CM-15 SLA (AMD-CM-16)
12. *(v1.2)* Orchestrates NO_UPI resolution protocol for payment-failure obligations through 4 phases: auto-detection/retry → ops escalation → alternative payout → write-off with audit trail (AMD-CM-17)
13. *(v1.2)* Detects and emits OBLIGATION_REACTIVATION_REQUIRED on CUSTOMER_REENTRY_INITIATED for all unresolved person-level obligations (AMD-CM-18)
14. *(v2.1 — AMD-CM-19)* **Mints the `service_instance_id` at identity verification (OTP)** in a `PROVISIONAL` state, for the customer's product (V1 = HOME_INTERNET) when the customer has no active SI of that product and no existing un-purged PROVISIONAL SI (reuse if one exists); emits `SERVICE_INSTANCE_CREATED`. Owns the PROVISIONAL SI until B2I OS adopts it at `BOOKING_FINAL_INTENT_CAPTURED`.
15. *(v2.1 — AMD-CM-19)* **Purges** a PROVISIONAL SI that is not adopted (no `BOOKING_FINAL_INTENT_CAPTURED`) before `CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN` elapses — the cooldown clock (re)starts on SI mint and on checkout-page load; emits `SERVICE_INSTANCE_PURGED`. `customer_id` persists; the SI re-mints on the next intent.

### 2.2 What This OS Does NOT Do

- Classify relationship-state (→ RS OS)
- Author quality truth (→ SQ Driver)
- Author recovery truth (→ Recovery OS)
- Author continuity state (→ Continuity OS)
- Finalize custody or process refunds (→ Closure OS / Payment OS)
- Decide customer treatment (nudges, outreach, suppression, priority)
- Optimize any outcome (retention, recharge, conversion, LTV)
- Score customers (health, trust, value, risk, engagement, propensity)
- Run campaigns or interventions (→ Retention OS, Communications layer)
- Govern pre-booking funnel (→ Marketing/Product function)
- Infer customer psychology, sentiment, propensity, or intent
- Compute blended person-level "customer health" across services (→ RS classifies per `service_instance`)
- Author a "payer" identity role (→ payment is observed event, CM-3)
- Infer household composition beyond known members (→ CM-6)
- Store semantic embeddings, customer vectors, or behavioral models (→ CM-4; deferred v2 prohibition)

### 2.3 Boundary Model

**Left boundary (pre-booking):**

| Stage | CM OS role |
|---|---|
| Pre-sign-up (ad → app download) | No awareness |
| Sign-up (phone + OTP) | CREATES `customer_id`, STORES person-level identity, **MINTS PROVISIONAL `service_instance_id`** for the customer's product *(v2.1 — AMD-CM-19; if no active SI and no existing un-purged PROVISIONAL SI of that product)* |
| Pre-booking (serviceability, plan views) | KNOWS (passive observation), does NOT GOVERN |
| Booking fee paid (`BOOKING_FINAL_INTENT_CAPTURED`) | B2I OS GOVERNS — **ADOPTS** the PROVISIONAL `service_instance_id` minted by CM OS at OTP *(v2.1 — AMD-CM-19; B2I OS no longer creates it, per B2I OS v5.1 INV-B2I-14)* |

**Right boundary (exit and beyond):**

| Stage | CM OS role |
|---|---|
| Active service | Provides person-level context to all service-instance OSes |
| Exit | Preserves person-level history (`customer_id` survives; `service_instance_id` archived) |
| Post-exit | The ONLY system that knows this person existed |
| Re-entry | Provides prior history to new B2I flow (new `service_instance_id`, same `customer_id`) |

**Cross-service boundary (multi-service future):**

CM OS sees all `service_instance_ids` linked to one `customer_id`. Each service-instance OS governs independently. RS OS classifies per `service_instance`. CM OS carries cross-service context (not cross-service verdict — CM-4 prohibits blended synthesis).

### 2.4 Boundary Invariants

- `customer_id` is person-level, never household-keyed, never role-keyed (CM-1)
- Identity resolution is probabilistic with explicit confidence; false split preferred over false merge (CM-2)
- Every stored item traces to a source event with five metadata fields (CM-4, §7)
- Household is known-only — never inferred from behavioral correlation (CM-5, CM-6)
- Dark-data extraction produces observables only; prohibition is at the extraction layer (CM-10)
- CM OS has no action surface — no campaigns, workflows, treatments, or contact-prioritization (CM-14)

---

## §3 — CONSTITUTION / DOCTRINE

### 3.1 The 15 Constitutional Doctrines

Full text locked in companion CM OS Scoping Questionnaire Answers v1.1 (LOCKED, May 2026). Constitution Steward enforces.

**Three load-bearing doctrines:**

| # | Doctrine | Protects |
|---|---|---|
| **CM-4** | Observable-Substrate-Not-Customer-Model | The anti-corruption center — CM OS never holds, computes, or emits a latent customer model |
| **CM-2** | Confidence-Bearing Resolution | The identity integrity substrate — probabilistic, harm-weighted, false-split-preferred |
| **CM-1** | Person-Is-Canonical-Identity | The definitional anchor — `customer_id` = one human being, durable across all events |

**Doctrine categories (15 total):**

| Category | Doctrines | Count |
|---|---|---|
| Identity foundations | CM-1, CM-2, CM-3 | 3 |
| Household governance | CM-5, CM-6 | 2 |
| Memory preservation | CM-7, CM-8, CM-9 | 3 |
| Dark-data governance | CM-10, CM-11, CM-12, CM-13 | 4 |
| Anti-corruption | CM-4, CM-14 | 2 |
| Corrections & integrity | CM-15 | 1 |

### 3.2 Doctrine Reference Table

| Doctrine | Name | One-line |
|---|---|---|
| CM-1 | Person-Is-Canonical-Identity | `customer_id` = one person, durable, minted at OTP sign-up, survives everything |
| CM-2 | Confidence-Bearing Resolution | Two confidence types (resolution + attribution), harm-weighted thresholds, false-split preferred |
| CM-3 | Payer-Is-Observed-Event-Not-Authored-Role | Payment stored as observed event, never as authored "payer" role |
| CM-4 | Observable-Substrate-Not-Customer-Model | No latent models, scores, propensities, or inferred customer states — ever |
| CM-5 | Household-Is-Contextual-Not-Entity | Household from explicit linkages only, never a first-class entity with its own ID |
| CM-6 | Known-Household-Only | Only persons with a `customer_id` linked to the `service_instance`; never infer actual household |
| CM-7 | Carried-Forward Memory Is Runtime-Queryable | Memory served at the moment of decision in typed classes, not as analytics exhaust |
| CM-8 | Memory Retained, Application Consumer-Weighted | Retain indefinitely; recency-weighting is consumer-owned. Lifecycle-class pruning for never-booked |
| CM-9 | Person-Level Obligation Ledger | Undischarged obligations → person-level liability, no extinguishing long-stop |
| CM-10 | Extraction Produces Observables; Prohibition Is At Source | Observable + operationally relevant only; inference prohibited at extraction, not just consumption |
| CM-11 | Sensitive-Category Exclusion | Political, religious, caste, health, sexual-orientation — absolute exclusion even verbatim |
| CM-12 | Extraction Governance: Default Exclusion, Steward-Gated | Constitution Steward validates extraction mechanics AND operational-relevance claim |
| CM-13 | Extracted Observable Is Context, Never Trigger | Context only, never standalone trigger; carries `extraction_confidence` + `extraction_method` |
| CM-14 | Truth Substrate, Not an Engine | No action surface; consumers read CM OS for personalization; CM OS is not the engine |
| CM-15 | Corrections Are Append-Only Revision Events | Never silent overwrite; disputed signals frozen on enforcement, not visibility |

---

## §4 — GOVERNED ENTITY

### 4.1 Primary Entity: `customer_id`

`customer_id` is the canonical identity of a Person — one human being. It is:
- **Durable** — survives phone-number change, household change, exit, re-entry, cross-service expansion
- **Minted once** — at OTP-authenticated app sign-up, before and independent of any booking
- **Person-level** — never household-keyed, never role-keyed (CM-1)
- **Valid with zero service instances** — a person who signed up and has not yet booked is a real entity

**Four-tier entity hierarchy context (AMD-EH — v1.1):**

CM OS sits **above** the four-tier operational hierarchy. The four-tier hierarchy (customer_id → service_instance_id → connection_id → netbox_id) is anchored to `customer_id`, which CM OS owns.

```
customer_id (CM OS owns — person-level, permanent)
  └── service_instance_id (contract — each service-instance OS governs)
        └── connection_id (physical delivery — SQ Driver PRIMARY monitoring target)
              └── netbox_id (hardware — Closure OS / Asset Management custody target)
```

**CM OS role per tier:**

| Identifier | Owner | CM OS relationship |
|---|---|---|
| **customer_id** | **CM OS** | **Mints, governs, resolves, preserves across all events** |
| service_instance_id | **CM OS mints (PROVISIONAL, at OTP — AMD-CM-19); B2I OS adopts at `BOOKING_FINAL_INTENT_CAPTURED`; per-OS governs thereafter** | CM OS mints and owns the PROVISIONAL SI, links it to customer_id, and hands ownership to B2I on adoption; stores per-instance history |
| connection_id | SQ Driver / Architecture | Context for identity reconciliation (§4.6 — simultaneous phone+device change) |
| netbox_id | Closure OS / Asset Management | Custody context; not directly managed by CM OS |

**product_id (AMD-EH-05):** V1 = HOME_INTERNET. Carried on service_instance_id from mint. CM OS stores the link between customer_id and service_instance_id; product_id is readable from that linkage. *(v2.1 — AMD-CM-19)* CM OS now stamps `product_id` at PROVISIONAL mint (V1 = HOME_INTERNET auto; V2+ = customer product selection precedes mint); `product_id` remains immutable on the SI thereafter.

**SI lifecycle boundary *(v2.1 — AMD-CM-19)*:** the `service_instance_id` now has a pre-booking phase owned by CM OS. States: **`PROVISIONAL`** (CM OS — minted at OTP; carries customer_id + product_id + created_at; not yet booked) → **adopted by B2I OS at `BOOKING_FINAL_INTENT_CAPTURED`** (enters B2I S0/S1) → B2I lifecycle → Continuity post-install. A PROVISIONAL SI is **purged** (voided) by CM OS if it is not adopted before `CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN` elapses (clock resets on mint and on checkout-page load). A PROVISIONAL SI **never counts as an "active service"** — the login active-service check ignores it and still routes the customer into the booking funnel.

### 4.2 Linked Entities

| Entity | Relationship | Cardinality |
|---|---|---|
| `service_instance_id` | One `customer_id` → many `service_instance_ids` | 1:N (includes historical/archived) |
| Phone number | External signal mapped to `customer_id` | N:1 (only one active binding per `customer_id` at a time) |
| Associated persons | Persons with `customer_id`s linked via invitation-acceptance | N:M (per `service_instance`) |
| Obligation ledger entries | Undischarged restorative obligations | 1:N (person-level) |

### 4.3 Household Context (not an entity)

Household = the set of persons sharing one `service_instance`. CM OS splits:
- **Known household:** persons with a `customer_id` linked to the `service_instance` (creating person + associated persons who accepted invitations). CM OS records this.
- **Actual household:** everyone using the WiFi. Mostly non-app, invisible to CM OS. CM OS does NOT model, estimate, or infer this. Honest Unknown, not a gap to fill.

Through any household event — split, merge, member departure — CM OS preserves person continuity (`customer_id`), never household continuity. (CM-5, CM-6)

### 4.4 `customer_id` Lifecycle Classes

| Class | Definition | Prune-eligible? |
|---|---|---|
| **Never-booked** | Signed up, zero `service_instance_ids` ever | Yes — soft-retention, prunable after dormancy window (CM-8) |
| **Active** | At least one live `service_instance_id` | No |
| **Exited-with-memory** | All `service_instance_ids` archived, person-level memory retained | No — audit-bound |
| **Carried-obligations** | Undischarged restorative obligations | Never pruned without legal process (CM-9) |
| **Returned** | Previously exited, now active again (same `customer_id`, new `service_instance_id`) | No |

### 4.5 Identity Resolution Model

Two distinct confidence types, never conflated:

| Confidence type | Measures | Values |
|---|---|---|
| **Resolution confidence** | Do these signals resolve to the same `customer_id`? | LOW / MEDIUM / HIGH |
| **Attribution confidence** | Did this specific event originate from the canonical Person? | LOW / MEDIUM / HIGH |

**Harm-weighted thresholds:**

| Operation | Minimum confidence required |
|---|---|
| Benign recognition ("welcome back") | MEDIUM resolution |
| Apply negative trust signal | HIGH resolution + HIGH attribution |
| Identity merge | HIGH resolution |
| Multi-service restriction | HIGH resolution + HIGH attribution |
| Store as person-level observable | MEDIUM attribution (LOW stored with flag) |

**Signal strength hierarchy:**

| Signal | Strength | Notes |
|---|---|---|
| Phone + OTP | Strong | Actively re-verified possession; weakness is churn, not evidence |
| Device fingerprint | Medium | Passive, device-bound |
| Advertising ID | Weak | Passive, resettable, shared-device-blind; never a primary resolution key |
| Internal corroboration | Amplifier | Prior OTP-verified sessions, prior `service_instance` linkage |

**Conservative default:** false split (mint new) over false merge (collapse). False split is reversible at the record level; false merge contaminates identity integrity across the system. (CM-2)

### 4.6 Recognized Scenario: Simultaneous Phone + Device Change

Common in Wiom's segment (new phone + new SIM). All external signals change at once. Resolution cannot auto-match → default is false split (CM-2). The surviving anchor is the **connection/netbox** — the person changed phone and SIM but their home connection did not move. Designed path: **connection-anchored reconciliation** ("I am the customer of the Wiom connection at this address/netbox"), executed as a CM-15 merge (append-only, audited, HIGH-confidence verification). Applies to continuing customers with live connections only; simultaneous change at re-entry has no live anchor and remains false-split + manual.

---

## §5 — STATES & TRANSITIONS

CM OS does not have operational states in the traditional OS sense (it is Semantic Integration, not Stock-Flow). Its "states" are identity lifecycle states and identity operations.

### 5.1 `customer_id` Lifecycle State Machine

| State | Entry trigger | Exit trigger |
|---|---|---|
| **CREATED** | OTP-authenticated app sign-up | First `service_instance` linked (→ ACTIVE) or dormancy window (→ DORMANT) |
| **ACTIVE** | `service_instance` linked (INSTALL_COMPLETED) | All `service_instance_ids` archived (→ EXITED_WITH_MEMORY) |
| **EXITED_WITH_MEMORY** | Closure OS CLOSURE_FINAL on last `service_instance` | New `service_instance` linked (→ ACTIVE/RETURNED) |
| **RETURNED** | Re-entry with same `customer_id`, new `service_instance` | All `service_instance_ids` archived again (→ EXITED_WITH_MEMORY) |
| **DORMANT** | Never-booked, exceeded dormancy window (CM-8) | Booking (→ ACTIVE) or pruning |

### 5.2 Identity Operations (not states — discrete events)

| Operation | Trigger | Confidence requirement | Doctrine |
|---|---|---|---|
| `customer_id` creation | OTP sign-up | N/A (first identity event) | CM-1 |
| Phone re-bind | Customer-initiated + HIGH verification | HIGH resolution | CM-2 |
| Identity merge | Strong evidence of same person, two `customer_id`s | HIGH resolution | CM-2, CM-15 |
| Merge reversal | Wrong merge detected | Manual, audited | CM-15 |
| Trust-signal dispute | Customer or support flags signal | Freeze on enforcement | CM-15 |
| Attribute correction | Factual error identified | Append-only revision | CM-15 |
| Legal deletion | Right-to-be-forgotten, court order | Steward-reviewed | CM-15 |
| Connection-anchored reconciliation | Simultaneous phone + device change | HIGH verification via netbox | CM-2, CM-15, §4.6 |
| **PROVISIONAL SI mint** *(v2.1)* | OTP verified + customer has no active SI and no existing PROVISIONAL SI for the product | HIGH resolution (identity confirmed at OTP) | CM-1, AMD-CM-19 |
| **PROVISIONAL SI purge** *(v2.1)* | Not adopted (no `BOOKING_FINAL_INTENT_CAPTURED`) before `CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN` (clock resets on mint + checkout-load) | Deterministic timeout | AMD-CM-19 |
| **SI adoption handoff** *(v2.1)* | `BOOKING_FINAL_INTENT_CAPTURED` received for a PROVISIONAL SI | N/A (ownership transfer to B2I OS) | AMD-CM-19 |

### 5.3 Stale-Binding Release (phone number lifecycle)

When a phone number is re-bound to a `customer_id`, the prior number's binding is released and marked stale. A freed number must never auto-resolve to its former `customer_id` — telecom reassigns freed numbers. Re-appearance on a stale-released number is a fresh resolution event under normal CM-2 confidence rules. (CM-2 Stale-Binding-Release Sub-Clause)

---

## §6 — FACTS, SIGNALS & DECISION INPUTS

### 6.1 Evidence Sources

| Source | What CM OS receives | Use |
|---|---|---|
| App registration | Sign-up event, OTP-verified phone, device info | `customer_id` creation (CM-1) |
| B2I OS | INSTALL_COMPLETED, BOOKING_DROPPED, CLOSURE_HANDOFF, ~~W1 WORK_ORDER_CANCELLED~~ *(⚠️ DEPRECATED Jul 1 2026 — AMD-CM-19; retained for historical reference)* | `service_instance` linking, booking outcome; **INSTALL_COMPLETED triggers A10 emission within CP-CM-15**; BOOKING_DROPPED now also covers former work-order-cancellation scenarios (post-adoption) via its extended reason_structured enum — record cancellation in person history, no obligation transfer where activation never occurred |
| **CM OS self** | **SERVICE_INSTANCE_CREATED, SERVICE_INSTANCE_PURGED** *(v2.1 — AMD-CM-19)* | CM OS is the emitter of both — self-consumed for internal PROVISIONAL-SI lifecycle tracking (mint at OTP, purge on intent timeout per CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN); see §8.2 |
| Recovery OS | RECOVERY_CASE_STATE_CHANGED (case closures, Recovery Debt per `service_instance`), **A16 CASE_SLA_BREACHED**, **P6 RECOVERY_CASE_HOLD_FLAG** | Person-level aggregation, obligation ledger; A16 — trigger COMPENSATION_TRIGGERED immediately (automatic, no agent gate; CP-REC-SLA-T1 through T5); create `obligation_ledger` entry with `amount` computed per tier *(G9, closed Jul 1 2026)*: T1/T2 = `CP-REC-SLA-CREDIT-AMOUNT` flat credit; T3/T4 = `CP-REC-SLA-CREDIT-AMOUNT` + pro-rata (daily_rate × affected-days, capped at pro-rata for the billing period — same methodology as D-P05); T5 = full D-P05 rate card, does not use `CP-REC-SLA-CREDIT-AMOUNT`. `CP-REC-SLA-CREDIT-AMOUNT` value itself is TBD (Recovery OS §19, CALIBRATION) — pending product pricing decision; P6 — suppress routine comms on held case; do not send non-urgent comms while hold active (AMD-ESR-03) |
| Continuity OS | PAYER_ANOMALY_DETECTED, CONTINUITY_STATE_CHANGED, **A7 TRIAL_WINDOW_EXPIRED_WITHOUT_RECHARGE**, **P7 ACTIVATION_WATCHDOG_ALERT** | Payment observation (CM-3), continuity context; A7 — record trial non-conversion in person history; flag TRIAL_NON_CONVERTED for win-back eligibility tracking; P7 — send customer comms: payment received, activation delayed |
| Relationship-State OS | RELATIONSHIP_STATE_CHANGED, REASON_CLASSIFICATION_EMITTED | Person-level classification history (stored, not acted on) |
| Closure OS | CLOSURE_FINAL (carried-forward bundle), DEVICE_NON_RETURN_SIGNAL, **CLOSURE_INITIATED**, **REFUND_TRIGGERED** | Memory preservation, trust signal storage; CLOSURE_INITIATED — log closure initiation, set closure tracking state; REFUND_TRIGGERED — log refund against correct obligation class in ledger (obligation type governs path; ESR B6 rule) |
| CL OS | **A1 CONNECTION_CHANGED** | Update SI↔connection mapping in person records (MANDATORY — entity hierarchy integrity per AMD-EH; new connection_id must be linked to correct customer_id) |
| ARR OS | **A5 CASE_VACATED_BY_SERVICE_TRANSFER** | Exclude vacated case from ARR performance metrics; SERVICE_TRANSFER vacate ≠ churn signal — must not be recorded as negative relationship evidence |
| Payment OS | **REFUND_FAILED** (failure_reason in NO_UPI set — triggers D-P06 protocol; AMD-CM-17), **A3 OBLIGATION_SETTLEMENT_STATUS_UPDATED**, **A11b DUPLICATE_PAYMENT_CONFIRMED**, **P2 REFUND_EXECUTED** | REFUND_FAILED — D-P06 protocol initiation; log as NO_UPI_PENDING; A3 — update obligation ledger (close if COMPLETED, escalate if FAILED); A11b — notify customer: duplicate confirmed, refund processing; P2 — mark obligation RESOLVED in ledger |
| Support / Customer Interaction Log | Structured observations, verbatim statements, explicit preferences | Dark-data extraction input (CM-10 through CM-13) |
| Customer (via app) | Explicit preference updates, pause declarations, data access requests | Authoritative explicit signals (overwrite inferred) |
| Any identity resolution event | Phone re-bind, merge, connection-anchored reconciliation | Triggers re-evaluation + A10 re-emission if confidence upgrades |
| **OTP verification + person history check** | **Re-entry detection** | ***(v1.2 — AMD-CM-18; trigger corrected v2.1 — AMD-CM-19)* CM OS detects re-entry internally at OTP verification (the same identity-resolution moment where CM OS mints a PROVISIONAL service_instance for any customer, per AMD-CM-19): CM OS checks customer_id lifecycle state. If EXITED_WITH_MEMORY → re-entry confirmed. CM OS then emits CUSTOMER_REENTRY_INITIATED (A8) AND simultaneously triggers obligation ledger scan. [Q3 RESOLVED Jun 15 2026: CUSTOMER_REENTRY_INITIATED is emitted BY CM OS (§8.2, ESR A8, B2I OS §6.1 all confirm CM OS = emitter). v1.2 authoring error listed it as a B2I OS input — corrected here.] [Jul 1 2026 — AMD-CM-19: trigger moved from INSTALL_COMPLETED to OTP verification. The INSTALL_COMPLETED trigger predated PROVISIONAL-SI minting and was never internally coherent — A8's own consumer obligations (B2I OS surfacing obligations and applying returning-customer framing "in the new SI setup context" / "in all communications", INV-B2I-22/23) require B2I to know it's a re-entry case from the start of booking, not after install completes. Detecting re-entry at OTP — the same moment CM OS mints the PROVISIONAL SI — resolves this and lets B2I apply re-entry treatment through the entire booking journey.]** |

### 6.2 Prohibited Inputs

- Sentiment, emotional state, or psychological inference from any source (CM-10, CM-11)
- Propensity, prediction, or likelihood scores from any source (CM-4)
- Customer-value, LTV, or revenue-potential computations (CM-4, CM-14)
- Inferred household composition (CM-6)
- Sensitive-category signals even if stated verbatim (CM-11)
- Advertising ID as primary resolution key (CM-2 Signal-Strength Sub-Clause)

---

## §7 — PERSONALIZATION / MEMORY SUBSTRATE CONTRACT

### 7.1 Five History Domains

| Domain | CM OS role | Examples |
|---|---|---|
| **Identity** | Creates and governs | `customer_id`, phone binding, name, address, sign-up context |
| **Preference** | Maintains (explicit > inferred) | Channel preference, language, communication timing |
| **Behavioral** | Aggregates cross-OS patterns | Pre-booking behavior, recharge patterns (as observed events, CM-3) |
| **Confidence & Freshness Metadata** | Maintains (renamed from "Reliability") | Resolution confidence, attribution confidence, freshness per attribute |
| **Recovery/Trust** | Stores person-level signals | Trust signals from Closure OS, Recovery Debt history, exit reasons |

### 7.2 Mandatory Metadata Per Attribute

Every stored item carries five metadata fields. No item may be stored without all five.

| Field | Purpose |
|---|---|
| **value** | The attribute value |
| **source** | Which OS/system authored this (traceability) |
| **timestamp** | When captured |
| **confidence** | Resolution and/or attribution confidence (LOW/MEDIUM/HIGH) |
| **explicit_or_inferred** | Whether this came from explicit customer signal or governed extraction |

Explicit always overwrites inferred. Source is verifiable — any audit can trace to the originating event.

### 7.3 Memory Classes and Serving Discipline

| Class | Stored where | Served how | Use case |
|---|---|---|---|
| **Carried-forward** | Person-level (`customer_id`) | Runtime-queryable at decision moment | Re-entry, booking, support |
| **Live obligation** | Person-level obligation ledger | Runtime, always visible | Undischarged restorative obligations |
| **Archived** | Per `service_instance_id` | Retrieved ONLY by explicit query, never auto-surfaced | Historical review, audit |
| **Historical** | Person-level (long-term) | Recency-weighted by consumer, never auto-applied | Cross-instance context |

**Serving discipline (CM-7):**
- Carried-forward memory is served at the moment of decision — not as batch analytics exhaust
- Archived memory retrieved only by explicit query — never passively surfaced into operational flows
- Memory classes are distinct and labeled — never served as undifferentiated "memory"
- Live obligation is always visible — dormancy never hides or reduces the liability

### 7.4 Write Authority

| Who can write | What they can write | CM OS role |
|---|---|---|
| Each OS | Their own domain facts (SQ writes quality history, Recovery writes Recovery Debt, etc.) | Receives and stores |
| Support | Structured observations (pause declarations, exit requests, verbatim statements) | Receives and stores |
| Customer directly | Explicit preferences (channel, language, timing) | Receives; explicit always overwrites inferred |
| CM OS itself | Identity facts (`customer_id`, household linkage, phone binding, cross-service links) | Self-authored |
| Dark-data extraction pipeline | Governed observables only (CM-10 through CM-13) | Receives and stores with extraction metadata |
| **Nobody** | Synthesized scores, predicted states, inferred psychology, latent models | **Prohibited** (CM-4) |

---

## §8 — INTERFACE CONTRACT

### 8.1 Reads-From

Per §6.1. All evidence flows one-directional: source OS → CM OS. CM OS never writes to source OS domain truth.

### 8.2 Writes-To (Semantic Event Contracts)

**CUSTOMER_CREATED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `customer_id` (person-level) |
| Partition key | `customer_id` |
| Semantic guarantee | A new person-level identity has been minted. OTP-verified. Pre-booking — no `service_instance` required. |
| Idempotency key | `customer_id` (one per person, ever) |
| Schema version | 1.0 |
| Required payload | `customer_id`, phone_number_hash, sign_up_source, created_at, resolution_confidence: HIGH |
| Consumers | All systems that reference `customer_id`, Analytics |

**SERVICE_INSTANCE_CREATED** *(v2.1 — AMD-CM-19)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `service_instance` |
| Partition key | `service_instance_id` |
| Semantic guarantee | A `PROVISIONAL` service_instance has been minted at identity verification (OTP) for the customer's product. It exists **pre-booking**, is **not** an active service, and does not count in the active-service check. B2I OS will **adopt** it at `BOOKING_FINAL_INTENT_CAPTURED`. Replaces B2I creating the SI at `BOOKING_FINAL_INTENT_CAPTURED` (INV-B2I-14 amended, B2I OS v5.1). |
| Idempotency key | `service_instance_id` — one PROVISIONAL mint per `(customer_id, product_id)`; an existing un-purged PROVISIONAL SI is reused, not re-minted |
| Schema version | 1.0 |
| Required payload | `service_instance_id`, `customer_id`, `product_id` (= HOME_INTERNET in V1), `status` (= PROVISIONAL), `created_at` |
| Consumers | B2I OS (MANDATORY — track the SI; adopt at `BOOKING_FINAL_INTENT_CAPTURED`), Booking funnel (MANDATORY — attach booking details to this SI), Continuity OS (INFORMATIONAL), Analytics |

**SERVICE_INSTANCE_PURGED** *(v2.1 — AMD-CM-19)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `service_instance` |
| Partition key | `service_instance_id` |
| Semantic guarantee | A `PROVISIONAL` service_instance has been purged (voided) because it was not adopted (no `BOOKING_FINAL_INTENT_CAPTURED`) before `CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN` elapsed (clock resets on mint and on checkout-page load). The `customer_id` persists; a new PROVISIONAL SI may be minted on the next intent. Only valid for a never-adopted PROVISIONAL SI. |
| Idempotency key | `service_instance_id` + `purged_at` |
| Schema version | 1.0 |
| Required payload | `service_instance_id`, `customer_id`, `product_id`, `purge_reason` (= INTENT_TIMEOUT), `purged_at` |
| Consumers | B2I OS (MANDATORY — drop any tracked provisional state; no adoption), Booking funnel (MANDATORY — abort/reset the funnel), Analytics |

**IDENTITY_RESOLVED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `customer_id` (person-level) |
| Partition key | `customer_id` |
| Semantic guarantee | An identity resolution operation occurred — phone re-bind, merge, re-entry recognition, connection-anchored reconciliation. Carries resolution type, confidence, and method. |
| Idempotency key | `customer_id` + resolution_type + resolved_at |
| Schema version | 1.0 |
| Required payload | `customer_id`, resolution_type (PHONE_REBIND / MERGE / REENTRY_RECOGNITION / CONNECTION_RECONCILIATION), resolution_confidence (HIGH/MEDIUM/LOW), resolution_method, resolved_at |
| Additional on MERGE | source_customer_ids, target_customer_id, merge_evidence |
| Consumers | All systems that reference `customer_id`, Audit |

**IDENTITY_RESOLUTION_COMPLETED (A10)** *(v1.1 — AMD-CM-16)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance (person identity confirmed for a specific SI) |
| Partition key | service_instance_id |
| Semantic guarantee | CM OS has confirmed the customer_id linking for this service_instance_id and the identity is ready for consumption by other OSes. This is the service-instance-scoped "ready" signal. Different from IDENTITY_RESOLVED (which tracks what operation happened at person level). IDENTITY_RESOLUTION_COMPLETED says "downstream OSes: identity for this SI is confirmed and ready." |
| Idempotency key | service_instance_id + resolved_at (re-emitted if confidence upgrades) |
| Schema version | 1.0 |
| Required payload | service_instance_id, customer_id, resolution_confidence (HIGH/MEDIUM/LOW), resolution_basis (FRESH_OTP / REENTRY_RECOGNITION / CONNECTION_RECONCILIATION / MIGRATION_BACKFILL), person_memory_available (boolean — whether prior history exists for this customer_id), is_first_instance (boolean — first SI ever for this customer_id), resolved_at |
| Trigger | INSTALL_COMPLETED from B2I OS; OR identity upgrade on an active service_instance (phone re-bind, merge, reconciliation) |
| SLA per consumer (AMD-CM-16) | B2I OS: 5 min (CP-CM-22); Continuity OS: 30 min (CP-CM-25); Closure OS: 15 min (CP-CM-23); Recovery OS: 30 min (CP-CM-24); ARR OS: 60 min (CP-CM-26); RS OS: 120 min (CP-CM-27). Governing SLA = 5 min (tightest consumer = B2I OS). CM OS MUST emit within CP-CM-15 of INSTALL_COMPLETED or identity resolution event. [Jun 15 2026: SLA values corrected to match SPR canonical params and I-CM-IDN-01 below — earlier draft had wrong values for Continuity/Recovery/ARR/Closure/RS.] |
| Consumer obligation | Each consumer may proceed without A10 after their stated SLA expires — they use last-known or default identity context. CM OS's obligation ends at emission; consumer timeout behavior is consumer-owned. |
| Consumers | B2I OS (MANDATORY — confirms identity ready for activation flow), Continuity OS (MANDATORY — start posture), SQ Driver (MANDATORY — register monitoring target), Recovery OS (EXPECTED — case context), ARR OS (EXPECTED — case context), Closure OS (EXPECTED — custody context), RS OS (EXPECTED — classification context), CM OS (INFORMATIONAL — cross-service linking), Analytics |

**I-CM-IDN-01 — Interface Contract: CM OS → Consumer OSes via A10** *(v1.2 — 1D.4 / Class 9 G-IDN-02)*

This is the formal interface definition for IDENTITY_RESOLUTION_COMPLETED (A10) as consumed by each OS. This definition supplements the A10 event contract above with consumer-specific obligations and failure handling.

| Consumer | Interface obligation on A10 receipt | SLA |
|---|---|---|
| **SQ Driver** | Update monitoring target. For DEVICE_REPLACEMENT cases only: update netbox_id mapping. Note: A10 from non-DEVICE_REPLACEMENT identity resolution (phone re-bind, merge) does NOT require SQ Driver to take action — monitoring target is connection_id / netbox_id, not customer identity. | < 5 min (CP-CM-21) |
| **B2I OS** | Update contact channel for the service_instance. If an install-attempt is in progress: pause the escalation clock pending contact channel update. Notify TAS (tech activation system) of updated identity context. | < 5 min (CP-CM-22) |
| **Closure OS** | Re-send any pending bookend communications to the newly-confirmed contact channel. Note: reversibility window is time-bounded — Closure OS must prioritize contact channel update. | < 15 min (CP-CM-23) |
| **Recovery OS** | Update contact channel for active recovery cases on this service_instance. | < 30 min (CP-CM-24) |
| **Continuity OS** | Update contact channel for active posture communications. | < 30 min (CP-CM-25) |
| **ARR OS** | Update contact channel for active RESOLVING case communications. | < 1 hour (CP-CM-26) |
| **RS OS** | Note identity change in evidence record for this SI. Does not trigger reclassification. | < 2 hours (CP-CM-27) |

**Failure to deliver within SLA:**
- CM OS escalates to ops escalation path
- Consuming OS holds state pending updated identity — it does NOT proceed with stale identity for customer-facing actions after its stated SLA window

**IDENTITY_CORRECTED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `customer_id` (person-level) |
| Partition key | `customer_id` |
| Semantic guarantee | A prior identity operation has been corrected — merge reversal, trust-signal correction, attribute fix. Original preserved in audit trail. |
| Idempotency key | `customer_id` + correction_type + corrected_at |
| Schema version | 1.0 |
| Required payload | `customer_id`, correction_type (MERGE_REVERSAL / TRUST_SIGNAL_CORRECTION / ATTRIBUTE_FIX), original_event_reference, correction_reason, corrected_at, corrected_by |
| Consumer obligation | Operational consumers (Closure OS, Re-entry, RS OS) MUST apply correction; historical/analytics stores append without destructive rollback (CM-15) |
| Consumers | Per consumer-class obligation rules (CM-15) |

**PERSON_MEMORY_AVAILABLE**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `customer_id` (person-level) |
| Partition key | `customer_id` |
| Semantic guarantee | Person-level memory has been updated — carried-forward bundle received from Closure OS, obligation status changed, new trust signal stored. Memory is runtime-queryable. |
| Idempotency key | `customer_id` + memory_class + updated_at |
| Schema version | 1.0 |
| Required payload | `customer_id`, memory_class (CARRIED_FORWARD / OBLIGATION / TRUST_SIGNAL), update_trigger, updated_at |
| Consumers | RS OS (MANDATORY — initial classification context), User Agent / Projection Service (MANDATORY — load person memory for projection and context-surfacing), Support tools (INFORMATIONAL — display history) |
| Amendment note | B2I OS removed per A1 ruling (Satyam, Jun 11 2026) — B2I consumes CUSTOMER_REENTRY_INITIATED (A8) for re-entry recognition; A8 supersedes PERSON_MEMORY_AVAILABLE for B2I. User Agent / Projection Service added per A1. (ESR §2 Event 32 A1 amendment) |

**HOUSEHOLD_LINKAGE_CHANGED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `service_instance_id` |
| Partition key | `service_instance_id` |
| Semantic guarantee | Known household composition changed — associated person added/removed, creating-person changed. |
| Idempotency key | `service_instance_id` + `customer_id` + linkage_type + changed_at |
| Schema version | 1.0 |
| Required payload | `service_instance_id`, `customer_id`, linkage_type (ASSOCIATED_ADDED / ASSOCIATED_REMOVED / CREATING_PERSON_TRANSFER), changed_at |
| Consumers | RS OS (household context), Support tools, Analytics |

**ADDRESS_CHANGE_DECLARED (A6)** *(Phase 1A — Step 6 audit Jun 16 2026)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `service_instance_id` |
| Partition key | `service_instance_id` |
| Semantic guarantee | Customer's address has changed and been recorded. Context signal only — no mandatory state-machine action required from this event alone. CM OS emits when an address change is verified (customer-initiated or B2I-verified). |
| Idempotency key | `service_instance_id` + new_address + declared_at |
| Schema version | 1.0 |
| Required payload | `customer_id`, `service_instance_id`, old_address, new_address, change_type (RELOCATION \| CORRECTION), declared_at, verification_status (PENDING \| VERIFIED) |
| Consumers | All OSes (INFORMATIONAL — context signal; no mandatory state-machine action on this event alone) |

**SERVICE_TRANSFER_REQUESTED (A4)** *(Phase 1A — Step 6 audit Jun 16 2026)*

| Field | Value |
|---|---|
| Event class | REQUEST |
| Entity scope | `service_instance_id` |
| Partition key | `service_instance_id` |
| Semantic guarantee | A verified customer relocation request has been lodged. CM OS emits this to initiate the service transfer flow. CLOSURE_INITIATED MUST NOT fire on this `service_instance_id` while TRANSFER_IN_PROGRESS flag is set. CM OS is both emitter and self-consumer — emission atomically sets TRANSFER_IN_PROGRESS flag in CM OS internal state. |
| Idempotency key | `service_instance_id` + new_address + requested_at |
| Schema version | 1.0 |
| Required payload | `customer_id`, `service_instance_id`, old_address, new_address, old_zone_id, new_zone_id, transfer_reason (CUSTOMER_RELOCATION \| PROPERTY_CHANGE), requested_at, target_transfer_date |
| Consumers | CM OS self (MANDATORY — set TRANSFER_IN_PROGRESS flag; CLOSURE_INITIATED must not fire while flag is active), B2I OS (MANDATORY — initiate new booking at new_address), Continuity OS (MANDATORY — suppress RESERVATION_WINDOW_OPENED while TRANSFER_IN_PROGRESS flag is set), Recovery OS (MANDATORY — apply transfer-closure checklist variant to open cases; carry obligations to CM OS person-level ledger), ARR OS (MANDATORY — vacate open case immediately as CASE_VACATED_BY_SERVICE_TRANSFER; no failure attribution; emit A5) |

**CUSTOMER_REENTRY_INITIATED (A8)** *(v1.2 — AMD-CM-18; Q3 resolved Jun 15 2026 — CM OS is emitter)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `customer_id` (person-level) |
| Partition key | `customer_id` |
| Semantic guarantee | Returning customer OTP-verified — phone number resolves to existing `customer_id` with CLOSURE_FINAL history. *(v2.1 — AMD-CM-19; trigger corrected same date)* CM OS mints a fresh PROVISIONAL `service_instance_id` for this re-entry at the same OTP-verification moment (SERVICE_INSTANCE_CREATED, §8.2); B2I OS adopts it at `BOOKING_FINAL_INTENT_CAPTURED` — B2I does not create it. Carries full re-entry context: custody state, obligations, prior exit reason and type. CM OS emits this at OTP verification, once person history check confirms EXITED_WITH_MEMORY state — not at INSTALL_COMPLETED (see §6.1 for why the trigger moved). |
| Idempotency key | `customer_id` + requested_at |
| Schema version | 1.0 |
| Required payload | `customer_id`, prior_service_instance_id, prior_exit_reason (structured), prior_exit_type (CUSTOMER_CHOICE \| TRIAL_NON_CONVERSION \| ENFORCEMENT \| TRANSFER), time_since_exit_days, obligation_ledger_status (CLEAR \| HAS_UNDISCHARGED_OBLIGATIONS), custody_state (HARDWARE_RETURNED \| HARDWARE_PENDING_PICKUP \| NO_HARDWARE) |
| Consumers | B2I OS (MANDATORY — track and adopt the fresh PROVISIONAL SI (minted by CM OS via SERVICE_INSTANCE_CREATED) at `BOOKING_FINAL_INTENT_CAPTURED`; do not create a new SI *(v2.1 — AMD-CM-19, supersedes prior "create new SI" text)*; if custody_state = HARDWARE_PENDING_PICKUP → fast-track reactivation path per AMD-C7-01 + AMD-FS-10), Continuity OS (MANDATORY — apply RETURNING_CUSTOMER_ACTIVATION posture), RS OS (INFORMATIONAL — initializes at UNKNOWN on new SI per D-012), CM OS self (MANDATORY — simultaneously scan obligation ledger and emit OBLIGATION_REACTIVATION_REQUIRED per AMD-CM-18 + INV-CM-26; MANDATORY — mint the fresh PROVISIONAL service_instance_id per AMD-CM-19, INV-CM-27) |
| Note | CM OS is both emitter and a self-consumer of A8 — obligation scan, PROVISIONAL SI mint, and A8 emission are atomic (INV-CM-26, INV-CM-27). A8 supersedes PERSON_MEMORY_AVAILABLE for B2I OS re-entry recognition (A1 ruling, Jun 11 2026). |

**OBLIGATION_SURFACED_AT_REENTRY (A9)** *(Phase 1A — Step 6 audit Jun 16 2026)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `customer_id` (person-level) |
| Partition key | `customer_id` |
| Semantic guarantee | A returning customer has a specific undischarged obligation from a prior service instance. Emitted per obligation — one event per obligation_id. Does NOT block service creation or activation. Distinct from OBLIGATION_REACTIVATION_REQUIRED (P5): A9 is the per-obligation declarative FACT signal; P5 is the batched COMMAND for execution. CM OS is both emitter and self-consumer. |
| Idempotency key | `customer_id` + obligation_id + new_service_instance_id |
| Schema version | 1.0 |
| Required payload | `customer_id`, new_service_instance_id, prior_service_instance_id, obligation_id, obligation_type (REFUND \| DEPOSIT \| COMPENSATION), obligation_amount, obligation_created_at, obligation_age_days |
| Consumers | CM OS self (MANDATORY — link obligation to new SI; do not suppress or net), Payment OS (MANDATORY — re-activate and action per D-P07), B2I OS (INFORMATIONAL — surface obligations in new SI setup context per INV-B2I-23; do NOT block install; do NOT adjudicate) |

**NO_UPI_DETECTED** *(v1.2 — new SYSTEM_ALERT, AMD-CM-17)*

| Field | Value |
|---|---|
| Event class | SYSTEM_ALERT |
| Entity scope | `customer_id` (person-level obligation) |
| Partition key | `customer_id` |
| Semantic guarantee | A financial obligation (deposit refund, pro-rata refund) has a UPI collection failure and cannot be automatically resolved. CM OS has logged this as NO_UPI_PENDING and initiated the D-P06 protocol. Ops team must take action. |
| Idempotency key | `customer_id` + obligation_id + detected_at |
| Schema version | 1.0 |
| Required payload | `customer_id`, service_instance_id, obligation_id, obligation_type (DEPOSIT_REFUND / PRO_RATA_REFUND), amount, failure_reason (UPI_NOT_LINKED / UPI_BLOCKED / ACCOUNT_CLOSED / BENEFICIARY_REJECTED), contact_channels_available, failed_at, auto_retry_scheduled_at |
| Consumers | Ops team dashboard (MANDATORY — human action required), Analytics |

**OBLIGATION_REACTIVATION_REQUIRED** *(v1.2 — new event, AMD-CM-18)*

| Field | Value |
|---|---|
| Event class | COMMAND |
| Entity scope | `customer_id` (person-level obligations) |
| Partition key | `customer_id` |
| Semantic guarantee | A re-entering customer has one or more unresolved obligations from a prior service instance. CM OS has scanned the person-level ledger and emits this to trigger obligation execution. CM OS is the sole authority for this emission — Payment OS executes but does NOT independently re-trigger. |
| Idempotency key | `customer_id` + new_service_instance_id + reactivation_triggered_at |
| Schema version | 1.0 |
| Required payload | `customer_id`, new_service_instance_id, obligations (array: obligation_id, type, amount, original_reason, status, age_days), reactivation_urgency (IMMEDIATE if FINANCIAL / STANDARD if RESTORATIVE or VALUE_PRESERVATION), triggered_at |
| Consumers | Payment OS (MANDATORY — execute FINANCIAL obligations, emit REFUND_EXECUTED / REFUND_FAILED), B2I OS (INFORMATIONAL — surface obligations in re-entry booking flow per UX decision D0.21), CM OS self (INFORMATIONAL — audit log) |

**REFUND_WRITTEN_OFF (P4)** *(v1.2 — AMD-CM-17 Phase D, AMD-ESR-01)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | `customer_id` (person-level obligation) |
| Partition key | `customer_id` |
| Semantic guarantee | Financial obligation formally written off after exhausting all collection attempts per D-P06 protocol. Explicit, auditable write-off — not silent forfeiture. Obligation remains in person-level ledger for re-entry reactivation. |
| Required payload | obligation_id, refund_type, amount_written_off, write_off_reason (UNREACHABLE_AFTER_EXHAUSTED_PROTOCOL), customer_id, protocol_evidence_reference_id, written_off_at |
| Consumers | CM OS self (MANDATORY — record in ledger for re-entry reactivation), Finance / Ops (MANDATORY — ledger adjustment), Closure OS (EXPECTED — record in custody closure audit), Recovery OS (EXPECTED — update compensation_status = written_off; log in recovery case history) |

### 8.3 Write-Back Prohibition

CM OS never writes to: SQ Driver, RS OS, Continuity OS, Recovery OS, ARR OS, Closure OS, or any customer-facing surface directly.

CM OS stores downstream outcome events as person-level history but never optimizes toward them. (CM-14)

### 8.4 Support-Tool Governance

Support tools are a primary leak vector for CM OS data. Without explicit governance, person-level memory silently becomes a surveillance interface.

| Rule | Requirement |
|---|---|
| **Viewable** | Event-referenced facts (specific incidents, dates, outcomes), obligation status (open/settled/disputed), explicit customer preferences, identity metadata (phone binding, `service_instance` linkage). |
| **Not viewable** | Hidden scores, trust labels displayed as customer attributes, RS classification labels (per RS Doctrine #8), inferred traits, extraction-confidence internals, dormancy/pruning metadata. |
| **Trust signals** | Trust signals (e.g., device non-return) viewable with full context (reason, confidence, dispute status). Never displayed as a bare label ("non-returner") without the structured evidence. |
| **Obligation display** | Undischarged obligations shown with source, amount, status, and dispute path. Never as a punitive flag. |
| **Redaction** | Any support-tool output that could reach the customer (screen shares, exported transcripts, email) MUST redact internal memory classes, confidence tiers, and trust-signal metadata. |
| **Design review** | New support tools consuming CM OS data require Constitution Steward review before deployment. |

Inherits and extends Routing Registry §1.3 (support-tool governance for RS classifications). CM OS's scope is broader (person-level memory, not just classifications) and requires its own governance layer.

### 8.5 NO_UPI Resolution Protocol *(v1.2 — AMD-CM-17)*

**What is a NO_UPI case:**
A FINANCIAL obligation (deposit refund, pro-rata refund) where Payment OS reports UPI collection failure with failure_reason in: {UPI_NOT_LINKED, UPI_BLOCKED, ACCOUNT_CLOSED, BENEFICIARY_REJECTED}.

**CM OS role:** CM OS owns the person-level obligation ledger and person-level contact history. It is the ORCHESTRATOR of the D-P06 protocol — it coordinates with Payment OS and the ops team. It does NOT execute payment; Payment OS executes.

**Governing decision:** D-P06 — automated → ops fallback → alternative payout → write-off only if unreachable. P9 — customer-originated value never silently absorbed.

**Protocol phases:**

**Phase A — Automated detection and logging:**
On REFUND_FAILED from Payment OS with failure_reason in the NO_UPI set:
- CM OS records obligation as NO_UPI_PENDING in person-level ledger
- CM OS emits NO_UPI_DETECTED SYSTEM_ALERT to ops team dashboard
- CM OS attempts automated retry: re-submits to Payment OS after CP-CLOSURE-WO-AUTO-WINDOW days (parameter defined in Closure OS)

**Phase B — Ops escalation:**
On automated retry failure → CM OS flags for ops team with:
- Customer contact information (all channels on file)
- Obligation amount + type
- Failure history (what was tried, when, what happened)
- Standardized script: "We have ₹X ready for you. Please [action: share valid UPI / accept wallet credit / confirm bank details]."

CM OS tracks ops outreach attempts (max CP-CLOSURE-WO-OPS-ATTEMPTS — parameter in Closure OS).

**Phase C — Alternative payout offer:**
After ops attempts exhausted → CM OS issues ALTERNATIVE_PAYOUT_OFFERED flag in person-level ledger.
- Alternative offered: Wiom wallet credit usable on next recharge
- If customer accepts wallet credit → CM OS records credit instruction to Payment OS; obligation classified RESOLVED
- If no customer response → proceed to Phase D

**Phase D — Write-off:**
After CP-CLOSURE-07 (Closure OS expiry parameter) → CM OS records REFUND_WRITTEN_OFF with full protocol evidence in obligation ledger. NOT a silent forfeiture — explicit, auditable, with complete phase history.

**Re-entry reactivation trigger:** Written-off financial obligations reactivate automatically on CUSTOMER_REENTRY_INITIATED per AMD-CM-18 (§8.6). P9 is permanent — customer money cannot be absorbed across re-entry.

**Phase D does NOT discharge the obligation permanently:** The obligation status = WRITTEN_OFF (not RESOLVED). On customer re-entry, AMD-CM-18 re-activates it.

### 8.6 Obligation Reactivation on Re-entry *(v1.2 — AMD-CM-18)*

**Governing decisions:** D-P07 — CM OS owns ledger, detects re-entry, emits OBLIGATION_REACTIVATION_REQUIRED, Payment OS executes. P12 — obligations survive service-instance transitions.

**Trigger:** CM OS detects re-entry internally — at OTP verification, person history check confirms EXITED_WITH_MEMORY state. CM OS then emits CUSTOMER_REENTRY_INITIATED (A8) and simultaneously scans the obligation ledger (INV-CM-26). [Q3 resolved Jun 15 2026: "received for a customer_id" was a v1.2 authoring error — CM OS is the emitter of A8, not a receiver. Corrected here to match §6.1, §8.2, and ESR A8.] [Jul 1 2026 — AMD-CM-19: trigger moved from INSTALL_COMPLETED to OTP verification, matching §6.1's corrected trigger — see §6.1 for why.]

**CM OS action:**

1. Scan person-level obligation ledger for all obligations in status: OPEN, WRITTEN_OFF, or REACTIVATED (i.e., all non-RESOLVED), linked to this customer_id *(V1, clarified Jul 1 2026: replaces the earlier "PENDING, WRITTEN_OFF, or CARRIED" wording — those were never-defined synonyms; OPEN/WRITTEN_OFF/REACTIVATED are the canonical obligation_ledger.status values)*
2. For each unresolved obligation:
   - Classify: FINANCIAL (→ cash path, IMMEDIATE urgency), VALUE_PRESERVATION (→ credit path, STANDARD urgency), RESTORATIVE (→ credit path, STANDARD urgency)
   - Determine age: has obligation aged past CP-CM-OBLIGATION-EXPIRY-WINDOW? Only VALUE_PRESERVATION and RESTORATIVE obligations may expire. FINANCIAL obligations NEVER expire per Obligation Framework (P9)
3. Emit OBLIGATION_REACTIVATION_REQUIRED (see §8.2) with classified obligations array and reactivation_urgency
4. Record reactivation event in obligation ledger as audit trail

**Written-off obligations (WRITTEN_OFF status):** Reactivate automatically regardless of age. P9 — customer-originated money cannot be permanently absorbed. Ops receives notification via the OBLIGATION_REACTIVATION_REQUIRED event. Payment OS re-attempts.

**Obligation surfacing at re-entry booking:** What the customer sees at re-entry is a product/UX decision (D0.21 — pending Satyam). This amendment governs what CM OS emits; how B2I OS surfaces the obligation context to the customer is B2I OS scope.

**Re-trigger authority (single authority rule):** CM OS is the SOLE authority for OBLIGATION_REACTIVATION_REQUIRED. Payment OS executes but does NOT re-trigger independently. This closes G-C7-05 + G-C11-09 with a single fix — unified re-trigger authority eliminates the split-authority gap between CM OS and Payment OS.

---

## §9 — REQUIRED OUTPUTS & DEPENDENCIES

### 9.1 Required Outputs

| # | Output | Consumer(s) | Purpose |
|---|---|---|---|
| 1 | Person-level history (5 domains + metadata) | All service-instance OSes | Personalization input |
| 2 | Household context | RS OS, Continuity OS | Cross-person context |
| 3 | Prior exit history + person-level Recovery Debt | B2I OS (re-entry), RS OS (initial classification) | Memory across exits |
| 4 | Identity events | All `customer_id`-referencing systems | Identity integrity |
| 5 | Trust signal storage | Re-entry OS (future), Payment OS (future) | Person-level trust context |
| 6 | Dark-data extraction outputs (governed) | RS OS (evidence), Continuity OS (intent signals), Recovery OS (complaint context) | Governed dark-data pipeline |
| 7 | Cross-service linking | All OSes (at second service launch) | Multi-service context |
| 8 | Obligation ledger status | Payment OS (settlement), Support tools (visibility) | Live obligation tracking |
| **9** | **IDENTITY_RESOLUTION_COMPLETED (A10) per service_instance** | **All service-instance OSes** | **Identity-ready signal with per-consumer SLAs (AMD-CM-16)** |
| **10** | ***(v1.2)* NO_UPI_DETECTED SYSTEM_ALERT** | **Ops team dashboard** | **Flags unresolvable payment failure for human action (AMD-CM-17)** |
| **11** | ***(v1.2)* OBLIGATION_REACTIVATION_REQUIRED on re-entry** | **Payment OS, B2I OS** | **Ensures unresolved person-level obligations are surfaced and executed at re-entry (AMD-CM-18)** |
| **12** | ***(Phase 1A)* SERVICE_TRANSFER_REQUESTED (A4)** | **B2I OS (MANDATORY — new booking), Recovery OS, ARR OS, Continuity OS** | **Initiates service transfer flow; atomically sets TRANSFER_IN_PROGRESS flag; CLOSURE_INITIATED blocked while flag active** |
| **13** | ***(Phase 1A)* ADDRESS_CHANGE_DECLARED (A6)** | **All OSes (INFORMATIONAL)** | **Context signal for verified address change; no mandatory state-machine action from this event alone** |
| **14** | ***(Phase 1A)* OBLIGATION_SURFACED_AT_REENTRY (A9)** | **Payment OS (MANDATORY), B2I OS (INFORMATIONAL)** | **Per-obligation re-entry FACT signal (one per obligation_id); complements OBLIGATION_REACTIVATION_REQUIRED (P5) batched COMMAND** |
| **15** | ***(v2.1 — AMD-CM-19)* SERVICE_INSTANCE_CREATED** | **B2I OS (MANDATORY), Booking funnel (MANDATORY), Continuity OS (INFORMATIONAL), Analytics** | **PROVISIONAL service_instance minted at OTP; B2I OS tracks and later adopts at BOOKING_FINAL_INTENT_CAPTURED** |
| **16** | ***(v2.1 — AMD-CM-19)* SERVICE_INSTANCE_PURGED** | **B2I OS (MANDATORY), Booking funnel (MANDATORY), Analytics** | **Un-adopted PROVISIONAL service_instance voided after CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN** |

### 9.2 Obligation Ledger Ownership Split (CM-9)

The obligation ledger is load-bearing — it carries undischarged restorative obligations across exits without a long-stop. Ownership must be explicit:

| Layer | Owner | Authority |
|---|---|---|
| Obligation creation event | Closure OS (Doctrine #26) / Recovery OS (compensation) / Payment OS (refund) | Authoring OS — creates the obligation |
| Obligation memory (person-level) | CM OS | CM-9 — holds the obligation as durable person-level liability |
| Settlement execution | Payment OS | Payment domain — processes payout, tracks settlement status |
| Obligation dispute | Source OS + Constitution Steward | CM-15 — freeze-on-enforcement while disputed |
| Dormant/active status | CM OS | CM-9 — dormancy never reduces liability; auto-reactivates on customer contact |
| Consumer visibility | CM OS policy | CM-7 (memory serving) + §8.4 (support-tool governance) |

**Interface seam (partially addressed):** The CM OS ↔ Payment obligation-ledger interface contract is a named seam in §17.2. AMD-CM-17 and AMD-CM-18 define CM OS's orchestration role; full Payment OS acknowledgment, partial execution, and retry-limits contract = build-phase definition item.

**9.2.1 `obligation_ledger.status` — canonical enum (V1, added Jul 1 2026):** No prior version of this spec formally enumerated obligation status values — they were only ever used in scattered prose (§8.5, §8.6, INV-CM-25, INV-CM-26), which produced two never-defined synonyms (`PENDING`, `CARRIED`) alongside the real ones. The canonical set:

| Value | Meaning | Entry trigger |
|---|---|---|
| `OPEN` | Obligation exists, not yet settled | Created by the authoring OS (Closure OS / Recovery OS / Payment OS, per table above) |
| `WRITTEN_OFF` | Collection exhausted per D-P06 protocol (§8.5 Phase D); NOT permanently discharged | AMD-CM-17 Phase D |
| `REACTIVATED` | A written-off obligation was brought back into play because the customer returned | AMD-CM-18, on `CUSTOMER_REENTRY_INITIATED` (A8) |
| `RESOLVED` | Wiom has settled the obligation (e.g., `REFUND_EXECUTED` received) | Payment OS settlement confirmation |

"Non-RESOLVED" (as used in INV-CM-26 and elsewhere) means `OPEN`, `WRITTEN_OFF`, or `REACTIVATED`. This resolves V1 (readiness eval gap) — `PENDING` is retired as a synonym for `OPEN`; `CARRIED` is retired (it was never distinct from the above and had bled in from the unrelated `CARRIED_FORWARD` memory-class vocabulary, §7.3).

### 9.3 Dependencies

| Dependency | Status | Why needed |
|---|---|---|
| Closure OS v1.1 | Locked (Gate A GO) | Emits carried-forward bundle, trust signals, exit reasons; Transfer Mode (AMD-EXIT-12) partially addresses Service Transfer Flow seam; Closure OS parameters CP-CLOSURE-07, CP-CLOSURE-WO-AUTO-WINDOW, CP-CLOSURE-WO-OPS-ATTEMPTS govern AMD-CM-17 Phase D timing |
| RS OS v1.3 | Locked (Jun 11 2026) | Emits classifications CM OS stores as person-level history |
| Continuity OS v1.1 | Locked (Gate A GO) | Emits payment events, PAYER_ANOMALY |
| Recovery OS v1.2 | Locked (Jun 11 2026) | Emits Recovery Debt, case closures; obligation carry on transfer |
| B2I OS v5.1 | Locked (Jul 1 2026 — AMD-B2I-SI-MINT) | *(v2.1)* Adopts the PROVISIONAL service_instance CM OS mints at OTP (does not create it); INSTALL_COMPLETED triggers A10 emission; CUSTOMER_REENTRY_INITIATED (now OTP-triggered, §6.1) surfaces obligations in new SI setup context |
| Architecture v1.1.1 | Locked | Defines `customer_id` → `service_instance` mapping |
| Payment OS | Build-phase contract | Executes FINANCIAL obligations on OBLIGATION_REACTIVATION_REQUIRED; emits REFUND_EXECUTED / REFUND_FAILED for AMD-CM-17 |

---

## §10 — CONFLICT RESOLUTION

### 10.1 Identity Conflicts

| Conflict | Resolution |
|---|---|
| Two `customer_id`s resolve to same person | Merge at HIGH confidence only (CM-2). Target `customer_id` = older; source history re-attributed. Merge reversal path exists (CM-15). |
| Same `customer_id` maps to two phones | Only one active binding; prior released and marked stale (CM-2 Stale-Binding). |
| Confidence types disagree | Resolution confidence and attribution confidence are independent. HIGH resolution + LOW attribution = "probably same person, uncertain if this event was theirs." Each consumer applies the relevant type. |
| Explicit vs inferred attribute | Explicit always wins. Inferred overwritten, not appended. |
| Memory class ambiguity | If class is uncertain, default to ARCHIVED (higher restriction). Never default to CARRIED_FORWARD (lower restriction). |

### 10.2 Cross-OS Conflicts

| Conflict | Resolution |
|---|---|
| CM OS stored history vs RS OS classification | No conflict — CM OS stores history, RS classifies. Different functions. |
| CM OS trust signal vs customer claim | Dispute path (CM-15): signal frozen on enforcement, routed to author OS. CM OS does not adjudicate. |
| CM OS obligation ledger vs Payment OS settlement | CM OS holds the obligation; Payment OS holds settlement status. Both are authoritative in their domain. |

---

## §11 — METRICS & FALSIFICATION

### 11.1 Integrity Metrics (NOT outcome metrics)

| Metric | What it measures | Anti-Goodhart |
|---|---|---|
| **Resolution correctness** | % of identity operations meeting CM-2 confidence requirements under audit | Paired with false-split rate (to prevent bypassing confidence by never resolving) |
| **Observable-substrate compliance** | % of stored items passing CM-4 traceability audit (source-verifiable, no inference) | Paired with extraction volume (to prevent compliance-by-suppressing-all-extraction) |
| **Extraction governance compliance** | % of dark-data rules passing CM-12 Steward review (mechanics + relevance) | Paired with rule-set freshness (to prevent compliance-by-never-adding-rules) |
| **Serving discipline compliance** | % of memory-serve operations respecting class boundaries (archived never auto-surfaced) | Paired with explicit-query rate (to prevent gaming by never querying archives) |
| **Correction propagation** | % of IDENTITY_CORRECTED events consumed by obligated consumers within SLA | — |

### 11.2 Explicitly Excluded Metrics

- Save rate, retention rate, recharge rate, NPS, LTV — no outcome metric
- "Customer satisfaction with CM OS" — CM OS is invisible to customers
- Memory volume, extraction volume — volume is not quality
- Identity resolution speed — speed cannot compromise confidence

### 11.3 Kill Test

See §1. Two of seven signals → diagnose.

---

## §12 — INVARIANTS

| Code | Name | Rule |
|---|---|---|
| INV-CM-01 | Person Over Household | `customer_id` is always person-level. Any proposal to make it household-level is an architectural violation. (CM-1) |
| INV-CM-02 | False Split Over False Merge | Under uncertainty, mint new over merge. False merge is the grave error. (CM-2) |
| INV-CM-03 | Confidence Always Explicit | Every identity operation carries resolution and/or attribution confidence. Binary (match/no-match) is a CM-2 degradation. |
| INV-CM-04 | No Scores, No Models | CM OS never holds, computes, or emits a value score, propensity score, health score, risk score, engagement score, or any latent customer model. (CM-4) |
| INV-CM-05 | Known Household Only | CM OS records only persons with `customer_id`s linked via explicit invitation-acceptance. No inference, no estimation, no silent enrolment. (CM-6) |
| INV-CM-06 | Observable-Only Extraction | Dark-data extraction produces structured observables only. Inference of sentiment, intent, propensity, or trait is prohibited at the extraction layer. (CM-10) |
| INV-CM-07 | Sensitive Absolute Exclusion | Political, religious, caste, health, sexual-orientation signals are never extracted or stored — even when stated verbatim. (CM-11) |
| INV-CM-08 | Memory Classes Are Distinct | Carried-forward, archived, live-obligation, and historical memory are typed and never served as undifferentiated "memory." Archived is never auto-surfaced. (CM-7) |
| INV-CM-09 | Obligation Never Extinguished | Undischarged restorative obligations have no long-stop. Dormancy never reduces or hides. Auto-reactivates on customer contact. (CM-9) |
| INV-CM-10 | Corrections Append-Only | Every correction is a revision event with audit trail. Never silent overwrite, never deletion (except governed legal exception). (CM-15) |
| INV-CM-11 | Freeze On Enforcement | Disputed signals are frozen on enforcement (no consumer acts) but may remain visible as context. (CM-15) |
| INV-CM-12 | Explicit Overwrites Inferred | Customer-explicit signal always overwrites system-inferred attribute. No exception. |
| INV-CM-13 | Extraction Is Context, Never Trigger | An extracted observable is consumed only as context alongside event-grounded evidence — never a standalone trigger. (CM-13) |
| INV-CM-14 | No Action Surface | CM OS has no campaigns, workflows, treatments, contact-prioritization, or outcome optimization. (CM-14) |
| INV-CM-15 | Payer Is Event, Not Role | Payment is stored as observed event with observed actor. Never an authored "payer" identity role. (CM-3) |
| INV-CM-16 | Input-Purity On Stakes | "Stakes-to-the-customer" effort differentiation derives only from customer-circumstance evidence (Recovery severity, RS DEPENDENT, unresolved obligations). Revenue, ARPU, tenure-as-value, predicted LTV are prohibited inputs. (CM-14, E5 Sub-Constraint) |
| INV-CM-17 | Phone Re-Bind Is HIGH | Phone-number re-binding requires HIGH-confidence verification. Customer-initiation alone does not satisfy it. (CM-2, G4) |
| INV-CM-18 | Stale Binding Release | A freed phone number must never auto-resolve to its former `customer_id`. Re-appearance is a fresh resolution event. (CM-2) |
| INV-CM-19 | Steward Gates Extraction Relevance | Constitution Steward validates both extraction-rule mechanics AND the operational-relevance claim. Relevance is not self-certified. (CM-12) |
| INV-CM-20 | Cross-Service Context, Not Verdict | CM OS provides cross-service view (both `service_instance_ids`, one `customer_id`). It never computes a blended cross-service score or synthesis. (CM-4) |
| INV-CM-21 | Intentional Boundedness | Unmodeled actual users (non-app household members) are deliberate Unknown, not data-quality defects. Future teams must not "fix" this by inference. (CM-6) |
| INV-CM-22 | A10 Emission Obligation | CM OS MUST emit IDENTITY_RESOLUTION_COMPLETED (A10) for every service_instance within CP-CM-15 of INSTALL_COMPLETED. Failure to emit = FM-CM-08 (identity readiness breach). Every service-instance OS is entitled to receive A10 within its stated SLA. (AMD-CM-16, v1.1) |
| INV-CM-23 | A10 Does Not Assert Certainty | IDENTITY_RESOLUTION_COMPLETED carries resolution_confidence (HIGH/MEDIUM/LOW). Consumers MAY proceed with MEDIUM confidence. LOW triggers consumer-specific handling. A10 emission is CM OS's best-effort identity confirmation — not a guarantee of perfect resolution. CM-2 governs the confidence standard. (AMD-CM-16, v1.1) |
| INV-CM-24 | Per-Consumer SLA Is Maximum Wait, Not CM OS Target | The SLAs in AMD-CM-16 (5min→2hr) are the maximum consumers will wait before proceeding. CM OS target is CP-CM-15 (5min = tightest consumer). Emitting A10 within 5min is the governing operational obligation. The longer consumer SLAs do not allow CM OS to delay to 30min or 1hr. (AMD-CM-16, v1.1) |
| INV-CM-25 | NO_UPI Must Never Be Silent | Every UPI collection failure on a FINANCIAL obligation MUST be logged as NO_UPI_PENDING in the person-level obligation ledger and emitted as NO_UPI_DETECTED to the ops team dashboard within CP-CM-15 equivalent response time. Silent forfeiture of customer money violates P9. There is no path from payment failure to obligation resolved without an explicit Phase A–D protocol trace. (AMD-CM-17, v1.2) |
| INV-CM-26 | Obligation Reactivation Is Automatic at Re-entry | When CM OS detects re-entry (OTP verification + EXITED_WITH_MEMORY person state) and emits CUSTOMER_REENTRY_INITIATED (A8), it MUST simultaneously scan the obligation ledger and emit OBLIGATION_REACTIVATION_REQUIRED for all non-RESOLVED obligations (OPEN, WRITTEN_OFF, REACTIVATED — canonical enum, §9.2.1). These two actions — A8 emission and obligation scan — are atomic (also atomic with the PROVISIONAL SI mint per INV-CM-27). CM OS is the sole re-trigger authority — Payment OS executes but CANNOT independently re-trigger. This cannot be gated on agent action — it is automatic. Violation = obligation leakage across service-instance transition. (AMD-CM-18, v1.2) [Jun 15 2026: "On CUSTOMER_REENTRY_INITIATED received" corrected to "when CM OS emits A8" — CM OS is the emitter, not a receiver of this event.] [Jul 1 2026 — AMD-CM-19: trigger corrected from INSTALL_COMPLETED to OTP verification — see §6.1.] [Jul 1 2026 — V1: "PENDING, WRITTEN_OFF, CARRIED" replaced with the canonical enum values — see §9.2.1.] |
| INV-CM-27 | SI Mint At Identity | CM OS mints the `service_instance_id` (in `PROVISIONAL` state) at OTP verification for the customer's product, and only when the customer has no active SI and no existing un-purged PROVISIONAL SI of that product (which is reused, not re-minted). B2I OS does not create the SI. (AMD-CM-19, v2.1) |
| INV-CM-28 | Provisional Is Not Active | A PROVISIONAL SI never counts as an "active service": the login active-service check ignores it, and it never blocks a new mint on the basis of being "active". (AMD-CM-19, v2.1) |
| INV-CM-29 | Provisional Is Purged, Never Stranded | A PROVISIONAL SI not adopted (no `BOOKING_FINAL_INTENT_CAPTURED`) before `CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN` elapses is purged (voided) with `SERVICE_INSTANCE_PURGED`; the clock resets on mint and on checkout-page load. `customer_id` and all person-level memory/obligations persist; only the SI is voided. (AMD-CM-19, v2.1) |
| INV-CM-30 | Adoption Transfers Ownership | On `BOOKING_FINAL_INTENT_CAPTURED`, ownership of the PROVISIONAL SI transfers from CM OS to B2I OS (adoption into S0/S1); an adopted SI is no longer purge-eligible. (AMD-CM-19, v2.1) |

---

## §13 — TRADE-OFFS

| Trade-off | Chosen side | Why |
|---|---|---|
| False split vs false merge | False split (more duplicates, cleaner identity) | False merge contaminates an innocent person's record; false split is reversible (CM-2) |
| Known household vs inferred household | Known only (incomplete, honest) | Inferred household is a privacy violation and a fabrication (CM-6) |
| Memory retention vs data minimization | Retain indefinitely, prune only never-booked | Memory across exits is CM OS's core value; pruning booked customers destroys it (CM-8) |
| Extraction breadth vs corruption risk | Narrow extraction, default exclusion | Broad extraction creates surveillance; narrow + governed + audited is safer (CM-12) |
| CM OS as intelligence vs substrate | Substrate only | Intelligence corrupts the truth it's built on (CM-4, CM-14) |
| Resolution speed vs confidence | Confidence (accept slower resolution) | Fast wrong resolution → false merge → catastrophic (CM-2) |
| Operationally-necessary truth vs socially-complete truth | Operationally-necessary | CM OS models what it can observe, not what exists (CM-6, H3) |

---

## §14 — STRUCTURAL ASSUMPTIONS

| Assumption | Consequence if wrong |
|---|---|
| Phone numbers are reassigned by telecoms after being freed | CM-2 Stale-Binding-Release may be over-cautious; phone re-bind simpler |
| Shared phones are structurally common in Wiom's segment | LOW attribution confidence frequent → resolution model is correctly sized; if rare, model is overbuilt but not harmful |
| ~1-2% of customers change phone numbers monthly | Phone re-bind is a high-frequency operation, not edge-case; verification hardening is V1 priority |
| ~20%+ of big-city customers relocate annually | Service Transfer Flow is a major lifecycle flow, not edge-case; current gap is significant |
| Duplicates arise almost entirely from re-entry false splits | No separate dedup engine needed; strong re-entry resolution minimizes duplicates as byproduct |
| Third-party payment is low-frequency in app-based model | CM-3 (payer-as-event) is correctly right-sized; no heavy payer machinery needed |
| One-to-many `customer_id` → `service_instance` mapping is sufficient for multi-service | If household-level wallet pooling or shared subscriptions are needed, CM-5 may need amendment |
| Pre-CM-OS historical records have booking-created (not sign-up-created) identities | Migration mapping required (see §14.2) |

### 14.2 Migration Rule

CM-1 creates `customer_id` at OTP sign-up going forward. For historical records (pre-CM-OS launch), CM OS backfills `customer_id` from the highest-confidence available identifier: booking identity → payment identity → support interaction identity, in that order. Backfilled `customer_id`s carry `resolution_confidence: MEDIUM` (not HIGH — retroactive, not OTP-verified at creation time) and `source: MIGRATION_BACKFILL`. Any backfilled identity that later OTP-verifies upgrades to HIGH. Duplicate detection runs across backfilled identities before go-live. This is a one-time migration operation, not an ongoing process.

**`resolution_basis` after a migrated customer re-enters (G13b, clarified Jul 1 2026):** `MIGRATION_BACKFILL` describes only the *origin* of a `customer_id` at go-live — it is not carried forward as a permanent label. A `customer_id` originally created via `MIGRATION_BACKFILL` that later exits and re-enters is resolved the same way any other returning customer is: `resolution_basis = REENTRY_RECOGNITION` at that re-entry event. Migration origin is irrelevant to resolution_basis after the first re-entry.

---

## §15 — FAILURE MODES & ROLLBACK

| Failure mode | Detection | Response |
|---|---|---|
| **FM-CM-01: False merge** (wrong identity collapsed) | Customer complaint, cross-referencing reveals impossible history | Merge reversal (CM-15): re-attribute events, notify consumers, preserve audit trail. CRITICAL — each occurrence must be root-caused. |
| **FM-CM-02: Observable-as-inference laundering** | CM-12 audit detects extracted "observable" that is actually inference | Remove extracted item, escalate to Constitution Steward, review extraction rule |
| **FM-CM-03: Stale binding not released** | Phone re-appears resolving to wrong `customer_id` | Emergency re-bind, trust-signal review on affected `customer_id`, CM-2 process audit |
| **FM-CM-04: Memory class leak** | Archived memory auto-surfaced in operational flow | Serving-discipline audit, plug the leak path, review affected decisions |
| **FM-CM-05: Obligation ledger corruption** | Obligation appears extinguished without legal process | Restore from audit trail (CM-15 append-only), escalate to Constitution Steward |
| **FM-CM-06: Confidence degradation** | Resolution operating without tiers (binary match/no-match) | System alert, restore confidence pipeline, review affected resolutions |
| **FM-CM-07: Value-scoring contamination** | Revenue/LTV metric found in CM OS data or output | Remove immediately, escalate to Constitution Steward, full audit of downstream consumers |
| **FM-CM-08: A10 not emitted within CP-CM-15** (INV-CM-22 violated) | Downstream OS timeout; missing A10 detection on active service_instances | Emit A10 immediately. Audit cause of delay. If systematic: investigate identity resolution pipeline. Consumer OSes should proceed with their default SLA timeout behavior — they are not blocked forever. |
| **FM-CM-09: NO_UPI not detected or not logged** (INV-CM-25 violated) | Obligation stuck as REFUND_FAILED with no NO_UPI_PENDING entry; no NO_UPI_DETECTED alert emitted; ops never receives signal | Manual audit of REFUND_FAILED obligations. Retroactively create NO_UPI_PENDING entries. Emit NO_UPI_DETECTED alerts immediately. Investigate Payment OS REFUND_FAILED consumption logic. 524 known cases: apply retroactively. |
| **FM-CM-10: Obligation reactivation not triggered on re-entry** (INV-CM-26 violated) | Customer re-enters; old obligations not surfaced; Payment OS never re-executes | Immediately trigger manual obligation scan for all recent re-entries. Emit OBLIGATION_REACTIVATION_REQUIRED manually. Investigate CUSTOMER_REENTRY_INITIATED consumption. Audit for obligation leakage. |

---

## §16 — FEEDBACK LOOPS

### 16.1 Internal Feedback

| Loop | Mechanism | Cadence |
|---|---|---|
| Resolution accuracy → confidence calibration | Audit sampled resolutions against ground truth; adjust confidence thresholds | Quarterly |
| Extraction governance → rule freshness | Revalidate existing extraction rules for continued necessity; prune stale rules | Quarterly (CM-12) |
| Duplicate rate instrumentation | Measure detectable duplicate rate as proxy for resolution quality | Continuous (A4 V1 requirement) |
| Phone re-bind verification quality | Audit re-bind operations against HIGH bar | Monthly |

### 16.2 Cross-OS Feedback

| Loop | Mechanism |
|---|---|
| Closure OS → CM OS | Carried-forward bundle at CLOSURE_FINAL; trust signals at DEVICE_NON_RETURN_SIGNAL |
| CM OS → RS OS | Person-level context (cross-instance history, household context) as evidence input |
| CM OS → B2I OS | Prior history at re-entry (trust signals, exit reasons, obligation status) |
| RS OS → CM OS | Classification events stored as person-level history (one-directional: RS authors, CM stores) |
| Recovery OS → CM OS | Recovery Debt and case closures stored as person-level history |

### 16.3 Audit Loops

Three-layer audit model (inherited from RS OS):
1. **Constitution Steward** — doctrinal compliance + sampled audit of identity operations, extraction rules, and memory-serving discipline
2. **CM OS Owner** — operational audit of resolution quality, phone-change verification, obligation ledger integrity
3. **Quarterly Audit Forum** — cross-OS review of CM OS data consumption patterns, value-scoring signals, extraction expansion attempts

---

## §17 — DEFERRED DECISIONS

### 17.1 Deferred to CM OS v2

| Item | Why deferred |
|---|---|
| Biometric / voiceprint exclusion | Would extend CM-11; premature — no biometric capture today |
| No-Latent-Representation prohibition | Would extend CM-4 to semantic embeddings, customer vectors; premature — no ML infrastructure |
| Identity-confidence freshness / decay | Resolution confidence aging over time; extends CM-2; needs operating data |

### 17.2 Deferred to Named Seams

| Seam | Owner | Status |
|---|---|---|
| **Service Transfer Flow** (relocation) | Architecture leadership | PARTIALLY ADDRESSED: AMD-EXIT-12 (Closure OS v1.1 Transfer Mode) formalizes EXIT_INITIATED suppression during TRANSFER_IN_PROGRESS and A17/A18 event handling. CM OS's obligation on transfer (carrying memory from old SI to new SI, obligation carry) is still a named seam — the OS-level machinery is in Closure OS; CM OS's role in the new-SI identity confirmation (A10 re-emission for new service_instance) is implicit in AMD-CM-16 but the full interface contract is pre-Architecture v2.0 work. |
| **CM OS ↔ Payment obligation-ledger interface** | CM OS + Payment domain | PARTIALLY ADDRESSED: AMD-CM-17 (NO_UPI protocol) and AMD-CM-18 (obligation reactivation) define CM OS's orchestration role and the OBLIGATION_REACTIVATION_REQUIRED event contract. Full Payment OS interface contract (acknowledgment, partial execution, retry limits) = build-phase definition item. |

### 17.3 Deferred Pending Founder/Legal Input

| Item | What's locked | What's pending |
|---|---|---|
| Never-booked `customer_id` retention duration | Lifecycle-class structure (CM-8) | Exact duration for class (i) |
| DPDP deletion-retention minimums | Principle (CM-15 legal exceptions) | Jurisdiction-specific minimums |
| Aadhaar-number storage legality | Verification ≠ storage distinction | Legal check (Aadhaar Act / DPDP) |

### 17.4 Carried Forward (build-time)

| Item | Traceable to |
|---|---|
| Cross-OS correction-propagation semantics (replay guarantees, consumer-class mapping) | CM-15 |
| Associated-person lifecycle (expiry vs explicit-revocation-only, creating-person transfer) | Architecture v1.0 §4.3 |
| Support-tool UX governance (trust signals / archived history without customer-facing leak) | CM-7, RS OS #8, Closure OS #22 |
| Customer-facing data-access / explanation / dispute surface | Constitution C4, Closure OS #22, RS OS #8 |
| Reconciliation note to Closure OS re `customer_id` creation moment | A2, Closure OS #23 |
| Architecture v1.1.1 status-tracker → layered-activation framing | Block F |
| Duplicate-rate instrumentation (CM OS V1 responsibility) | A4 |
| Phone-change verification hardening to CM-2 HIGH bar | G4, CM-2 |
| **D0.21 — Obligation surfacing UX at re-entry booking** | Pending Satyam — B2I OS cannot surface obligations until UX pattern decided |
| **NO_UPI alternative payout: wallet credit specifics** | Build-phase — Product + CM OS Owner — Phase C of AMD-CM-17 protocol; specific wallet credit mechanics TBD |

---

## §18 — VERSION HISTORY

| Version | Date | Key Changes |
|---|---|---|
| v1.0 | May 20, 2026 | Initial §1–§19 spec. Built from CM OS Scoping Questionnaire Answers v1.1 (15 doctrines, independently verified). 21 invariants. 5 semantic event contracts. 7 failure modes. Two named seams pending (Service Transfer Flow, Payment obligation-ledger interface). Layered-activation: identity + memory substrate now, cross-service at second service launch. Consultant review: 3 fixes applied (migration backfill §14.2, support-tool governance §8.4, obligation ownership table §9.2). **LOCKED.** |
| **v1.1** | **June 8, 2026** | **Roll-in — Gate A GO (Satyam). §4.1: four-tier entity context — CM OS sits above hierarchy; owns customer_id; product_id = HOME_INTERNET on service_instance (AMD-EH). §8.2: IDENTITY_RESOLUTION_COMPLETED (A10) formalized — service_instance-scoped "identity ready" signal; SLAs per consumer: B2I 5min, Continuity 5min, Recovery 15min, ARR 30min, Closure 30min, RS 1hr, CM 2hr; governing SLA = 5min = CP-CM-15; carries resolution_confidence and person_memory_available flag (AMD-CM-16). §9.1: A10 added as output 9. §9.3: dependency versions updated. §12: INV-CM-22/23/24 added. §15: FM-CM-08 (A10 not emitted within SLA) added. §17.2: Service Transfer Flow seam partially addressed (AMD-EXIT-12 noted). §19: CP-CM-15 added. Locked by Satyam — Gate A GO (8 Jun 2026).** |
| **v1.2** | **June 11, 2026** | **Phase 1D + Phase 2 roll-in. §8.2: I-CM-IDN-01 interface contract formalized — per-consumer obligations for A10 receipt (SQ Driver DEVICE_REPLACEMENT cases only; B2I pause escalation clock + notify TAS; Closure OS re-send bookend comms; failure-to-deliver → CM OS escalates + consuming OS holds state) (1D.16 / G-IDN-02). §8.2: NO_UPI_DETECTED SYSTEM_ALERT (new event) + OBLIGATION_REACTIVATION_REQUIRED COMMAND (new event) added. §8.5 NEW: NO_UPI Resolution Protocol — 4-phase D-P06 orchestration (auto-detect/retry → ops escalation → wallet credit alternative → write-off with audit trail). CM OS is orchestrator, Payment OS executes. Written-off obligations reactivate on re-entry (AMD-CM-17). §8.6 NEW: Obligation Reactivation on Re-entry — CUSTOMER_REENTRY_INITIATED triggers ledger scan + OBLIGATION_REACTIVATION_REQUIRED emission; CM OS sole re-trigger authority; closes G-C7-05 + G-C11-09 (AMD-CM-18). §9.1: outputs 10+11 added. §9.3: RS OS v1.3 + Recovery OS v1.2 dependency updated; Payment OS dependency added. §12: INV-CM-25/26 added. §15: FM-CM-09/10 added. §17.2: CM OS ↔ Payment seam partially addressed. §17.4: D0.21 deferred. §19: CP-CM-OBLIGATION-EXPIRY-WINDOW added. Locked June 11, 2026.** |
| **v1.3** | **June 12, 2026** | **Rename-only pass (Exit OS → Closure OS cascade). EXIT_HANDOFF → CLOSURE_HANDOFF. EXITED_FINAL → CLOSURE_FINAL. All references to "Exit OS" → "Closure OS" throughout. AMD-EXIT-12 kept as AMD-EXIT-12 (amendment reference name — not renamed). No substantive changes. Locked June 12, 2026.** |
| **v2.0** | **June 15, 2026** | **Consolidation — single self-contained document. v1.0 full text as body. All v1.1 (14 items), v1.2 (23 items) additions inserted verbatim into correct sections. Rename pass applied. REFUND_WRITTEN_OFF (P4) §8.2 contract confirmed — ESR P4 is authoritative; CM OS is the emitter; consumers: CM OS self (MANDATORY), Finance/Ops (MANDATORY), Closure OS (EXPECTED), Recovery OS (EXPECTED). Q3 resolved: CUSTOMER_REENTRY_INITIATED (A8) emitter confirmed as CM OS (§6.1, §8.6, INV-CM-26 corrected). Namespace resolution: CP-CM-01–30 canonical in SPR v2.5. SPR ID references added to OS body (I-CM-IDN-01 SLA column). No new content — consolidation and registry alignment only.** |
| **v2.0** | **June 16, 2026** | **Step 6 post-consolidation registry audit (6A + 6B). 6A — 5 gaps: (1) ESR Event 30 IDENTITY_RESOLVED payload: resolution_type field added; (2-4) Phase 1A events A4 SERVICE_TRANSFER_REQUESTED, A6 ADDRESS_CHANGE_DECLARED, A9 OBLIGATION_SURFACED_AT_REENTRY added to §8.2 — these were in ESR v2.1 as CM OS emitter but never added to OS §8.2 during v1.2 amendments; §9.1 outputs 12-14 added for A4/A6/A9; (5) RR A10 Recovery OS obligation corrected MANDATORY→EXPECTED (OS and ESR both say EXPECTED; RR was outlier). 6B — 12 MANDATORY events added as discrete rows to §6.1: W1 WORK_ORDER_CANCELLED (B2I OS); A16 CASE_SLA_BREACHED + P6 RECOVERY_CASE_HOLD_FLAG (Recovery OS); A7 TRIAL_WINDOW_EXPIRED_WITHOUT_RECHARGE + P7 ACTIVATION_WATCHDOG_ALERT (Continuity OS); CLOSURE_INITIATED + REFUND_TRIGGERED (Closure OS); A1 CONNECTION_CHANGED (CL OS — new row); A5 CASE_VACATED_BY_SERVICE_TRANSFER (ARR OS — new row); A3 OBLIGATION_SETTLEMENT_STATUS_UPDATED + A11b DUPLICATE_PAYMENT_CONFIRMED + P2 REFUND_EXECUTED (Payment OS). 6C — CLEAN.** |

### Cross-OS Version Dependencies

| This OS Version | Requires |
|---|---|
| CM OS v2.1 | B2I OS v5.1 (adopts the PROVISIONAL SI CM OS mints at OTP; INSTALL_COMPLETED triggers A10 emission; consumes CUSTOMER_REENTRY_INITIATED to surface obligations + apply returning-customer framing) |
| CM OS v2.0 | Closure OS v1.1 (carried-forward bundle; Transfer Mode suppression; CP-CLOSURE-07 / CP-CLOSURE-WO-* parameters govern AMD-CM-17 Phase D timing) |
| CM OS v2.0 | RS OS v1.3 (RELATIONSHIP_STATE_CHANGED consumed for person-level history) |
| CM OS v2.0 | Recovery OS v1.2 (obligation carry on transfer; case closures for person-level aggregation) |
| CM OS v2.0 | ESR v2.3 (all CM OS events registered) |
| CM OS v2.0 | SPR v2.5 (CP-CM-01–30 registered: CP-CM-01–14 governance params added Jun 15 2026; CP-CM-15 A10 emission SLA; CP-CM-16 obligation expiry window; CP-CM-17–30 operational params renumbered from former CP-CM-01–14) |
| CM OS v2.0 | Payment OS (REFUND_FAILED with NO_UPI failure_reason; REFUND_EXECUTED/FAILED on obligation reactivation — build-phase interface) |

---

## §19 — PARAMETERS & THRESHOLDS

> ✅ **RECONCILIATION NOTE UPDATED (Jun 15 2026):** CP-CM-01–14 namespace conflict RESOLVED. The parameter IDs in this table (CP-CM-01–14) are now the **canonical SPR IDs** — SPR Section 7.0 was updated Jun 15 2026 to register these governance params as the authoritative CP-CM-01–14. Former SPR operational params that previously occupied these IDs have been renumbered: CP-CM-01–14 → CP-CM-17–30. Cross-OS refs updated (B2I OS: CP-CM-06→CP-CM-22; Recovery OS: CP-CM-08→CP-CM-24; RS OS: CP-CM-11→CP-CM-27). CP-CM-15 (A10 emission SLA 5 min) and CP-CM-OBLIGATION-EXPIRY-WINDOW (CP-CM-16, 365 days) unchanged. Engineers: **use IDs in this table — they now match SPR Section 7.0 exactly.** See `os-spr-reconciliation-map.md` Section 7 for full resolution record.

| Parameter ID | Name | Default | Range | Rationale |
|---|---|---|---|---|
| CP-CM-01 | Resolution confidence: MEDIUM threshold | TBD | Calibrate from operating data | Minimum evidence strength for MEDIUM resolution confidence |
| CP-CM-02 | Resolution confidence: HIGH threshold | TBD | Calibrate from operating data | Minimum evidence strength for HIGH resolution confidence |
| CP-CM-03 | Attribution confidence: HIGH threshold for negative trust signals | TBD | Must exceed CP-CM-02 | Harm-weighted gate (CM-2) |
| CP-CM-04 | Never-booked dormancy window | TBD days | 90-365 days | CM-8 Lifecycle-class sub-clause; founder/legal pending |
| CP-CM-05 | Phone re-bind verification: HIGH bar specification | Aadhaar eKYC / OTP or equivalent | Must meet CM-2 HIGH | V1 hardening requirement (G4) |
| CP-CM-06 | Stale binding: release delay | Immediate on re-bind | N/A | CM-2 Stale-Binding-Release Sub-Clause |
| CP-CM-07 | Merge reversal: consumer notification SLA | TBD hours | 1-24h | CM-15 correction propagation |
| CP-CM-08 | Dispute: freeze-on-enforcement SLA | Immediate on dispute filing | N/A | CM-15 |
| CP-CM-09 | Extraction rule: revalidation cadence | 90 days | 60-180 days | CM-12 rule-set freshness |
| CP-CM-10 | Audit: resolution correctness sample size | TBD per quarter | Minimum 5% of operations | §11.1 |
| CP-CM-11 | Audit: observable-substrate compliance sample size | TBD per quarter | Minimum 5% of stored items | §11.1 |
| CP-CM-12 | Connection-anchored reconciliation: verification requirements | Netbox match + OTP or equivalent | Must meet HIGH | §4.6 |
| CP-CM-13 | Obligation ledger: dormant-to-active reactivation trigger | Any customer contact | N/A | CM-9 |
| CP-CM-14 | DPDP: data-access request response SLA | TBD days | Per regulatory requirement | G3, CM-15 |
| **CP-CM-15** | **IDENTITY_RESOLUTION_COMPLETED (A10) emission SLA** | **5 minutes** | **2-10 minutes** | ***(v1.1 — AMD-CM-16)* Maximum time from INSTALL_COMPLETED (or identity resolution trigger) to A10 emission. Governed by tightest consumer SLA (B2I + Continuity = 5min). Breach = FM-CM-08. Maps to SPR CP-CM-15.** |
| **CP-CM-OBLIGATION-EXPIRY-WINDOW** | **Obligation expiry window for non-FINANCIAL obligations** | **365 days** | **180-730 days** | ***(v1.2 — AMD-CM-18)* Maximum age before VALUE_PRESERVATION and RESTORATIVE obligations may expire without re-activation on re-entry. FINANCIAL obligations NEVER expire regardless of this parameter (P9). Status: CALIBRATION — set at 365 days pending operating data. Maps to SPR CP-CM-16.** |
| **CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN** | **Provisional SI purge cooldown** | **7 days (proposed)** | **1–30 days** | ***(v2.1 — AMD-CM-19)* Time a PROVISIONAL `service_instance` may remain un-adopted (no `BOOKING_FINAL_INTENT_CAPTURED`) before CM OS purges it via `SERVICE_INSTANCE_PURGED`. The cooldown clock (re)starts on SI mint and on checkout-page load. `customer_id` persists; the SI re-mints on next intent. Status: CALIBRATION — default 7 days pending operating data. Maps to SPR CP-CM-31 (alias CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN).** |

---

## §18b — VERSION HISTORY ADDENDUM (v2.1)

| Version | Date | Key Changes |
|---|---|---|
| **v2.1** | **July 1, 2026** | **SI-mint-at-identity (AMD-CM-19).** CM OS gains authority to mint the `service_instance_id` (new `PROVISIONAL` state) at OTP verification — previously B2I created it at `BOOKING_FINAL_INTENT_CAPTURED`. §2.1 (+items 14–15), §2.3 (boundary model rows), §4.1 (role table + SI lifecycle boundary + product_id stamp at mint), §5.2 (mint / purge / adoption operations), §6.1 (evidence-source table: B2I OS W1 marked deprecated, new CM OS self row for SERVICE_INSTANCE_CREATED/PURGED, re-entry-detection trigger corrected from INSTALL_COMPLETED to OTP verification), §8.2 (new events `SERVICE_INSTANCE_CREATED`, `SERVICE_INSTANCE_PURGED`; `CUSTOMER_REENTRY_INITIATED` (A8) contract revised — mint timing, consumer list, trigger), §8.6 (re-entry trigger corrected to match §6.1), §9.1 (+outputs 15–16), §9.3/§18 (B2I OS dependency bumped v3.2→v5.1), §12 (INV-CM-26 trigger corrected, INV-CM-27–30 added), §19 (`CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN`). Provisional SIs never count as active; un-adopted provisional SIs are purged after the cooldown (reset on mint + checkout-load); ownership transfers to B2I OS on `BOOKING_FINAL_INTENT_CAPTURED`. **Re-entry detection trigger corrected same date:** the pre-existing INSTALL_COMPLETED-based trigger (v1.2, AMD-CM-18) was never internally coherent with A8's own consumer obligations (B2I surfacing obligations / applying returning-customer framing from the start of booking) — moved to OTP verification, the same moment CM OS mints the PROVISIONAL SI for any customer. Companion: B2I OS v5.1 (INV-B2I-14 amended — adopt-not-create); ESR (two new events); SPR (new param). *(Jul 1 2026: filename bumped to `wiom-cust-customer-management-os-v2.1-locked-20260701.md`, per repo Rule 4 — version numbers stay in filenames. Supersedes `v2.0-locked-20260615.md`.)* |
| **v2.1 addendum** | **July 1, 2026** | **Readiness-eval fixes (Akash Sharma eval, 2026-06-18) — 3 of 4 product-tagged gaps addressed:** **G9 resolved** — §6.1 Recovery OS row updated: `CASE_SLA_BREACHED` (A16) `obligation_ledger.amount` computation now specified per tier (T1/T2 flat credit via new `CP-REC-SLA-CREDIT-AMOUNT`; T3/T4 add pro-rata reusing the existing D-P05 methodology; T5 unaffected, already used the full D-P05 rate card). New param registered in Recovery OS v3.0 §19 and SPR v2.14 — value itself is TBD/CALIBRATION, a separate pending product pricing call, but the spec no longer has a silent gap. **G13b resolved** — §14.2 Migration Rule: added one clarifying rule — `resolution_basis` for a migrated customer_id reverts to normal (`REENTRY_RECOGNITION`) after their first re-entry; migration origin does not persist as a special case. **V1 resolved** — §9.2 new subsection 9.2.1 adds the canonical `obligation_ledger.status` enum (`OPEN \| RESOLVED \| WRITTEN_OFF \| REACTIVATED`) that this spec had never formally defined; the never-defined synonyms `PENDING`/`CARRIED` (used in §8.6 step 1 and INV-CM-26 since v1.2) are retired in favor of the canonical values. **V6 already resolved** — by the AMD-CM-19 re-entry trigger fix above (no separate action needed). |

---

*End of Customer Management OS v2.1 — LOCKED*
*Consolidated June 15, 2026. Single source of truth. Do not read v1.0–v1.3 for spec content — use this file.*
*CM OS remembers what Wiom observed and resolves who someone is at honest confidence — and is forbidden from manufacturing the rest. Honest observability over fake certainty.*
