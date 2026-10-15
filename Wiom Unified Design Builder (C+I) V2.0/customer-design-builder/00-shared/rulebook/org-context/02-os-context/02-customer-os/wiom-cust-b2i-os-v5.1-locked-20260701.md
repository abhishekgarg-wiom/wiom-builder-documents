# WIOM CUSTOMER SYSTEM
# BOOKING-TO-INSTALL OS
## Version 5.1 — LOCKED

**v5.1 (July 1, 2026 — AMD-B2I-SI-MINT):** SI-mint-at-identity change. The `service_instance_id` is now **minted by CM OS at OTP verification** (in a `PROVISIONAL` state), not created by B2I at `BOOKING_FINAL_INTENT_CAPTURED`. B2I OS now **adopts** an existing PROVISIONAL SI at `BOOKING_FINAL_INTENT_CAPTURED` (enters S0/S1). **INV-B2I-14 amended** (create → adopt); §4.1 updated; B2I now consumes `SERVICE_INSTANCE_CREATED` and `SERVICE_INSTANCE_PURGED` (CM OS emitter). Companion: CM OS v2.1 (AMD-CM-19), ESR (two new events), SPR (`CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN`). No change to states S0–S15, outcomes, or downstream behaviour after adoption.

**v3.0 (May 2026):** Reformatted from v2.0 into CSP-side OS format (§1-§19 + Appendices). Extracted coded invariants, trade-offs, assumptions, failure modes, parameterized values.

**v3.1 amendments (May 18, 2026):** (1) §8 Interface Contract strengthened with per-event semantic contracts (semantic guarantee, idempotency, versioning, replay, invalidation). (2) §11 Metrics split into business outcome metric vs OS integrity metric (integrity governs, outcome validates). (3) §12 INV-B2I-04 sharpened: "unknown" prohibited as lazy bucket; "system — truth indeterminate" permitted as governed outcome after investigation. (4) §17 Deferred decisions severity-ranked (build-blocking / launch-blocking / post-launch tunable / future-OS). (5) §6 renamed to "Facts, Signals & Decision Inputs" per template standardization.

**v3.2 amendments (June 8, 2026 — Roll-in, Gate A GO):** (1) §4.1: four-tier entity hierarchy (AMD-EH) + product_id = HOME_INTERNET (AMD-EH-05). (2) §4.3: returning-customer framing obligation (AMD-CON-15 B2I side). (3) §4.4: obligation carry at new SI creation (AMD-REC-06 B2I side). (4) §8.1: four new consumed events — CUSTOMER_REENTRY_INITIATED (A8), IDENTITY_RESOLUTION_COMPLETED (A10/I-CM-IDN-01), ACTIVATION_WATCHDOG_ALERT (P7/AMD-ESR-03), OBLIGATION_REACTIVATION_REQUIRED (P5/AMD-ESR-02). (5) §8.2: two new emitted events — TRANSFER_COMPLETED (A17 shell) and TRANSFER_CANCELLED (A18 shell). (6) BOOKING_CREATED payload: product_id + customer_id added (version 1.1). (7) INSTALL_COMPLETED: consumer list updated (Continuity OS replaces Recharge OS; clock note per D-011). (8) INV-B2I-21 through INV-B2I-25 added. (9) §19: CP-CM-22 and CP-B2I-WATCHDOG-RESPONSE-SLA added.

**v3.3 amendments (June 12, 2026 — rename pass):** Exit→Closure cascade applied throughout: EXIT_HANDOFF → CLOSURE_HANDOFF; Exit OS → Closure OS; S15 state name updated. No logic changes.

**v4.0 (June 15, 2026 — consolidation + registry alignment):** Single self-contained document merging v3.1 (base) + v3.2 (Gate A GO roll-in) + v3.3 (rename pass). All sections fully in-line; no "see v3.1" references. §18 version history complete. Cross-OS dependencies updated. Authoring errors in v3.3 corrected. ESR v2.3 Step 4A: 9 §8 fixes. RR v2.3 Step 4B: 3 §8 fixes. SPR v2.5 Step 4C: §19 parameter namespace resolution — all 29 B2I OS params fully registered in SPR v2.5 Section 1.

**v5.0 (June 22, 2026 — boundary test cleanup):** OS boundary test applied to §5 (states) and §4.1 (schema) per `os-boundary-test-standard-process.md`. 8 states failed Level 1 (4-gate test) and removed from OS spec: S2, S3, S4, S6, S7, S9, S11, S12. 8 states retained as named OS states: S0, S1, S5, S8, S10, S13, S14, S15. S0 (Details Pending) was initially marked FAIL in the boundary test but reinstated by Adit (June 22 2026) — customer has paid and holds a real, action-required state before booking becomes actionable; this is customer truth that belongs in the OS. 8 schema fields failed Level 2B (architecture layer) and removed: install_contact_same_as_creator, install_contact_phone, slot_proposals, active_csp_id, active_technician_id, reroute_count, reschedule_count, escalation_attempts. 8 schema fields retained as canonical cross-OS truth. All governing principles (events §8, invariants §12, doctrines §2) unchanged. Reference sweep applied across §5.3–5.7, §8.2, §12, §15, §19. Removed items logged with full reasoning in `boundary test os/b2i-os-workflow-level-doc.md` — nothing removed without a trace.

---

## §1 — OBJECTIVE

The Booking-to-Install Customer OS governs customer-side truth from BOOKING_FINAL_INTENT_CAPTURED until the booking reaches one of three outcomes: install completed, dropped with attribution, or Closure OS handoff.

It governs the demand → active stock transition. Every successful install creates one unit of active stock; every failed install is failed stock creation with structured attribution.

**One-line lock:** B2I OS captures truth. It does not manufacture conversions.

**Governing objective:** Convert valid bookings (final intent captured; a booking fee is experiment-dependent) into successful installs by maintaining accurate customer-side truth, preserving recoverable demand, and preventing customer-side ambiguity from spilling into CSP-side execution.

**Business outcome metric:** Booking-to-install conversion rate (reported, validates).

**Governing OS integrity metric:** Attribution completeness + signal-grounding pass rate + CSP absorption reduction (governs OS health — see §11).

**Design priority:** (1) Improve customer truth → (2) Reduce CSP-side absorption → (3) Improve install conversion. Design for truth. Report on conversion. Integrity governs; conversion validates.

**Required mechanism checks (all four must hold):**
1. Every failed install carries clean structured attribution — no "unknown" bucket
2. CSP-side absorption load declines measurably
3. Every system inference is signal-grounded and auditable
4. Conversion improvement is real, not manufactured through pressure or auto-confirmation

**Kill test:** If after one cycle (4 weeks): failed-install attribution is still ambiguous AND CSP-side absorption has not declined → OS has failed. Diagnose, not patch.

---

## §2 — SCOPE & BOUNDARY

### 2.1 What This OS Does

1. Governs one Home Internet service instance from BOOKING_FINAL_INTENT_CAPTURED to terminal outcome
2. Captures install-contact truth before dispatch (who needs to be home)
3. Governs slot proposal → explicit customer confirmation (no auto-confirmation)
4. Implements propose-escalate-closure pattern for unresponsive customers
5. Enforces mandatory structured install-outcome recording by CSP/technician
6. Provides governed reschedule path from any active state
7. Manages booking reroute with ceiling and customer visibility
8. Enforces anti-limbo clocks on every state (no silent waiting)
9. Produces clean failure attribution (customer-truth / CSP-execution / system) on every drop
10. Enables support structured truth write-back with conflict flagging
11. Extracts priority dark data from chat (reschedule intent, status queries)
12. Produces profile attributes consumed by downstream OSes
13. Maintains canonical truth across all surfaces (C1 enforcement)
14. *(v3.2)* Manages service transfer booking (new SI at new address) and emits TRANSFER_COMPLETED / TRANSFER_CANCELLED
15. *(v3.2)* Applies fast-track reactivation path for returning customers with custody_state = HARDWARE_PENDING_PICKUP

### 2.2 What This OS Does NOT Do

- Maximize raw bookings or reduce cancellations at any cost
- Govern pre-booking demand generation or app-to-booking conversion
- Compensate for broken service quality through communication alone
- Solve all CSP execution quality problems directly (companion CSP Execution Contract)
- Govern active-service continuity, recharge, retention, or re-entry
- Build full multi-service customer operating system in v1
- Infer customer truth where it can instead be captured directly
- Treat customer silence as consent, agreement, or confirmation
- Improve conversion through brute-force reminders, pressure, or opaque nudging
- Govern Wiom Net (no physical installation journey)
- Name or govern execution-layer states (CSP matching, escalation channel sequences, technician dispatch, reroute holding) — those belong in the execution layer, governed by the invariants in §12

### 2.3 Boundary Invariants

- May only govern service instances whose final booking intent has been captured (BOOKING_FINAL_INTENT_CAPTURED received) — a booking fee is optional/experiment-dependent, not required for this gate
- May not progress service instance to install attempt without resolved install-contact
- May not confirm a slot without explicit customer action (Resolution #6)
- Must produce structured attribution on every terminal drop — no "unknown" bucket
- Must preserve service instance history through terminal states for downstream OS consumption
- Pre-booking signals captured for future Onboarding/Qualification OS but not governed here

---

## §3 — CONSTITUTION IMPLEMENTATION

This OS must satisfy all four Customer Constitution invariants (C1-C4). Each maps to specific OS behaviors.

| Constitution Rule | How This OS Implements It |
|---|---|
| C1 — Canonical Customer Truth | Install-contact truth, slot confirmation status, install outcome must be identical across customer app, CSP app, support tool, ops dashboard. Divergence flagged and resolved per §10. Dark data extracted and written to canonical store. |
| C2 — System-Owned Failure | CSP no-show, technician refusal, system delay, reroute-caused waiting are Wiom-side failures — customer bears no consequences. Auto-confirmation eliminated (violated C2 by penalizing customer for silence). Refund or restorative action when Wiom-side failure leads to termination. |
| C3 — Restorative Recovery | Mandatory structured outcome recording triggers recovery paths. Reschedule path IS the recovery mechanism for temporary constraints. Anti-limbo clocks ensure system acts rather than drifts. Install-contact mismatch triggers re-coordination, not cancellation. |
| C4 — Clarity of State | ~70% of chat = "kab lagega" — most violated invariant today. Customer must know: booking alive, slot proposed, slot confirmed, technician assigned, technician en route, install succeeded/failed + what's next. Reroute visible. Propose-escalate-closure gives explicit options at every stage. |

---

## §4 — GOVERNED ENTITY

### 4.1 Service Instance — Four-Tier Entity Hierarchy *(v3.2 amendment — AMD-EH)*

The governed entity is one Home Internet service instance. *(v5.1 — AMD-B2I-SI-MINT)* The SI is **minted by CM OS at OTP verification** in a `PROVISIONAL` state (AMD-CM-19); **B2I OS adopts it at `BOOKING_FINAL_INTENT_CAPTURED`** and moves it through the OS state machine (S0 onward) to terminal. B2I does not create the SI; it adopts an existing one. One entity, continuous lifecycle. *(Supersedes the earlier "created at BOOKING_FINAL_INTENT_CAPTURED" model of Locked Resolution #3.)*

**Four-tier entity hierarchy (AMD-EH — mandatory for all OS specs v1.1+):**

```
customer_id (person — permanent, survives all service changes)
  └── service_instance_id (contract — one per service relationship)
        └── connection_id (physical delivery channel — changes per Continuity Doctrine)
              └── netbox_id (specific hardware — changes on replacement)
```

- `customer_id`: Person-level identifier. Created by CM OS on OTP verification. Never changes. Persists across exits and re-entries.
- `service_instance_id`: Governs one service relationship. *(v5.1 — AMD-B2I-SI-MINT)* Minted by CM OS at OTP in a `PROVISIONAL` state; **B2I OS adopts and owns it from `BOOKING_FINAL_INTENT_CAPTURED`** through its scope (it does not create it). Carries `customer_id` + `product_id` from mint.
- `connection_id`: Physical connection identifier. Assigned at install. Governed by CL OS. May change without resetting OS state (Connection Change Continuity Doctrine).
- `netbox_id`: Specific hardware unit. Changes on device replacement. Does not affect service_instance_id or customer_id.

**product_id attribute (AMD-EH-05):**
- Every service_instance carries `product_id` as a governed attribute.
- V1 value: `HOME_INTERNET` (all V1 service instances are home internet).
- B2I OS must set product_id = HOME_INTERNET on BOOKING_CREATED and carry it through all emitted events.
- product_id is immutable on a service_instance_id (cannot change from HOME_INTERNET to another product on same SI — requires new SI).

**Canonical fields on the service instance (cross-OS truth — governed by this spec):**

| Field | Type | Description |
|---|---|---|
| service_instance_id | UUID | Unique identifier |
| customer_id | UUID | Person-level identifier (links to entity hierarchy) |
| product_id | ENUM: HOME_INTERNET | Governed product attribute (AMD-EH-05, V1 = HOME_INTERNET) |
| creating_person_id | UUID | App user who booked and paid |
| current_state | ENUM: S1, S5, S8, S10, S13, S14, S15 | Current OS state |
| state_history | array[{state, timestamp, trigger}] | Timestamped log of all transitions |
| failure_attribution_bucket | ENUM: customer-truth/CSP-execution/system (nullable) | On terminal drops only |
| failure_reason_structured | string from defined list (nullable) | Structured reason per bucket |
| reroute_count | integer | Cumulative reroutes. Required payload on BOOKING_REROUTED (idempotency key) — consumed by Quality OS and TAS for severity assessment. |

**Note on internal tracking fields:** Fields governing install-contact capture, slot coordination, CSP assignment, technician assignment, reschedule count, and escalation logging are governed by the invariants in §12 and specified in the implementation/data layer. They do not appear in this spec because they do not cross OS boundaries — no other OS consumes them via event payload.

### 4.2 Creating Person

The app user who initiated the booking and paid. Primary governed actor. All app-native signals attributed to them.

**Delegation note (Resolution #2):** During install, creating person's account may be operated by a delegate (family member or technician via OTP). System treats these as creating-person signals. Tolerated for one-time physical events.

### 4.3 Install-Contact

The person who will be home for the install — phone number + same-or-different-from-creator flag (Resolution #4). NOT an architectural role. Dispatch prerequisite: service instance cannot progress to install attempt until install-contact is resolved (INV-B2I-02). How install-contact is captured and stored is an implementation decision governed by INV-B2I-02.

**Returning-customer framing obligation *(v3.2 — AMD-CON-15 B2I side; v5.1 — mint language corrected)***
When CUSTOMER_REENTRY_INITIATED is received for this customer_id (prior exit confirmed), B2I OS must apply returning-customer framing in all communications ("Welcome back to Wiom" NOT "Welcome to Wiom"). *(v5.1)* The fresh service_instance_id was minted PROVISIONAL by CM OS at the same OTP-verification moment A8 fires (AMD-CM-19) — B2I OS adopts it at `BOOKING_FINAL_INTENT_CAPTURED`, it does not create it. The service is fresh (new service_instance_id per D-012); the person is continuous. Framing is the only change — all OS mechanics remain identical.

### 4.4 Signal Architecture *(extended with obligation carry — AMD-REC-06 B2I side)*

**Four signal principles:**
1. Every signal is attributed (who, which service instance, when)
2. Capture over inference (direct truth > behavioral inference)
3. No primitive may be detached from signals
4. Machine-emitted > human-entered (cross-check, don't discard)

**Obligation carry at new SI adoption (AMD-REC-06; v5.1 — "creation" corrected to "adoption"):**
When a fresh service instance is adopted at `BOOKING_FINAL_INTENT_CAPTURED` for a returning customer (CUSTOMER_REENTRY_INITIATED already received at OTP, per §4.3), B2I OS must surface any carried obligations from the prior SI (sourced from OBLIGATION_SURFACED_AT_REENTRY or OBLIGATION_REACTIVATION_REQUIRED events). Obligations must be visible in the new SI setup context. B2I OS does NOT adjudicate obligations — it surfaces them for CM OS and Payment OS.

**10 signal sources, trust-ranked:**

| Rank | Source | Trust |
|---|---|---|
| 1 | Payment gateway | Highest — machine-verified, ungameable |
| 2 | Router/NetBox telemetry | High — machine-emitted |
| 3 | System-generated events | High — deterministic |
| 4 | Creating person (app) | High — authenticated |
| 5 | Technician (field) | Medium-high — direct observation |
| 6 | Support agent (structured) | Medium — human-entered, verified |
| 7 | CSP (relay) | Medium — often relayed, not direct |
| 8 | IVR/messaging vendors | Medium — machine but attribution broken |
| 9 | Chat content (extracted) | Low-medium — dark data, noisy |
| 10 | Logistics contact | Low — not governed entity |

**Signal categories:** A (Booking/setup, 10), B (Slot/escalation, 13), C (Coordination, 15), D (Outcome, 14), E (Dark data, 9), F (Deferred, 6). Total: 53 signals + 21 enrichment signals. Full mapping in Appendix A.

---

## §5 — STATES & TRANSITIONS

### 5.1 State Design Principles

1. A state earns its place — situation must have service instance sitting, waiting, with clear next action or timeout
2. One truth, one state — exactly one current state at any time, no parallel tracks
3. Every state has a clock — no state may exist without timeout or escalation rule
4. Terminal states are real terminals — no half-closed states
5. *(v5.0)* OS states are cross-OS truth only — states that other OSes need to know about. Execution-layer states (CSP matching, escalation channel sequences, technician dispatch, reroute holding) are governed by the invariants in §12 and managed in the execution layer. They do not appear in this state machine.

### 5.2 State Definitions

**8 states: 5 active + 3 terminal.**

| State | Meaning | Entry | Clock | Key rule |
|---|---|---|---|---|
| **S0** — Details Pending | Final booking intent captured (fee paid, when the experiment charges one); required booking details not yet submitted | BOOKING_FINAL_INTENT_CAPTURED, adopting the existing PROVISIONAL service_instance (minted by CM OS at OTP — v5.1) + details incomplete | First nudge at CP-B2I-15 → reminder sequence → closure proposal → drop at CP-B2I-16 | Customer must submit missing details before booking is actionable. No CSP assignment possible until S1 entered. Customer can cancel at any time (INV-B2I-06). |
| **S1** — Booking Created | Valid booking (final intent captured) with all details | BOOKING_FINAL_INTENT_CAPTURED, adopting the existing PROVISIONAL service_instance (minted by CM OS at OTP — v5.1) + details complete; OR S0 → details submitted | If no slot proposed within governed window → execution layer prompts install-contact and initiates CSP matching | OS actionable entry point — booking can proceed. |
| **S5** — Slot Proposed, Awaiting Customer | CSP assigned, slot proposed, customer notified | Install-contact resolved (INV-B2I-02 guard) + CSP assigned + slot proposed + notification sent | No response within CP-B2I-20 hours → escalation sequence → structured closure options → S13 if no response within CP-B2I-21 | Customer silence = escalation, never confirmation (INV-B2I-01). Execution layer governs the escalation channel sequence (CP-B2I-27). |
| **S8** — Slot Confirmed | Customer explicitly confirmed a slot | slot_confirmed_by_customer (explicit action only) | No install attempt within CP-B2I-22 hours → escalate | Only path to confirmation — INV-B2I-01. No auto-confirmation ever. |
| **S10** — Install Attempt In Progress | Technician has started attempt | install_attempt_started or reached_home | No outcome within CP-B2I-23 hours → csp_silence_timeout → escalate | Mandatory structured outcome recording (INV-B2I-03). Highest-stakes state — every outcome must be captured. |
| **S13** — Dropped with Attribution *(TERMINAL)* | Booking ended without install | Multiple paths | Terminal | Every drop carries attribution bucket + structured reason. No "unknown" bucket (INV-B2I-04). Handed to Closure OS. |
| **S14** — Install Completed *(TERMINAL)* | Service installed successfully | install_completed + verification | Terminal | Stock created. Profile attributes persisted. Transitions to Continuity OS. |
| **S15** — Closure OS Handoff *(TERMINAL)* | Terminated, requires downstream handling | S13 triggers exit, or customer requests cancellation | Terminal | Closure OS governs refund, closure, history preservation. |

### 5.3 State Transition Table

| From | To | Trigger | Guards |
|---|---|---|---|
| — | S0 | BOOKING_FINAL_INTENT_CAPTURED (adopts existing PROVISIONAL service_instance — v5.1) | Required booking details incomplete (any required field missing) |
| — | S1 | BOOKING_FINAL_INTENT_CAPTURED (adopts existing PROVISIONAL service_instance — v5.1) | All details complete — booking immediately actionable |
| S0 | S1 | All required details submitted by customer | Details complete — booking becomes actionable |
| S0 | S13 | Closure timeout (CP-B2I-16) | Full nudge + closure proposal sequence exhausted. No details submitted. Attribution: customer-truth. |
| S0 | S13 | booking_cancelled_by_customer | Universal cancellation right (INV-B2I-06) |
| S1 | S5 | Slot proposed to customer | Install-contact resolved (INV-B2I-02) + CSP assigned + slot proposed by CSP + customer notified. CSP matching, slot proposal, and notification managed by execution layer. |
| S1 | S13 | booking_cancelled_by_customer | Explicit action |
| S5 | S8 | slot_confirmed_by_customer | Explicit customer action only (INV-B2I-01). No auto-confirmation. |
| S5 | S5 | customer_requested_reschedule | INV-B2I-05 (universal reschedule right). Slot flow restarts. RESCHEDULE_REQUESTED event fires. New slot to be proposed. Subject to tolerance ceiling (INV-B2I-17). |
| S5 | S13 | booking_cancelled_by_customer | Explicit action |
| S5 | S13 | Escalation exhausted + final closure timeout (CP-B2I-21) | No customer response after full escalation sequence + structured closure options. Execution layer governs escalation channel sequence (CP-B2I-27) and timing (CP-B2I-20). |
| S8 | S10 | install_attempt_started or reached_home | Install day arrived |
| S8 | S5 | customer_requested_reschedule | INV-B2I-05. Before install attempt. Slot flow restarts. RESCHEDULE_REQUESTED event fires. Subject to tolerance ceiling (INV-B2I-17). |
| S8 | S13 | booking_cancelled_by_customer | Explicit action |
| S10 | S14 | install_completed | Verified by structured outcome + OTP/speed test/telemetry |
| S10 | S13 | Install failed: customer not available | Structured outcome recorded |
| S10 | S13 | Install failed: technical infeasibility | Structured outcome recorded |
| S10 | S13 | CSP silence timeout (CP-B2I-23) | No outcome recorded within governed window |
| S10 | S5 | customer_requested_reschedule | INV-B2I-05. On-site reschedule request. Slot flow restarts. Subject to tolerance ceiling (INV-B2I-17). |
| Any active (S0, S1, S5, S8, S10) | S13 | booking_cancelled_by_customer | Universal cancellation right (INV-B2I-06) |

### 5.4 Transition Integrity Rules

1. **No silent transitions.** Every transition produces at least one notification or logged event.
2. **No backward transitions without reason.** S8 moves forward to S10, to S5 on reschedule (slot flow restart), or terminal S13. Slot flow restart (S8→S5, S10→S5) is not a backward transition — it is a governed right (INV-B2I-05) that restarts the slot proposal flow.
3. **Reschedule and cancellation are universal.** Cancellation: from any active state (S0, S1, S5, S8, S10), customer can cancel → S13 (INV-B2I-06). Reschedule: from any active state with a slot in play (S1, S5, S8, S10), customer can reschedule → S5 (slot flow restarts, INV-B2I-05). S0 is excluded from reschedule — no slot has been proposed. Both are rights, not permissions. Reschedule subject to tolerance ceiling (INV-B2I-17).
4. **Invalid transitions blocked, not ignored.** Logged as invalid attempts — may indicate system bug or truth divergence.

### 5.5 State Ownership Matrix

| State | Created by | Can update | Can close | Visible to | Customer acknowledgment required | Timeout/escalation |
|---|---|---|---|---|---|---|
| S0 | System | Customer, support | Customer or system timeout | Customer, support, ops | Yes — details submission required | First nudge at CP-B2I-15 → reminder sequence → closure proposal → S13 at CP-B2I-16 |
| S1 | System | System | System (→ S5) | Customer, support, ops | No | Execution layer handles install-contact capture and CSP matching within governed window |
| S5 | CSP/system | Creating person | Creating person or system timeout | Customer, support, CSP, ops | Yes — response required | Escalation timeout (CP-B2I-20) → escalation sequence → structured closure → S13 |
| S8 | Creating person | System | System (→ S10) | Customer, support, CSP, ops | No | No install attempt within CP-B2I-22 → escalate |
| S10 | Technician/CSP | Technician/CSP | Technician/CSP mandatory outcome | Customer, support, CSP, ops | Yes — mandatory outcome | No outcome → silence timeout (CP-B2I-23) |
| S13 | System | Support (enrich) | Terminal | Customer, support, ops | No | Terminal → Closure OS |
| S14 | Technician/system | System (→ Active) | Terminal | Customer, support, CSP, ops | No | Terminal → Continuity OS |
| S15 | System | Closure OS | Closure OS | Customer (closure comms), support, ops | No | Closure OS takes over |

### 5.6 States Where Truth Divergence May Occur

| State | Typical divergence | Resolution owner | SLA |
|---|---|---|---|
| S10 | CSP outcome vs customer-reported outcome | Ops/quality | 24h |
| S13 | Attribution bucket contested | Ops/quality | 24h |

### 5.7 State Summary Diagram

```
BOOKING_FINAL_INTENT_CAPTURED + details INCOMPLETE          BOOKING_FINAL_INTENT_CAPTURED + details COMPLETE
        ↓                                               ↓
S0 — Details Pending ──────────────────────────→ S1 — Booking Created
        ↓ (details submitted)                          ↓ (install-contact resolved, CSP assigned, slot proposed)
        ↓ (timeout → S13)                              ↓ [Execution layer: install-contact capture → CSP matching → slot proposal]
                                               S5 — Slot Proposed, Awaiting Customer
                                                       ↓ (explicit confirmation)    ↓ (escalation exhausted + timeout)
                                               S8 — Slot Confirmed               S13 — Dropped with Attribution
                                                       ↓ (install attempt started)        ↓
                                               S10 — Install Attempt In Progress  S15 — Closure OS Handoff
                                                       ↓                    ↓
                                               S14 — Install           S13 — Dropped
                                                    Completed          with Attribution
                                                                              ↓
                                                                       S15 — Closure OS
                                                                            Handoff

Universal cancellation right (any active state — S0, S1, S5, S8, S10):
  → S13 on booking_cancelled_by_customer (INV-B2I-06)

Universal reschedule right (any active state with slot in play — S1, S5, S8, S10):
  → S5 on customer_requested_reschedule (INV-B2I-05, slot flow restarts, subject to INV-B2I-17)
  Note: S0 excluded from reschedule — no slot has been proposed yet.

Execution layer (governed by invariants, not named OS states):
  S0 → S1:  Nudge sequence → details capture — INV-B2I-07, CP-B2I-15/16
  S1 → S5:  Install-contact capture → CSP matching → slot proposal — INV-B2I-02, CP-B2I-17/18/19
  S5 → S5:  Escalation channel sequence — INV-B2I-01, CP-B2I-20/27
  S5 → S13: Structured closure options → final timeout — CP-B2I-21
  S8 → S10: Technician dispatch — INV-B2I-02
  Reroute:  CSP silence → new CSP assignment — INV-B2I-16, CP-B2I-24
```

---

## §6 — FACTS, SIGNALS & DECISION INPUTS

### 6.1 Facts Model

Facts are non-inferential, signal-derived representations. Three types: point-in-time facts (from individual signals), behavioral patterns (computed from accumulated signals), derived facts (computed by combining signals + rules). Facts describe what the system observably knows — not what it infers.

**Discipline rule:** Facts must remain descriptive. "Customer asked about pricing 3 times" is a fact. "Customer doesn't trust Wiom" is an inference (Belief primitive). If facts produce conclusions that sound like primitive assessments, the layer is eating the primitive layer.

### 6.2 Signal Processing Model

**Two write paths into canonical store:**

| Path | When | Processing |
|---|---|---|
| Transition writes (synchronous) | Transition-triggering signal arrives | State machine evaluates guards, executes transition, writes new state atomically |
| Enrichment writes (asynchronous) | Non-transition signal arrives | Pipeline writes to canonical store as fact update. No state transition. Available at next transition evaluation. |

**Four categories of non-transition signals:** Fact enrichment (12 signals), Primitive inference inputs (5), Profile attribute inputs (4), Metric-only (3). All stored identically — consumers differ.

**Primitive inference timing for v1:** Recomputed at transition boundaries, not continuously. State machine reads latest facts (including new enrichment signals) before executing transition.

### 6.3 Primitive Handling

Three primitives: Constraint (primary), Intent (primary), Belief (conditional — kill condition applies).

**Constraint** — what is currently limiting forward motion. Directly observable. Types: availability, payment, information, external, system. Updated on new signal indicating blocker appeared/changed/resolved. NOT inferred from silence.

**Intent** — current forward-motion vector. Derived from observed behavior. Slot confirmation = strong forward. No response after full escalation = weakening. Status queries ("kab lagega") = forward intent frustrated by C4 violation, NOT intent decay. Auto-confirmed slots are NOT intent signals (Resolution #6). Intent decays over time in absence of forward signals (rate parameterized as CP-B2I-26).

**Belief** (conditional) — customer's current model of Wiom (understanding + trust). Earned v1 status through two decision points:
- DP1: Should system proactively clarify process/pricing before dispatch? (From chat signals: pricing confusion, repeated pricing questions)
- DP2: Should system escalate recovery effort after failed install? (From chat signals: trust collapse, CSP rejection reported, refund anxiety)

**Belief kill condition:** If DP1 and DP2 cannot be implemented with auditable signal logic (chat extraction not feasible, signal density too low) → Belief dropped. OS operates on Constraint + Intent only. DP1 falls back to standard clarity communication to all. DP2 falls back to escalate all 2+ attempt failures. Planned degradation, not failure.

### 6.4 Profile Domain Attributes Produced

| Attribute | Domain | Source | v1 status |
|---|---|---|---|
| slot_response_latency | Behavioral | Signal computation | Captured for later |
| channel_responsiveness | Behavioral | Escalation outcome log | Required in v1 |
| install_contact_pattern | Behavioral | Direct capture | Required in v1 |
| booking_outcome_history | Recovery/Trust | OS output | Required in v1 |
| trust_signal_history | Recovery/Trust | Dark data extraction | Captured for later |
| preferred_channel | Preference | Behavioral computation or explicit | Captured for later |

All attributes carry five metadata fields: value, source, timestamp, confidence, explicit/inferred.

---

## §7 — PERSONALIZATION CONTRACT

### 7.1 v1 — Implement Now

| Decision | Parameter | Default | Personalized range | Profile input |
|---|---|---|---|---|
| Customer response window | CP-B2I-20 | 48 hours | 24h-72h (3x typical response latency) | slot_response_latency |
| Channel sequence | CP-B2I-27 | WhatsApp → IVR → Push | Reorder by highest-response channel | channel_responsiveness |
| Communication language | CP-B2I-28 | Hindi | Match app setting | language_preference |

### 7.2 Designed For — Later

Closure proposal timing, recovery effort after failure, reschedule tolerance, intent decay rate, proactive clarity trigger. Activate when profile data is sufficient.

### 7.3 Must NOT Personalize

- Slot confirmation mode — always explicit (Resolution #6)
- Failure attribution bucket — always signal-grounded
- State visibility / C4 compliance — every customer informed equally
- Whether silence counts as consent — never
- Refund/restorative action eligibility — policy-driven (C3)
- Mandatory outcome recording — always required
- Support write-back permission — always permitted (Resolution #5)
- Constitutional protections (C1-C4) — same for all

### 7.4 Audit Rule

Before any personalized behavior activates, six-question gate must pass: (1) What decision? (2) What signals? (3) Explicit or inferred? (4) Constitution limits? (5) How audited? (6) What metric improves? If any answer weak → fall back to default.

---

## §8 — INTERFACE CONTRACT

### 8.1 Reads-From *(v3.2: four new events added)*

| Source OS | Event (canonical) | What B2I uses it for |
|---|---|---|
| Payment / booking service | BOOKING_FINAL_INTENT_CAPTURED | ***(v5.1 — AMD-B2I-SI-MINT; renamed from BOOKING_FEE_PAID 1 Jul 2026)* SI adoption trigger.** Marks the customer's **final booking intent**. On receipt, **adopt** the existing PROVISIONAL SI (minted by CM OS at OTP) into S0 or S1 per the details guard. B2I no longer *creates* the SI here — it adopts one that already exists. A **booking fee is one experiment-dependent form** of final intent — carried as the optional `booking_fee` field; some booking-flow experiments charge no fee (no `booking_fee`, no money moved). |
| Payment OS | INSTALL_PAYMENT_COMPLETED / FAILED | Constraint detection — payment blocker |
| CL OS v1.1 | RECHARGE_STATE_CHANGED | Relevant if first recharge before install |
| CAEO v1.0 | ENTITLEMENT_STATE_CHANGED | If customer has other active services |
| Quality OS | COMPOSITE_QUALITY_STATE | Area quality context for install failure diagnosis |
| Quality OS | CSP_QUALITY_TIER | Reroute prioritization |
| TAS v2.2 | CSP_ASSIGNED / TECHNICIAN_ASSIGNED | CSP and technician assignment for service instance |
| **CM OS** | **CUSTOMER_REENTRY_INITIATED (A8)** | ***(v3.2; v5.1 amended)* Returning customer identified. A fresh PROVISIONAL SI is minted by CM OS at OTP (B2I adopts it at `BOOKING_FINAL_INTENT_CAPTURED`; B2I no longer creates it). If custody_state = HARDWARE_PENDING_PICKUP → fast-track reactivation path (AMD-C7-01 + AMD-FS-10). Apply returning-customer framing (§4.3).** |
| **CM OS** | **IDENTITY_RESOLUTION_COMPLETED (A10)** | ***(v3.2 — I-CM-IDN-01, AMD-CM-16)* B2I OS must update service_instance ↔ customer_id binding within 5 min (MANDATORY, SLA = CP-CM-22). LOW confidence resolution → pause booking, request identity re-verification. MEDIUM/HIGH → continue with updated identity reference, no booking restart. DEVICE_REPLACED does NOT trigger identity propagation — Continuity Doctrine applies to connection change only.** |
| **Continuity OS** | **ACTIVATION_WATCHDOG_ALERT (P7)** | ***(v3.2 — AMD-ESR-03)* MANDATORY consumer. On receipt: investigate activation failure. Determine if supply-side or customer-side. Act within CP-B2I-29.** |
| **CM OS / Payment OS** | **OBLIGATION_REACTIVATION_REQUIRED (P5)** | ***(v3.2 — AMD-ESR-02)* INFORMATIONAL consumer. Surface carried obligations from prior SI in re-entry booking flow per D0.21. Do NOT adjudicate — surface only.** |
| **CM OS** | **OBLIGATION_SURFACED_AT_REENTRY (A9)** | **INFORMATIONAL consumer. When returning customer has undischarged obligations from prior SI, surface in new SI setup context per INV-B2I-23. Do NOT block install. Do NOT adjudicate. (ESR A9 Step 4B gap — Jun 15 2026)** |
| **CM OS** | **SERVICE_TRANSFER_REQUESTED (A4)** | **MANDATORY consumer. On receipt, initiate new booking at new_address as part of the service transfer flow. Sets context for eventual TRANSFER_COMPLETED or TRANSFER_CANCELLED emission. (ESR A4 Step 4B gap — Jun 15 2026)** |
| **Continuity OS** | **CONTINUITY_STATE_CHANGED** | **INFORMATIONAL consumer. Re-entry context — B2I OS may use continuity state snapshot when processing returning customer flows. (ESR event 19 Step 4B gap — Jun 15 2026)** |
| **CM OS** | **SERVICE_INSTANCE_CREATED** | ***(v5.1 — AMD-B2I-SI-MINT)* MANDATORY consumer. A PROVISIONAL SI has been minted at OTP (carries customer_id + product_id). B2I tracks it and adopts it into S0/S1 on `BOOKING_FINAL_INTENT_CAPTURED`. B2I does NOT enter any S-state on this event alone (PROVISIONAL is pre-S0 and not active).** |
| **CM OS** | **SERVICE_INSTANCE_PURGED** | ***(v5.1 — AMD-B2I-SI-MINT)* MANDATORY consumer. A tracked PROVISIONAL SI was purged (never adopted; intent timeout). Drop any tracked pre-adoption state for that SI; no S-state was ever entered. Distinct from BOOKING_DROPPED, which applies post-adoption (and from the now-DEPRECATED WORK_ORDER_CANCELLED — see §8.2).** |

### 8.2 Writes-To (Semantic Event Contracts)

Each emitted event carries a full semantic contract. This is the ESR extraction base.

**BOOKING_CREATED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS (Customer Booking Service) |
| Semantic guarantee | A valid booking exists with all required details (final booking intent captured; a booking fee is experiment-dependent). This service instance is now governed by B2I OS. Downstream systems may begin consuming this entity. |
| Idempotency key | service_instance_id (one BOOKING_CREATED per service instance, ever) |
| Version | 1.1 (v3.2: product_id and customer_id added to required payload) |
| Replay behavior | Safe to replay — creates only if not exists. Duplicate ignored. |
| Invalidation event | BOOKING_DROPPED (same service_instance_id) |
| Required payload | service_instance_id, customer_id, product_id (= HOME_INTERNET), creating_person_id, address, ssid, created_at |
| Optional payload | install_contact_phone, install_contact_same_as_creator |

**SLOT_CONFIRMED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS |
| Semantic guarantee | Customer has EXPLICITLY confirmed this slot through deliberate app action. This is NOT auto-confirmed. This is NOT system-inferred. Consumers can trust this as genuine customer commitment. |
| Idempotency key | service_instance_id + slot_datetime |
| Version | 1.0 |
| Replay behavior | Safe — idempotent per key. |
| Invalidation event | RESCHEDULE_REQUESTED (same service_instance_id) |
| Required payload | service_instance_id, csp_id, slot_datetime, confirmation_mode (always "customer-confirmed") |
| Optional payload | confirmed_at, response_latency_hours |
| Consumer list | TAS (dispatch trigger), CSP App (CSP visibility), Relationship-State OS (profile: slot_response_latency), Analytics |

**INSTALL_COMPLETED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS |
| Semantic guarantee | Service is installed and verified. This service instance is now ACTIVE stock. Downstream OSes (Continuity, SQ Driver) may begin governing this entity. This event fires exactly once per service instance. Note: entitlement clock starts at POST_ACTIVATION_VERIFIED, not INSTALL_COMPLETED (D-011). |
| Idempotency key | service_instance_id (one INSTALL_COMPLETED per service instance, ever) |
| Version | 1.0 |
| Replay behavior | Safe — creates active state only if not already active. |
| Invalidation event | None — terminal, irreversible. |
| Required payload | service_instance_id, verified_by (OTP/speed_test/telemetry), completed_at |
| Optional payload | speed_test_result, technician_id, csp_id |
| Consumer list | Continuity OS (seeds monitoring start; clock starts on POST_ACTIVATION_VERIFIED per D-011), SQ Driver (SI registration; monitoring starts on POST_ACTIVATION_VERIFIED per D-011), CL OS (connection lifecycle), Relationship-State OS (profile seed), CM OS (MANDATORY — trigger IDENTITY_RESOLUTION_COMPLETED (A10) emission within CP-CM-22 SLA; link service_instance_id to customer_id in person-level records per AMD-CM-16, INV-CM-22), Analytics (INFORMATIONAL — record install event) |

**BOOKING_DROPPED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS |
| Semantic guarantee | This booking has ended without successful install. Attribution is structured and governed — consumers can trust the attribution bucket as system-verified (or explicitly marked "truth indeterminate" if unresolvable). *(v5.1 — AMD-B2I-SI-MINT)* Also the sole path for provisioning/work-order-side cancellations post-adoption — see reason codes below and the retired WORK_ORDER_CANCELLED (W1) entry. |
| Idempotency key | service_instance_id (one BOOKING_DROPPED per service instance, ever) |
| Version | 1.1 *(v5.1 — reason_structured enum extended with former-W1 reason codes)* |
| Replay behavior | Safe — terminal event, idempotent. |
| Invalidation event | None — terminal, irreversible. |
| Required payload | service_instance_id, attribution_bucket (customer-truth / CSP-execution / system), reason_structured, dropped_at |
| reason_structured — work-order-side codes *(v5.1, ported from retired W1)* | `CUSTOMER_REQUESTED` (attribution: customer-truth), `ADDRESS_NOT_SERVICEABLE` (attribution: system), `SLOT_UNAVAILABLE` (attribution: system), `CSP_DECLINED` (attribution: CSP-execution), `PAYMENT_FAILED` (attribution: customer-truth, unless machine evidence shows a system-side payment fault), `DUPLICATE_BOOKING` (attribution: system) — plus the pre-existing customer-journey reason set (unchanged). |
| Optional payload | last_known_state, escalation_log, support_divergence_flag, work_order_id (when the drop originates from a provisioning-side cancellation) |
| Consumer list | Closure OS (refund trigger, history preservation), Quality OS (if attribution = CSP-execution), Analytics, Recovery OS (MANDATORY — install-failure recovery trigger per Recovery OS v1.3 §8.1; conditional on attribution = CSP-execution or system, per existing rule — a customer-truth drop such as CUSTOMER_REQUESTED does not open a recovery case), CM OS (EXPECTED — service_instance linking and booking outcome tracking per CM OS v2.1 §6.1), RS OS (INFORMATIONAL *(v5.1)* — clear any OPTIONAL scoring-pool seed created at BOOKING_CREATED; matches the tier of that original seed) |
| Note on former W1 scope *(v5.1)* | SQ Driver, Continuity OS, and ARR OS do not need a consumer row here: none of them track a pre-S14 service_instance under either the old or new model (SQ Driver/Continuity OS begin at POST_ACTIVATION_VERIFIED; ARR OS cases require an active classified SI). W1's MANDATORY rows to those three OSes were already no-ops by the time they'd fire — nothing to clean up. |

**CSP_SILENCE_TIMEOUT**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS (timer service) |
| Semantic guarantee | CSP was assigned an obligation (propose slot / record outcome) and failed to act within the governed window. This is a compliance failure signal. |
| Idempotency key | service_instance_id + state_at_timeout + timeout_timestamp |
| Version | 1.0 |
| Replay behavior | Safe — idempotent per key. |
| Invalidation event | None — historical fact. |
| Required payload | service_instance_id, state_at_timeout, csp_id, timeout_duration_hours, timed_out_at |
| Optional payload | — |
| Consumer list | Quality OS (CSP compliance signal), TAS (reroute trigger) |
| Note on state_at_timeout | Valid OS state values: S5 (CSP failed to propose after assignment), S8 (CSP failed to dispatch after confirmation), S10 (CSP/technician failed to record outcome). May also carry execution-layer context labels where applicable — implementation detail. |

**INSTALL_OUTCOME_RECORDED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS (via CSP App structured recording) |
| Semantic guarantee | CSP/technician has recorded a structured outcome for this install attempt. Outcome is from a governed list — not free text. May be contested by customer truth (→ TRUTH_DIVERGENCE_FLAGGED). |
| Idempotency key | service_instance_id + attempt_number + recorded_at |
| Version | 1.0 |
| Replay behavior | Safe — idempotent per key. |
| Invalidation event | None — but may be contested via TRUTH_DIVERGENCE_FLAGGED. |
| Correction event | INSTALL_OUTCOME_CORRECTED (if conflict resolution overturns original) |
| Required payload | service_instance_id, outcome_type, reason_structured, recorded_by |
| Optional payload | technician_id, verification_signals |
| Consumer list | Quality OS (CSP compliance signal — outcome recorded or not), Compensation OS (if attribution = CSP-execution), Analytics (attribution distribution), Relationship-State OS (profile: booking_outcome_history) |

**RESCHEDULE_REQUESTED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS |
| Semantic guarantee | Customer has expressed intent to reschedule through a governed channel (app, support write-back, CSP relay, chat extraction). This invalidates any currently confirmed slot. |
| Idempotency key | service_instance_id + requested_at |
| Version | 1.0 |
| Replay behavior | Safe — idempotent per key. |
| Invalidation event | SLOT_CONFIRMED (new confirmation replaces reschedule state) |
| Required payload | service_instance_id, source_channel, source_actor, requested_at |
| Optional payload | reschedule_reason |
| Consumer list | TAS (slot invalidation, re-proposal trigger), CSP App (CSP visibility — current slot cancelled), Analytics (reschedule capture rate) |

**BOOKING_REROUTED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS |
| Semantic guarantee | Previous CSP assignment has ended (decline or silence). Service instance is being reassigned. Customer has been notified (C4). |
| Idempotency key | service_instance_id + reroute_count |
| Version | 1.0 |
| Replay behavior | Safe — idempotent per key. |
| Required payload | service_instance_id, from_csp_id, reroute_count, rerouted_at |
| Consumer list | TAS (new CSP assignment), Quality OS (CSP compliance signal) |

**TRUTH_DIVERGENCE_FLAGGED**

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS (conflict detection) |
| Semantic guarantee | Two truth sources have recorded conflicting facts about the same event. Resolution is pending. Customer-facing treatment follows higher-ranked truth. Operational consequences wait for resolution. |
| Idempotency key | service_instance_id + divergence_id |
| Version | 1.0 |
| Replay behavior | Safe — idempotent per key. |
| Resolution event | TRUTH_DIVERGENCE_RESOLVED (same divergence_id) |
| Required payload | service_instance_id, truth_source_1 (source + content + rank), truth_source_2 (source + content + rank), divergence_type, flagged_at |
| Consumer list | Ops/quality (resolution owner), Quality OS (if CSP truth involved) |

**CLOSURE_HANDOFF**

| Field | Value |
|---|---|
| Event class | COMMAND |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS |
| Semantic guarantee | This service instance requires downstream exit handling — refund processing, closure communication, history preservation for re-entry. Attribution and full history are attached. |
| Sequencing rule | BOOKING_DROPPED (fact) must be emitted before or atomically with CLOSURE_HANDOFF (command). BOOKING_DROPPED records what happened. CLOSURE_HANDOFF tells Closure OS what to do about it. The fact precedes the command — Closure OS should never receive a handoff without the attribution fact already recorded. |
| Idempotency key | service_instance_id (one CLOSURE_HANDOFF per service instance) |
| Version | 1.0 |
| Replay behavior | Safe — idempotent per key. |
| Required payload | service_instance_id, attribution_bucket, reason_structured, full_state_history, refund_trigger (boolean) |
| Consumer list | Closure OS (MANDATORY — initiate exit process), CM OS (INFORMATIONAL — record closure handoff signal in person-level history; begin memory preservation preparation ahead of CLOSURE_FINAL bundle per CM OS v2.1 §6.1) |

**TRANSFER_COMPLETED (A17)** *(v3.2 — Phase 1A shell; full spec: Phase 2 task 2.18)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance (new_service_instance_id) |
| Partition key | new_service_instance_id |
| Authoritative emitter | B2I OS (when new SI at new address reaches INSTALL_COMPLETED) |
| Semantic guarantee | Service transfer completed. New service instance is active at new address. Old service instance can be closed with SERVICE_TRANSFER attribution. |
| Idempotency key | old_service_instance_id + new_service_instance_id + completed_at |
| Version | 1.0 (shell) |
| Required payload | old_service_instance_id, new_service_instance_id, customer_id, old_connection_id, new_connection_id, transfer_type (CUSTOMER_RELOCATION \| WIOM_MIGRATION), completed_at |
| Consumer list | Continuity OS (MANDATORY — remove TRANSFER_IN_PROGRESS flag; resume normal posture on new SI), Closure OS (MANDATORY — close old SI with closure_initiation_reason = SERVICE_TRANSFER), CM OS (MANDATORY — record transfer; carry obligations from old SI to new SI), SQ Driver (MANDATORY — HALT monitoring on old connection per SQ EC v1.0 §4 row 11; new SI follows its own activation rows independently — no SQ carry-over to new connection), Recovery OS (MANDATORY — Apply transfer-suspension closure to open cases (2-of-3 evidence rule); emit obligation carry to new SI per Recovery OS v2.0 §8.1 (AMD-REC-06)) |

**TRANSFER_CANCELLED (A18)** *(v3.2 — Phase 1A shell; full spec: Phase 2 task 2.18)*

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance (original active SI) |
| Partition key | service_instance_id (original) |
| Authoritative emitter | B2I OS (when transfer booking fails or customer abandons) |
| Semantic guarantee | Transfer did not complete. Original service instance remains active. All TRANSFER_IN_PROGRESS flags must be cleared. |
| Idempotency key | service_instance_id + cancelled_at |
| Version | 1.0 (shell) |
| Required payload | service_instance_id, customer_id, cancellation_reason (ADDRESS_NOT_SERVICEABLE \| CUSTOMER_ABANDONED \| BOOKING_EXPIRED \| CSP_UNAVAILABLE), cancelled_at |
| Consumer list | Continuity OS (MANDATORY — remove TRANSFER_IN_PROGRESS flag; resume normal posture), Closure OS (EXPECTED — if ADDRESS_NOT_SERVICEABLE may trigger closure with closure_initiation_reason = EXTERNAL_LIFE_EVENT per D-003), SQ Driver (MANDATORY — clear transfer metadata; monitoring on original connection was never interrupted per SQ EC v1.0 §4 row 9 — no mode change required, just metadata clear), Recovery OS (MANDATORY — Exit hold state for open cases; resume 3-of-4 standard closure rule per Recovery OS v2.0 §8.1 (AMD-REC-06)) |

**WORK_ORDER_CANCELLED (W1)** — ⚠️ **DEPRECATED July 1, 2026 (AMD-B2I-SI-MINT)** *(originally: Architecture v2.2 §1E.11 — SI mint unwind; added Jun 11 2026, Satyam LOCKED)*

**Do not emit for any service_instance_id minted under the post-cutover model (CM OS v2.1, AMD-CM-19).** This event's entire premise was that work-order-raise = SI mint moment, so cancellation meant a clean, consequence-free dissolution of an empty SI. That premise no longer holds: the SI is now minted by CM OS at OTP and adopted by B2I OS at `BOOKING_FINAL_INTENT_CAPTURED` — both of which happen *before* any work order exists. By the time a work order could be cancelled, the SI already has real booking-journey history (S0/S1/S5/S8/S10), so "dissolve cleanly, nothing to tell anyone" is no longer correct behavior.

**Replacement:** emit `BOOKING_DROPPED` (+ `CLOSURE_HANDOFF`) instead, using the reason codes ported into that event's `reason_structured` enum above. This routes the drop through B2I's existing terminal path with full attribution and the correct consumer fan-out, rather than a silent unwind. See the "Note on former W1 scope" above for why SQ Driver/Continuity OS/ARR OS don't need equivalent rows in the replacement path.

**Retained below, unmodified, for historical/audit reference only** — do not use for new activity:

| Field | Value |
|---|---|
| Event class | FACT |
| Entity scope | service_instance |
| Partition key | service_instance_id |
| Authoritative emitter | B2I OS (provisioning system cancels work order before install completes) |
| Semantic guarantee | The work order for this service instance has been cancelled before install completed. The service_instance_id is voided. No entitlement was established. All pre-activation state must be dissolved. Different from BOOKING_DROPPED — W1 fires when the provisioning system cancels; BOOKING_DROPPED fires when the customer journey terminates. |
| Sequencing constraint | INVALID if INSTALL_COMPLETED has already been received for this service_instance_id. In that case use BOOKING_DROPPED + CLOSURE_HANDOFF instead. Idempotency: one emission per service_instance_id + work_order_id pair. |
| Idempotency key | service_instance_id + work_order_id |
| Version | 1.0 |
| Replay behavior | Safe — idempotent per key. |
| Invalidation event | None — terminal for this SI. |
| Required payload | service_instance_id, customer_id, work_order_id, cancellation_reason (CUSTOMER_REQUESTED \| ADDRESS_NOT_SERVICEABLE \| SLOT_UNAVAILABLE \| CSP_DECLINED \| PAYMENT_FAILED \| DUPLICATE_BOOKING), cancelled_at |
| Optional payload | prior_booking_id, csp_id, cancellation_notes |
| Consumer list | Recovery OS (MANDATORY — close any open pre-activation recovery cases tied to this service_instance_id), RS OS (MANDATORY — remove SI from scoring pool; no classification record — SI was never activated), Continuity OS (MANDATORY — remove SI from watchdog pool; no entitlement state was established), ARR OS (MANDATORY — remove SI if flagged; no RESOLVING case survives for a NEVER_ACTIVATED SI), Closure OS (MANDATORY — record as NEVER_ACTIVATED; no exit processing needed), CM OS (MANDATORY — record cancellation in person history; no obligation transfer — no activation = no accrued obligation), SQ Driver (MANDATORY — HALT any pre-activation monitoring immediately; archive or discard pre-activation baseline — no quality state was established), Payment OS (MANDATORY — check for any payment obligations against this service_instance_id; if payment received without activation → trigger REFUND_TRIGGERED immediately) |

### 8.3 Write-Back Prohibition

B2I OS never writes to:
- Quality OS (no quality state influence — but EMITS signals Quality OS may consume)
- Compensation OS (no entitlement or consequence computation)
- TAS (no routing state — but EMITS reroute triggers TAS may consume)
- Demand & Allocation OS (no routing influence)
- Continuity OS (downstream — B2I precedes Continuity)

---

## §9 — REQUIRED OUTPUTS

Nine outputs in three buckets. Each maps to a truth break and a Constitution rule.

### Truth Capture (what truth enters the system)

| # | Output | Truth break | Constitution | v1 |
|---|---|---|---|---|
| 1 | Install-contact truth before dispatch | System doesn't know who needs to be home | C1, C4 | Must-have |
| 2 | Mandatory structured install-outcome recording | System doesn't know what happened when install fails | C1, C2 | Must-have |
| 3 | Reschedule path (governed, from any state) | Customer has no reschedule mechanism | C4, C2, C3 | Must-have |
| 4 | Priority dark data extraction (reschedule intent + status queries) | Dark data contains truth that never enters canonical store | C1 | Must-have |

### Truth Integrity (what keeps truth honest)

| # | Output | Truth break | Constitution | v1 |
|---|---|---|---|---|
| 5 | Auto-confirmation eliminated | Silence treated as consent | C1, C2, C4 | Must-have |
| 6 | Clean failure attribution (tri-bucket, no "unknown") | Failure truth missing or collapsed | C2 | Must-have |
| 7 | Support structured write-back with conflict flagging | Support truth stays trapped | C1 | Must-have |

### Truth Operation (what makes truth actionable)

| # | Output | Truth break | Constitution | v1 |
|---|---|---|---|---|
| 8 | Anti-limbo clocks (every state has timeout) | Limbo states and silent non-resolution | C4, C3 | Must-have |
| 9 | Canonical truth across surfaces (C1 enforcement) | All five truth breaks — cross-cutting | C1 | Must-have |

---

## §10 — CONFLICT RESOLUTION

### 10.1 Truth Precedence Hierarchy

| Rank | Source | Logic |
|---|---|---|
| 1 | Machine-emitted (payment, telemetry, system) | Deterministic, ungameable. Always wins. |
| 2 | Creating person (explicit app action) | Authenticated, deliberate. Customer's own truth. |
| 3 | Support-entered (structured write-back) | Verified through customer interaction. |
| 4 | Technician (direct field observation) | Direct but not independently verified. |
| 5 | CSP (relay) | Relayed, often second-hand. Lowest rank. |

**Critical rule:** Customer-facing treatment follows higher-ranked (customer) truth while unresolved. Punitive/irreversible operational consequences (CSP penalty, quality impact, attribution-based routing) wait for resolution — unless machine evidence makes it unambiguous.

### 10.2 Conflict Types

**Type 1 — Auto-resolvable:** Machine truth vs human truth → machine wins. Payment truth vs claim → payment wins. Customer explicit action vs system inference → customer wins. Resolved immediately by rule.

**Type 2 — Flagged-for-resolution:** CSP says "customer refused" but customer tells support "technician refused." Support write-back creates divergence flag. Customer truth is default pending resolution. Ops/quality resolves within 24h. Attribution may change.

**Type 3 — Pending (gap, not conflict):** One surface has truth, others have nothing. Not a conflict until contradicting truth enters.

### 10.3 Resolution Outcomes

| Resolution | What happens |
|---|---|
| Customer truth confirmed | Record updated. CSP record marked "overturned." Quality OS notified (CSP truth-quality signal). Attribution may change. |
| CSP truth confirmed | Record retained. Customer version marked "not confirmed." No penalty to customer — misunderstanding ≠ fault. |
| Inconclusive | Both versions preserved with "unresolved" flag. Attribution defaults to "system — truth indeterminate." Neither party penalized (C2). |

### 10.4 Structural Conflict Prevention

Mandatory structured outcome recording (Output 2), install-contact capture (Output 1), no auto-confirmation (Output 5), support write-back (Output 7), machine verification preference.

---

## §11 — METRICS, SUCCESS CRITERIA & FALSIFICATION

### 11.1 Metric Separation

| Category | Metric | Role |
|---|---|---|
| **Business outcome** (reported) | Booking-to-install conversion rate = (S14 count) / (S1 count) | What we report to the business. Validates the OS is producing results. Does NOT govern OS behavior. |
| **OS integrity** (governing) | Attribution completeness + signal-grounding pass rate + CSP absorption reduction | What actually governs OS health. If integrity metrics are healthy but conversion doesn't improve → investigate why. If conversion improves but integrity metrics are weak → OS is manufacturing conversion (failure). |

**The governing metric is OS integrity, not conversion.** Teams optimize what's measured. If conversion is the primary metric, teams will optimize conversion at the expense of truth. The OS exists to produce truth; conversion is the expected consequence of truth.

### 11.2 OS Integrity Metrics (Level 2 — Governing)

| Metric | Target | Why it governs |
|---|---|---|
| Attribution completeness (% of S13 with clean structured attribution) | → 100% | If drops can't be attributed, the OS isn't capturing truth |
| Signal-grounding audit pass rate (% of inferences traceable to signals) | → 100% | If the system can't show evidence, it's guessing |
| CSP-side absorption load (% of exceptions from customer-side ambiguity) | ↓ Decrease | If CSPs still absorb customer-side noise, truth isn't flowing |
| CSP silence rate (% of attempts ending in no structured outcome) | ↓ → 0% | If CSPs don't record outcomes, Output 2 isn't working |

### 11.3 Business Outcome Metric (Level 1 — Reported)

| Metric | Measurement |
|---|---|
| Booking-to-install conversion rate | (S14 count) / (S1 count) per evaluation period |

### 11.4 Diagnostic Metrics (Level 3)

Attribution distribution, reroute rate, reschedule capture rate, install-contact mismatch rate, status/ETA query volume, slot confirmation rate, escalation-to-confirmation rate, reschedule-to-install rate, conflict divergence rate, conflict resolution SLA compliance, time-to-install, drop-off by state.

### 11.5 Success Criteria (one cycle = 4 weeks)

All four must hold: (1) OS integrity metrics improve materially (attribution, signal-grounding, CSP absorption), (2) Every drop has clean attribution, (3) Conversion rate improves or is stable (conversion decline with improved integrity = still a valid outcome — it means the previous conversion was fake), (4) Every inference is auditable.

### 11.6 Architecture Falsification

If two or more hold after one cycle: (1) OS integrity metrics don't improve, (2) CSP absorption doesn't decline, (3) state divergence persists across surfaces, (4) multi-service launch requires entity rethink, (5) primitive inference untraceable → architecture needs redesign, not patching.

---

## §12 — INVARIANTS

| Code | Name | Rule |
|---|---|---|
| INV-B2I-01 | Explicit Confirmation Only | No slot may be confirmed without explicit customer action. Auto-confirmation is constitutionally prohibited. (Resolution #6) |
| INV-B2I-02 | Dispatch Prerequisite | Service instance cannot progress to install attempt (S8→S10) until install-contact is resolved (same-as-creator confirmed or alternate captured). |
| INV-B2I-03 | Mandatory Outcome Recording | Every install attempt (S10) must end in a structured outcome from defined list. CSP/technician cannot silently close or abandon. Silence = timeout → escalation. |
| INV-B2I-04 | No Lazy Unknown Attribution | Every terminal drop (S13) must carry a structured attribution bucket (customer-truth / CSP-execution / system) and a structured reason. "Unknown" as a lazy bucket where nobody investigated is constitutionally prohibited. "System — truth indeterminate" is permitted ONLY as a governed outcome after: (a) conflict resolution was attempted per §10, (b) evidence from both sides was evaluated, and (c) genuine indeterminacy remains after investigation. This is a governed system-attribution outcome, not an escape hatch. The benefit of doubt goes to the customer (C2). |
| INV-B2I-05 | Universal Reschedule Right | Customer can request reschedule from any active state (S1, S5, S8, S10). Reschedule is a customer right, not a state-specific permission. Slot flow restarts on reschedule. Subject to tolerance ceiling (INV-B2I-17). |
| INV-B2I-06 | Universal Cancellation Right | Customer can cancel from any active state (S0, S1, S5, S8, S10). Always leads to S13 with attribution: customer-truth. |
| INV-B2I-07 | Every State Has Clock | No state may exist without a defined timeout or escalation rule. If time passes without transition event, system acts. |
| INV-B2I-08 | One Truth One State | Service instance has exactly one current state at any time. No parallel state tracks within this OS. |
| INV-B2I-09 | No Silent Transitions | Every state transition produces at least one notification or logged event. System never silently moves a service instance. |
| INV-B2I-10 | No Backward Transitions Without Reason | S8 moves forward to S10, to S5 on reschedule (slot flow restart, INV-B2I-05), or terminal S13. Slot flow restart is governed — it is not an arbitrary backward move. No other backward transitions permitted. |
| INV-B2I-11 | Customer Truth Default During Conflict | When customer-truth and CSP-truth conflict, customer truth is the default pending resolution. Punitive consequences wait for resolved truth. (§10) |
| INV-B2I-12 | Machine Truth Wins | When machine-emitted truth (payment, telemetry) conflicts with any human-entered truth, machine wins automatically. (§10 Type 1) |
| INV-B2I-13 | Honest Reporting = Protection | CSP truthfully recording negative outcome (customer not available) is protected — system handles re-engagement. Designed to reduce defensive reporting. |
| INV-B2I-14 | Service Instance Adopted at Booking *(v5.1 — AMD-B2I-SI-MINT)* | The service instance is **minted by CM OS at OTP verification** (PROVISIONAL state, AMD-CM-19), **not created by B2I**. B2I OS **adopts** the existing PROVISIONAL SI at `BOOKING_FINAL_INTENT_CAPTURED` (enters S0/S1) and owns it thereafter — not at install completion. A B2I state (S0+) is only entered on an SI that CM OS has already minted and that B2I has adopted at `BOOKING_FINAL_INTENT_CAPTURED`. *(Supersedes the earlier "created at BOOKING_FINAL_INTENT_CAPTURED" text of Resolution #3.)* |
| INV-B2I-15 | Support Write-Back Authority | Support can write structured truth at S1 (pre-dispatch booking context), S10 (install attempt in progress), S13 (terminal enrichment) using predefined fields. Creates flagged divergence when conflicting with CSP truth. (Resolution #5) |
| INV-B2I-16 | Reroute Ceiling | After CP-B2I-24 reroutes, system escalates to ops rather than continuing to bounce. Infinite loops prohibited. |
| INV-B2I-17 | Reschedule Tolerance | After CP-B2I-25 reschedules, closure proposal replaces further rescheduling. |
| INV-B2I-18 | Profile Persistence | Profile attributes produced by this OS persist in canonical truth store beyond OS scope for downstream OS consumption. Not disposable. |
| INV-B2I-19 | Conflict Audit Trail | Every conflict resolution logged with: conflict ID, service instance, both truths, resolution, owner, timestamp, SLA met, attribution changed. |
| INV-B2I-20 | Personalization Gate | Before any personalized behavior activates, six-question gate must pass. Weak answer → default parameter. |
| INV-B2I-21 | Identity Propagation SLA | On IDENTITY_RESOLUTION_COMPLETED, B2I OS must update service_instance ↔ customer_id binding within 5 minutes (CP-CM-22). Failure = I-CM-IDN-01 SLA breach. (AMD-CM-16, v3.2) |
| INV-B2I-22 | Returning-Customer Framing | When CUSTOMER_REENTRY_INITIATED is in history for this customer_id, all B2I communications must use returning-customer framing. "Welcome back" not "Welcome." (AMD-CON-15 B2I side, v3.2) |
| INV-B2I-23 | Obligation Surface at Re-entry | When OBLIGATION_REACTIVATION_REQUIRED or OBLIGATION_SURFACED_AT_REENTRY is received, B2I OS must surface obligations in the new SI setup context. Do NOT block install. Do NOT adjudicate. (AMD-REC-06 B2I side, v3.2) |
| INV-B2I-24 | Activation Watchdog Response | On ACTIVATION_WATCHDOG_ALERT, B2I OS must investigate activation failure (supply-side vs customer-side determination) within CP-B2I-29. (AMD-ESR-03, v3.2) |
| INV-B2I-25 | product_id Immutability | product_id on a service_instance_id is immutable. Cannot change from HOME_INTERNET to another product on same SI. Product change requires new service_instance_id. (AMD-EH-05, v3.2) |

---

## §13 — TRADE-OFFS

| Code | Trade-Off | Chosen | Why Acceptable |
|---|---|---|---|
| TRD-B2I-01 | Explicit confirmation vs speed | Explicit only — no auto-confirm | Slower but truthful. Auto-confirm manufactured false conversion. Real conversion > fast conversion. |
| TRD-B2I-02 | Propose-closure vs keep-alive indefinitely | Propose closure after escalation | Better to cleanly close with refund than drift in limbo. Honest drop > silent limbo. |
| TRD-B2I-03 | Reschedule tolerance vs unlimited reschedules | Tolerance limit (CP-B2I-25, default 1) | Infinite reschedules = permanent limbo. Tolerance + closure proposal balances recovery vs finality. |
| TRD-B2I-04 | Reroute ceiling vs unlimited bouncing | Ceiling (CP-B2I-24) | Infinite bouncing = permanent limbo and customer trust erosion. Ceiling + ops escalation is safer. |
| TRD-B2I-05 | Capture over inference | Always capture when possible | More friction at capture point, but higher truth quality. Inference is fallback, not default. |
| TRD-B2I-06 | Customer truth as default during conflict | Customer wins pending resolution | May occasionally default to incorrect customer claim. But CSP-truth-wins-by-default (current system) is worse — CSP has structural incentive to misreport. Machine evidence resolves when available. |
| TRD-B2I-07 | Mandatory structured outcome vs optional | Mandatory | Adds friction to CSP/technician. But without it, failure truth is permanently lost. Honest reporting is protected (INV-B2I-13) to reduce friction. |
| TRD-B2I-08 | Dark data extraction (keyword) vs full NLP | Keyword/pattern for v1 | Less accurate but feasible. Full NLP deferred. Even imperfect extraction is better than zero extraction (current state). |
| TRD-B2I-09 | S13 + S15 as separate terminal states vs single terminal + emitted command | Two terminal states (current) | S13 records truth (attribution). S15 triggers operations (refund, closure). Not every S13 needs S15 (simple early cancellations). Keeping both makes the handoff explicit and traceable. Flag for future simplification if operationally they always co-occur. |

---

## §14 — STRUCTURAL ASSUMPTIONS

| Code | Assumption | Detail |
|---|---|---|
| ASM-B2I-01 | Single Service Instance per Booking | One booking = one service instance. No multi-instance bookings in v1. |
| ASM-B2I-02 | App-Only Customer Model | Creating person interacts through app only. No web, no USSD, no offline booking (except via support). |
| ASM-B2I-03 | Home Internet Only | Physical installation required. Wiom Net (no physical install) is out of scope. |
| ASM-B2I-04 | CSP App Available | CSP/technician records outcomes through CSP app. CSP app must support structured outcome recording before OS goes live. |
| ASM-B2I-05 | Notification Delivery Attempted | System can attempt notification via WhatsApp, IVR, and push. Delivery not guaranteed but attempt is logged. |
| ASM-B2I-06 | Canonical Truth Store Available | A canonical truth store exists (or is built in Phase 1) that all surfaces read from. Without this, C1 cannot be enforced. |
| ASM-B2I-07 | Support Tool Supports Structured Write-Back | Support has a structured booking-update interface (not just chat). Must be scoped during implementation. |
| ASM-B2I-08 | Chat Extraction Feasible at Keyword Level | At minimum, keyword/pattern detection for "reschedule" and "kab lagega" is technically feasible in v1. |

---

## §15 — FAILURE MODES & ROLLBACK

| Code | Failure | Response |
|---|---|---|
| FM-B2I-01 | CSP fails to propose slots after assignment (no slot proposed within governed window — CP-B2I-19) | csp_silence_timeout → reroute to new CSP. CSP flagged in Quality OS. |
| FM-B2I-02 | Customer unresponsive after slot proposed | No response within CP-B2I-20 → escalation sequence (channel order per CP-B2I-27) → structured closure options sent → S13 with refund if no response within final window (CP-B2I-21). |
| FM-B2I-03 | CSP silence in S10 (no outcome recorded) | csp_silence_timeout (CP-B2I-23) → escalation. CSP flagged in Quality OS. System may attempt outcome capture through alternate channel. |
| FM-B2I-04 | Install-contact mismatch on site | Technician detects different person at home. Re-coordination attempt (call creating person/install-contact). If unresolvable → reschedule (slot flow restarts, INV-B2I-05) or S13 drop with customer-truth attribution. |
| FM-B2I-05 | Reroute loop (multiple CSP declines) | After reroute ceiling (CP-B2I-24) is reached → ops escalation, then S13 drop with system attribution. |
| FM-B2I-06 | Truth divergence (CSP vs customer) | Flagged per §10. Customer truth default. Resolution within 24h SLA. Consequences wait for resolution. |
| FM-B2I-07 | Chat extraction produces false positive | Keyword match triggers false reschedule intent. Support verifies before actioning. False positive rate tracked as Level 3 metric. |
| FM-B2I-08 | Payment failure during install | Payment constraint detected. System offers retry or alternative. If unresolvable → reschedule (slot flow restarts, customer may need time to arrange payment). |
| FM-B2I-09 | Confirmed slot day passes without install attempt | Install day arrives, no attempt started. CSP silence → reroute or re-propose (slot flow restarts). Attribution: CSP-execution. |
| FM-B2I-10 | Booking details never submitted (S0) | First nudge at CP-B2I-15. Reminder sequence follows. Closure proposal issued. If still no response by CP-B2I-16 → S13 with refund. Attribution: customer-truth. |

**Rollback protocol:** No state transition is ever reversed. Errors corrected via forward-effective entries (same principle as CSP-side Payment OS). All corrections carry audit trail.

---

## §16 — FEEDBACK LOOPS

### B2I OS Participates In

| Loop | B2I Role |
|---|---|
| Booking → Active Stock Creation | Primary governance. Every S14 = one unit of active stock. |
| Failure Attribution → Quality OS | Emits CSP-execution failures as quality signals. Quality OS consumes for CSP metrics. |
| Failure Attribution → Compensation OS | Emits failure data. Compensation OS determines CSP consequence (honest reporting protected). |
| Reschedule Capture → Dark Data Reduction | Converts unstructured chat reschedule requests into structured slot flow restarts. |
| Install-Contact → Downstream OS Profile | Creates seed profile attributes consumed by Continuity, Recovery, Relationship-State OSes. |

### Does NOT Participate In

| Loop | Why |
|---|---|
| Continuity cycle | Downstream — B2I ends at S14, Continuity OS begins. |
| Service Quality monitoring | B2I doesn't assess ongoing quality (that's SQ Driver). |
| Recovery/Retention | B2I doesn't govern active-service recovery. |

---

## §17 — DEFERRED DECISIONS

### 17.1 Build-Blocking (must resolve before Phase 1 build starts)

| Decision | Why it blocks | Owner |
|---|---|---|
| Exact timeout values for each state (CP-B2I-15 through CP-B2I-25) | Timer service implementation needs concrete values | Satyam + ops — resolve during Customer SPR v1.0 creation |

### 17.2 Launch-Blocking (must resolve before OS goes live)

| Decision | Why it blocks | Owner |
|---|---|---|
| Install-day payment model when creating person is absent | Determines install-contact flow UX | Satyam + Yash |
| CSP App structured outcome recording interface | Output 2 requires this interface to exist | Engineering + Adit/Mukul (CSP App design) |
| Support tool structured write-back interface | Output 7 requires this interface to exist | Engineering + PM |
| Canonical truth store technology and deployment | C1 cannot be enforced without this infrastructure | Engineering |

### 17.3 Post-Launch Tunable (resolve from operating data, tune after first cycle)

| Decision | How it tunes | Owner |
|---|---|---|
| Minimum viable chat dark-data extraction strategy | Keyword for v1, evaluate accuracy after first cycle, escalate to NLP if needed | Engineering |
| Timeout values (all CP-B2I-15 through CP-B2I-25) | Set initial from current operational baseline; tighten based on observed data | Satyam + ops |
| Escalation channel sequence effectiveness | Personalization may reorder; evaluate from first-cycle data | PM |
| Reschedule tolerance (CP-B2I-25) and reroute ceiling (CP-B2I-24) | Start conservative, loosen if recovery data supports it | OS Owner |

### 17.4 Future-OS Dependency (not this OS's problem)

| Decision | Which OS owns it |
|---|---|
| Primary transfer (creating-person position transferable?) | Continuity OS / Customer Management OS |
| Post-install customer-side governance | Continuity OS, SQ Driver, Recovery OS |
| Full personalization architecture implementation | Cross-OS — activates as profile density grows |
| Cross-service trust, wallet, continuity policies | Customer Management OS / Architecture (triggered by second service launch) |
| Belief primitive splitting (understanding vs trust) | B2I v2 or Relationship-State OS (requires signal evidence) |
| Full NLP dark data extraction | Data initiative — not OS-specific |
| Detection-level personalization | Cross-OS — requires multi-cycle signal history |
| CSP-side booking execution governance promotion to named OS | CSP-side Architecture (if amendments grow large enough) |
| Full transfer flow (TRANSFER_COMPLETED A17 / TRANSFER_CANCELLED A18 — Phase 1A shells) | Phase 2 task 2.18 |

---

## §18 — VERSION HISTORY

| Version | Date | Key Changes |
|---|---|---|
| v1.0 | May 2026 | Initial draft from ground truth evaluation + locked resolutions |
| v2.0 | May 2026 | Full 17-section spec locked. 16 states, 9 outputs, signal mapping appendix, CSP Execution Contract companion, audit passed. |
| v3.0 | May 2026 | Reformatted to CSP-side §1-§19 structure. Extracted 20 coded invariants, 8 trade-offs, 8 assumptions, 10 failure modes. Parameterized values assigned CP-IDs. |
| v3.1 | May 18, 2026 | §8 Interface Contract strengthened with per-event semantic contracts — 10 events with semantic guarantee, idempotency, versioning, replay, invalidation, consumer list. §11 Metrics split: OS integrity governs, business outcome validates. INV-B2I-04 sharpened. §17 Deferred decisions severity-ranked. §6 renamed. BOOKING_DROPPED → CLOSURE_HANDOFF sequencing rule. TRD-B2I-09 added. |
| v3.2 | June 8, 2026 | Roll-in — Gate A GO. §4.1: four-tier entity hierarchy + product_id. §4.3: returning-customer framing. §4.4: obligation carry rule. §8.1: four new consumed events. §8.2: TRANSFER_COMPLETED + TRANSFER_CANCELLED shells. BOOKING_CREATED v1.1. INSTALL_COMPLETED consumer list updated. INV-B2I-21–25 added. |
| v3.3 | June 12, 2026 | Rename pass — Exit→Closure cascade. No logic changes. |
| v4.0 | June 15–16, 2026 | Consolidation + registry alignment. Single self-contained document. ESR v2.3, RR v2.3, SPR v2.5 alignment. All 29 B2I OS params registered. Step 6 post-consolidation registry audit. |
| **v5.0** | **June 22, 2026** | **Boundary test cleanup. OS boundary test applied to §5 (states) and §4.1 (schema) per `os-boundary-test-standard-process.md`. 8 states removed (failed Level 1): S2, S3, S4, S6, S7, S9, S11, S12. 8 states retained: S0, S1, S5, S8, S10, S13, S14, S15. S0 (Details Pending) was initially FAIL in boundary test; reinstated post-test by Adit (June 22 2026) — customer who has paid holds a real action-required state before booking is actionable, which is customer truth. 8 schema fields removed (architecture layer): install_contact_same_as_creator, install_contact_phone, slot_proposals, active_csp_id, active_technician_id, reroute_count, reschedule_count, escalation_attempts. 8 canonical fields retained. All events (§8), invariants (§12), and doctrines unchanged — governing content fully preserved. Reference sweep: §5.2–5.7 rewritten for 8-state machine; §8.2 (3 event payloads cleaned); §12 (INV-B2I-02, 05, 06, 10, 15 updated); §15 (6 failure modes updated); §19 (5 execution parameters moved to §19.1, CP-B2I-15/16 retained as S0 governing params). Removed items with full reasoning in `boundary test os/b2i-os-workflow-level-doc.md`.** |

| **v5.1** | **July 1, 2026** | **SI-mint-at-identity (AMD-B2I-SI-MINT). The `service_instance_id` is now minted by CM OS at OTP (PROVISIONAL state, AMD-CM-19); B2I OS adopts it at `BOOKING_FINAL_INTENT_CAPTURED` rather than creating it. INV-B2I-14 amended (create → adopt); §2.1/§2.3 reworded for the rename; §4.1 updated (mint by CM, adopt by B2I; product_id carried from mint); §4.3/§4.4 "created" language corrected to "adopted"; §5.2/§5.3/§5.7 — S0/S1 entry triggers and the state diagram reworded from the stale "+ service_instance_created" co-occurrence guard to "adopting the existing PROVISIONAL service_instance"; §8.1 — the adoption trigger `BOOKING_FEE_PAID` was **renamed to `BOOKING_FINAL_INTENT_CAPTURED`** (1 Jul 2026) and reframed: it marks the customer's final booking intent, with the booking fee as an **optional `booking_fee` field** (some booking-flow experiments charge no fee). CUSTOMER_REENTRY_INITIATED note updated (CM OS now emits it at OTP verification, not INSTALL_COMPLETED — see CM OS v2.1 §6.1), and two new MANDATORY consumed events added (SERVICE_INSTANCE_CREATED, SERVICE_INSTANCE_PURGED). §8.2 BOOKING_DROPPED expanded (former-W1 reason codes ported in, RS OS added as consumer). **WORK_ORDER_CANCELLED (W1) DEPRECATED** — its premise (work-order-raise = SI mint moment) no longer holds now that CM OS mints at OTP; W1's cancellation_reason codes ported into `BOOKING_DROPPED.reason_structured` (schema 1.0→1.1), W1 contract retained verbatim below for historical/audit reference only. This intentionally supersedes the Architecture v2.2 §1E.11 / Entity Hierarchy v2.1 work-order-mint ruling (Satyam Case-2, Jun 9 2026) — see companion Architecture v2.2 §1E.11 rewrite. §19.3 — new CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN reference row added. §9.3 Cross-OS Version Dependencies — CM OS bumped v2.0→v2.1 (old row merged in, not left dangling). States S0–S15, outcomes, and post-adoption behaviour otherwise unchanged. Companion: CM OS v2.1, ESR (2 new events + W1 deprecated), SPR (CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN), Routing Registry (§4E + §4D deprecation banner), Architecture v2.2 §1E.11 rewrite, Entity Hierarchy v2.1 fix. *(Jul 1 2026: filename bumped to `wiom-cust-b2i-os-v5.1-locked-20260701.md`, per repo Rule 4 — version numbers stay in filenames. Supersedes `v5.0-locked-20260622.md`.)* |

### Cross-OS Version Dependencies

| This OS Version | Requires |
|---|---|
| **B2I OS v5.1** | **CM OS v2.1 — supersedes the v2.0 dependency below (SI minted at OTP — SERVICE_INSTANCE_CREATED / SERVICE_INSTANCE_PURGED; B2I adopts at BOOKING_FINAL_INTENT_CAPTURED; also consumes CUSTOMER_REENTRY_INITIATED A8 and IDENTITY_RESOLUTION_COMPLETED A10 — I-CM-IDN-01)** |
| B2I OS v5.0 | Quality OS (for CSP quality signals — read only) |
| B2I OS v5.0 | TAS v2.2 (for CSP/technician assignment) |
| B2I OS v5.0 | CL OS v1.1 (for recharge state — if first recharge before install) |
| B2I OS v5.0 | Payment OS (for booking fee and refund signals) |
| B2I OS v5.0 | Continuity OS v1.3 (for ACTIVATION_WATCHDOG_ALERT P7) |
| B2I OS v5.0 | ESR v2.3 (TRANSFER_COMPLETED A17 and TRANSFER_CANCELLED A18 event contracts) |
| B2I OS v5.0 | Architecture v2.2 (four-tier entity hierarchy, AMD-EH) |
| B2I OS v5.0 | SPR v2.5 (CP-B2I-01–CP-B2I-29 — full B2I param set; CP-CM-22 CM OS ref) |

---

## §19 — PARAMETERS & THRESHOLDS

All configurable values referenced by Customer Parameter ID. Values tunable without OS amendment. Full SPR registration in SPR v2.5 Section 1.

### 19.1 — CSP-Execution & Operational Parameters (CP-B2I-01..14 + moved from §19.2) *(SPR v2.5 Section 1)*

CSP-side response windows, thresholds, SLAs, and execution-layer timeouts. Govern CSP execution obligations and pre-S1/execution-layer flows.

| Parameter ID | Name | Default | Range | Rationale |
|---|---|---|---|---|
| CP-B2I-01 | CSP response window — slot confirmation | 24 hours | 4–72h | Time CSP has to confirm a proposed slot |
| CP-B2I-02 | CSP response window — reschedule | 24 hours | 4–72h | Time CSP has to respond to a reschedule request |
| CP-B2I-03 | CSP silence auto-reroute threshold | 2 count | 1–3 | Number of CSP silence events before auto-reroute triggers |
| CP-B2I-04 | Max reschedules before reroute | 2 count | 1–5 | Maximum customer reschedules before CSP reroute |
| CP-B2I-05 | Reroute notification window | 4 hours | 1–12h | Time to notify customer after reroute decision |
| CP-B2I-06 | Install completion OTP timeout | 15 minutes | 5–30 min | Time window for OTP verification at install completion |
| CP-B2I-07 | Speed test result lower bound (install pass) | TBD | 40–80% of plan speed | Minimum speed test result for install to pass verification |
| CP-B2I-08 | Booking drop attribution window | 48 hours | 24–72h | Window for attributing booking drop cause post-terminal |
| CP-B2I-09 | Booking escalation to ops threshold | 3 count | 2–5 | Number of failures before ops escalation triggers |
| CP-B2I-10 | Max active bookings per CSP | 10 count | 5–25 | Capacity ceiling per CSP at any time |
| CP-B2I-11 | Booking hold period before drop | 72 hours | 48–120h | How long a booking is held before being dropped |
| CP-B2I-12 | Install outcome recording SLA | 2 hours | 1–6h | Time CSP has to record structured outcome after install attempt |
| CP-B2I-13 | Truth divergence investigation SLA | 24 hours | 12–48h | Time for ops to resolve truth conflicts (§10) |
| CP-B2I-14 | Reroute customer notification SLA | 1 hour | 0.5–4h | Time to notify customer after reroute initiated |
| CP-B2I-15 | Incomplete-booking first nudge timeout | TBD hours | 4–24h | How long before first nudge when booking details incomplete (pre-S1 execution layer) |
| CP-B2I-16 | Incomplete-booking closure timeout | TBD days | 3–7d | How long before closure proposal for persistently incomplete booking (pre-S1 execution layer) |
| CP-B2I-17 | Install-contact capture prompt timeout | TBD hours | 12–48h | How long after S1 before prompting install-contact capture (execution layer) |
| CP-B2I-18 | Install-contact resolution timeout | TBD days | 3–7d | How long before dropping for unresolved install-contact (execution layer — INV-B2I-02) |
| CP-B2I-19 | CSP slot proposal timeout | TBD hours | 12–48h | CSP silence window before reroute (execution layer — triggers CSP_SILENCE_TIMEOUT) |
| CP-B2I-21 | Final closure options timeout | TBD days | 3–7d | Window after structured closure options are sent before S13 drop |

### 19.2 — State Machine & Personalization Parameters (CP-B2I-20, CP-B2I-22..28) *(SPR v2.5 Section 1)*

Govern OS state machine behavior and personalization. Referenced by named OS states (S5, S8, S10) and personalization contract (§7).

| Parameter ID | Name | Default | Range | Rationale |
|---|---|---|---|---|
| CP-B2I-20 | Customer response window | 48 hours | 24h-72h (3x typical response latency) | How long customer has to respond to slot proposal before escalation sequence begins. Personalized per §7. |
| CP-B2I-22 | Post-confirmation dispatch window | TBD hours | 12–48h | Time from slot confirmation (S8) to install attempt (S10) |
| CP-B2I-23 | S10 outcome recording timeout | TBD hours | 2–8h | CSP silence window after install attempt started |
| CP-B2I-24 | Reroute ceiling | TBD | 2–5 | Max reroutes before ops escalation or drop (INV-B2I-16) |
| CP-B2I-25 | Reschedule tolerance | 1 | 1–3 | Max reschedules before closure proposal. Personalized per §7. (INV-B2I-17) |
| CP-B2I-26 | Intent decay rate | Standard | Slow/Standard/Fast | How quickly intent weakens without forward signals. Personalized per §7. |
| CP-B2I-27 | Escalation channel sequence | WA→IVR→Push | Configurable | Channel order for escalation. Personalized per §7. |
| CP-B2I-28 | Communication language | Hindi | Per app setting | Language for all system messages. Personalized per §7. |

### 19.3 — Cross-OS References & Watchdog SLA

| Parameter ID | Name | Default | Range | Rationale |
|---|---|---|---|---|
| CP-CM-22 | IDENTITY_RESOLUTION_COMPLETED — B2I OS SLA | 5 min | 2–15 min | *(v3.2 — I-CM-IDN-01)* Time from IDENTITY_RESOLUTION_COMPLETED receipt to SI ↔ customer_id binding update. **Owned by CM OS (SPR Section 7 — CM OS params). B2I OS is a consumer — this row is a reference only.** |
| CP-B2I-29 | ACTIVATION_WATCHDOG_ALERT investigation deadline | 2 hours | 1–4h | *(v3.2 — AMD-ESR-03)* Time from ACTIVATION_WATCHDOG_ALERT to B2I OS determination of supply-side vs customer-side. |
| CP-CM-PROVISIONAL-SI-PURGE-COOLDOWN | Provisional SI purge cooldown (SPR canonical: CP-CM-31) | 7 days | 1–30 days | *(v5.1 — AMD-CM-19)* Time a PROVISIONAL SI B2I has not yet adopted (no `BOOKING_FINAL_INTENT_CAPTURED`) may remain before CM OS purges it via `SERVICE_INSTANCE_PURGED`. **Owned by CM OS (SPR Section 7). B2I OS is a consumer — this row is a reference only.** Miss this window and the SI B2I was tracking is gone; a fresh one mints on the customer's next intent. |

---

## APPENDIX A — Signal-to-Consumer Mapping

*[Full 53-signal mapping from v2.0 appendix. Categories A (10), B (13), C (15), D (14), E (9), F (6 deferred). All signals traced to transition/fact/primitive/metric/conflict/profile consumers. See separate appendix document for complete mapping.]*

---

## APPENDIX B — Required Outputs Detail

*[Full 9-output specifications from v2.0 §14. Each output with truth break, Constitution rule, states affected, what it produces, and product translation guidance. See separate appendix document for complete specifications.]*

---

*End of Booking-to-Install OS v5.0 — DRAFT*
*Boundary test applied June 22, 2026. Removed items logged in `boundary test os/b2i-os-workflow-level-doc.md`.*
*The OS does not need to be clever. It needs to be honest.*
