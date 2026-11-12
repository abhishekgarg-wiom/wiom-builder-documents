# Customer Access Entitlement OS — v2.0 (Locked) + Amendments Merged

> **What this document is:** the current locked Customer Access Entitlement OS doc
> (v1.3.1), merged with every amendment found in `working_amendments/` for this OS, laid
> out in the doc's own original section format — not a review report. Every place where
> the locked text and an amendment don't cleanly combine, or where this agent cannot
> determine the right call from source content alone, is marked inline with **[FOR HUMAN
> REVIEW — see #N]** and listed at the end. Nothing ambiguous has been silently resolved.

---

## §0 — Scope

CAEO governs resolved customer access entitlement truth: whether a customer has internet
access, computed by resolving customer entitlement state against supply availability (CL
OS state).

**v1.3 temporary scope extension:** CAEO may emit *limited derived obligation* signals
(`SUPPLY_RECHARGE_NEEDED` / `SUPPLY_RECHARGE_RESOLVED`) for CSP-side supply continuity —
when CAEO detects customer access is or will be impacted by supply unavailability, it can
tell the CSP "you need to act." This is explicitly bounded: only fires on supply-related
impact; does not own task lifecycle (TAS owns display); does not track whether the CSP
acted; does not escalate if the CSP doesn't act; does not prescribe how the CSP recharges.
**V2 migration note:** once a Connection Obligation Layer (COL) exists, this
obligation-emission responsibility moves out of CAEO entirely and CAEO reverts to pure
access authority — the doc is explicit this is a temporary extension, not permanent
design.

**STA-82 (ISP Renewal Task PRD v2.1):** the ISP renewal cycles, the cycles waiting while
the serving CSP holds C-01 open obligations, and the C-01 count (Section 8) are held by a
system that engineering names. Dhruv Mathur's preference (2026-11-04) is that it is not
CAEO. CAEO supplies the customer-paid test (INV-CAEO-OB-02). **[FOR HUMAN REVIEW — see #8]**

**Merged (historical, already in the locked text):** the v1.2 → v1.3 amendment
(`RT_2_CAEO_v1_3_Amendment.md`, 2026-04-11, "v1.3 SCOPE EXTENSION") is the amendment that
produced the temporary-scope-extension paragraph above — it is already fully present in
this locked text and is not a pending item.

*No pending amendment targets §0 beyond the above, already-merged one.*

---

## Section 1 — Objective / Ontological & Instantiation Scope

**Objective:** prevent the system from conflating customer access entitlement with
connection supply state, so "does this customer have internet right now?" has exactly one
authoritative answer that all downstream surfaces (customer app, captive portal, SR OS)
consume rather than independently infer.

**§1.1 Ontological scope:** CAEO is *not* a pure entitlement ledger. It's a resolution
layer combining two independent inputs — (1) entitlement validity from customer payment
truth, and (2) supply availability from CL OS — into one resolved output. Entitlement
validity is one input; supply state is the other; CAEO's state is the resolved answer, not
either input alone.

**§1.2 Instantiation scope:** a CAEO record is created only when CL OS enters ACTIVE for a
connection (T1). Before activation, customer payment truth exists in the payment domain
(CUSTOMER_RECHARGE_VALIDATOR) but CAEO has no record — deliberately, since resolved access
state is meaningless without an active connection to enforce it on. Consequence: if
customer recharge expires, or a payment reversal occurs, before a connection is ever
activated, that's a payment/commercial event CAEO never sees — CAEO governs
post-activation access only.

*No amendment targets this section directly.*

---

## Section 2 — Primitive Mapping

| Primitive | How CAEO implements it |
|---|---|
| **P1 — User Centricity** | Resolved access state determines whether a paying customer can use the internet on their active connection — governed here, not inferred from CL OS supply state alone. |
| **P8 — Transparency & Role-Appropriate Visibility** | CAEO is the truth signal for what the customer app shows as service status, what the captive portal renders, and what SR OS receives as classification input. Customer sees access state only — not CSP recharge state, supply internals, or extension computation logic. |
| **P4 — Risk Centralization** | Absorbs the complexity of dual-recharge truth (CSP + customer) so no downstream surface independently determines access eligibility — one OS, one resolved state, one answer. |

**Primitive rule:** traces to P1, P4, P8. Without CAEO, P1 is violated (customer experience
depends on unresolved ambiguity between two recharge systems) and P8 is violated (no single
truth surface for customer-app rendering).

*No amendment targets this section directly.*

---

## Section 3 — State Definitions (3 states, below the 7-state founder review threshold)

- **CAEO_STATE_ENABLED** — Customer holds valid entitlement AND connection supply is
  active; both inputs satisfied, internet works. Entered via T1, T3, or T5a. Structural
  properties: traffic passes; customer app shows active status; SR OS receives ENABLED as
  mandatory classification input; captive portal inactive.
- **CAEO_STATE_BLOCKED** — Entitlement invalid (no active recharge covers the connection);
  runtime experience resolved through current CL OS state. Entered via T1-edge, T2, T5b, or
  T6. If CL OS = ACTIVE: captive portal enforced, recharge prompt shown. If CL OS = PAUSED:
  full cut, no captive portal (supply-level cut dominates). App shows "recharge needed." SR
  OS receives BLOCKED as mandatory classification input. **INV-CAEO-04:** a BLOCKED
  customer on an ACTIVE connection does not affect CSP SLA, quality score, or enforcement
  posture.
- **CAEO_STATE_BLOCKED_BY_SUPPLY** — CL OS = PAUSED. A resolved state incorporating supply
  unavailability, not an independent supply assessment. Entitlement validity is preserved
  and tracked internally; the entitlement clock keeps running (not paused); a cumulative
  supply disruption counter increments. If cumulative_supply_disruption >=
  P_CAEO_EXTENSION_THRESHOLD at entitlement expiry, entitlement is extended (T7). App shows
  "service interrupted" (distinct from "recharge needed"). Full cut, no captive portal. On
  entry: checks for an open supply obligation — if one exists (proactive), escalates it to
  REACTIVE on the same obligation_ref and TAS updates the existing task (not a new one); if
  none exists, creates a new obligation and TAS creates a new task.

**Pending amendment content affecting this section:**

- **v1.4 Amendment** (`1_CAEO_v1_4_Amendment.md`, v1.3.1 → v1.4, 2026-05-04, **Status:
  DRAFT**) clarifies CAEO's state during Connection Lifecycle OS's `PENDING_DEACTIVATION`
  state — explicitly **no new CAEO state is added** for this case; the existing 3-state set
  above is unchanged, the clarification is purely behavioral/interpretive. This amendment
  is part of a 7-document "Customer-Initiated Connection Rescue" package (spanning CAEO, CL
  OS, Asset Custody OS, ESR, the Runtime Architecture registry, Demand & Allocation OS, and
  Capacity & Coverage OS) whose own governing Founder Approval Brief lists 3 explicit
  "Founder Decision Required" items still open. **PENDING** — not merged.
  **[FOR HUMAN REVIEW — see #2]**

---

## Section 4 — Risk / Overlay Dimensions

N/A — no orthogonal behavioral dimensions. Customer access is binary (entitled or not),
modified only by supply availability. No risk tiers, no escalation overlays.

*No amendment targets this section directly.*

---

## Section 5 — System Lever Inventory (4 levers, below the 10-lever founder review threshold)

1. **CAEO_LEVER_ENFORCE_CAPTIVE_PORTAL** — emits access-block *intent*; the device/network
   enforcement layer executes the actual blocking/portal rendering — CAEO never issues
   device commands directly. Triggered on transition to BLOCKED while CL OS = ACTIVE.
   Scope: single connection. Reversed on CUSTOMER_RECHARGE_CONFIRMED (T3).
2. **CAEO_LEVER_RELEASE_CAPTIVE_PORTAL** — emits access-enable intent; enforcement layer
   restores full internet. Triggered on transition to ENABLED from BLOCKED (T3/T5a).
   Re-applied on next CUSTOMER_RECHARGE_EXPIRED.
3. **CAEO_LEVER_EXTEND_ENTITLEMENT** — extends entitlement end_timestamp by cumulative
   supply disruption duration; emits CUSTOMER_ENTITLEMENT_EXTENDED. Explicitly a
   customer-side access fairness mechanism, **not** a billing recomputation/refund/credit —
   no money moves, no invoice changes. Triggered when cumulative_supply_disruption >=
   P_CAEO_EXTENSION_THRESHOLD (T7). One-time per qualifying disruption period; irreversible
   once applied; new disruptions accrue fresh (INV-CAEO-09).
4. **CAEO_LEVER_EMIT_ACCESS_STATE** — publishes current resolved access state to all
   downstream consumers (customer app, SR OS, Visibility/RMS) on every transition.
   Informational only.

**Warning in-doc (RECON FIX-CRIT-030):** CUSTOMER_RECHARGE_CONFIRMED,
CUSTOMER_RECHARGE_EXPIRED, and CUSTOMER_PAYMENT_REVERSED are pending ESR ratification
(event numbers TBD) — these transitions cannot deploy until ratified. [REQUIRES HUMAN
DECISION — carried from the locked text itself, not introduced by this merge.]

**Pending amendment content affecting this section:**

- **v1.6 Amendment** (`CAEO_v1_6_Amendment_Remove_Plan_Extension_Change_Spec.html`, "CAEO
  Plan Extension Removal — Domain Boundary Correction," v1.0, **Status: Draft**,
  2026-06-24) proposes **removing lever 3, `CAEO_LEVER_EXTEND_ENTITLEMENT` (T7), in its
  entirety**, as a domain-boundary correction. Its own baseline field states "Customer
  Access Entitlement OS v1.3.1 (LOCKED, March 19 2026) + v1.4 Amendment + v1.5 Amendment" —
  i.e. it treats both still-unmerged v1.4 and v1.5 as already-adopted baseline. **PENDING**
  — not merged; lever 3 above is shown as still active/locked. **[FOR HUMAN REVIEW — see
  #3]** This removal, if approved, has downstream effects on Section 6 (T2's locked
  evaluation order) and Section 9/13 (extension-specific invariants and trade-off 1) that
  the amendment's own text does not address — see **[FOR HUMAN REVIEW — see #6]**.

---

## Section 6 — State Transition Logic (9 named transitions incl. T1-edge)

- **T1 (Initial Enablement):** CL_CONNECTION_ACTIVATED + valid customer entitlement exists
  -> ENABLED. Evaluated immediately at activation.
- **T1-edge:** activation without valid entitlement -> instantiates directly into BLOCKED;
  connection is structurally active but customer has no entitlement so captive portal
  enforces from the first moment.
- **T2 (Customer Recharge Expiry):** ENABLED -> BLOCKED on CUSTOMER_RECHARGE_EXPIRED, gated
  by entitlement end + P_CAEO_GRACE_WINDOW <= now AND CL OS = ACTIVE. **Locked evaluation
  order:** (1) extension check first — if cumulative_supply_disruption >= threshold, T7
  fires and expiry is deferred, stop; (2) grace window second — if grace > 0 and unelapsed,
  defer, and a recharge during grace fires T3 instead; (3) access block last.
  **STA-82 (ISP Renewal Task PRD v2.1):** T2 does not close or dissolve an open supply
  recharge obligation.
- **T3 (Customer Recharge Confirmation):** BLOCKED -> ENABLED on
  CUSTOMER_RECHARGE_CONFIRMED, gated by CL OS = ACTIVE AND new entitlement end > now. Resets
  cumulative_supply_disruption to 0 (INV-CAEO-09); prior entitlement archived. If
  CUSTOMER_RECHARGE_CONFIRMED arrives while in BLOCKED_BY_SUPPLY, it's recorded in payment
  truth but is a no-op for transition purposes (CL OS isn't ACTIVE) — entitlement is
  re-verified at T5a/T5b instead.
- **T4 (Supply Loss):** ENABLED or BLOCKED -> BLOCKED_BY_SUPPLY on CL OS -> PAUSED. Records
  prior_access_state (audit-trail only since v1.1/B-CA-1 — not used in T5a/T5b resolution)
  and supply_disruption_start; entitlement end_timestamp is not modified.
- **T5a (Supply Restoration -> Enabled):** BLOCKED_BY_SUPPLY -> ENABLED on CL OS -> ACTIVE
  (activation_source = RESUME), gated by entitlement re-verified from payment truth as
  valid. cumulative_supply_disruption += elapsed disruption time. **STA-82:** no obligation
  closes here; an open obligation closes only when the CSP's claim closes its task.
- **T5b (Supply Restoration -> Blocked):** BLOCKED_BY_SUPPLY -> BLOCKED when re-verified
  entitlement is invalid/expired. Extension check runs first (disruption time added, then
  threshold check) — if now-sufficient, T7 fires and may resolve to ENABLED instead.
- **B-CA-1 fix (v1.1), applies to both T5a/T5b:** re-verifies entitlement from current
  payment truth rather than trusting the prior_access_state recorded at T4 entry — fixes
  the v1.0 gap where a payment reversal during BLOCKED_BY_SUPPLY had no transition path.
- **T6 (Payment Reversal):** ENABLED -> BLOCKED on CUSTOMER_PAYMENT_REVERSED, gated by the
  reversal invalidating the active entitlement AND CL OS = ACTIVE. **STA-82:** T6 does
  not close or dissolve an open supply recharge obligation.
- **T7 (Entitlement Extension):** not a state change itself — modifies entitlement
  end_timestamp within the current state, deferring T2/resolving T5b. new_entitlement_end =
  current_entitlement_end + cumulative_supply_disruption; emits
  CUSTOMER_ENTITLEMENT_EXTENDED; resets cumulative_supply_disruption to 0. Computed only
  from system-verified BLOCKED_BY_SUPPLY duration — no manual extension path, no ops
  override.
- **T8 (Connection Deactivation / CAEO record closure):** any state -> terminal/closed on
  **`CL_DEACTIVATION_INITIATED`**. Irreversible; record archived with final state,
  timestamps, and disruption data. Does not touch payment truth — any remaining entitlement
  stays in the payment domain for a future connection activation. **STA-82:** closing the
  record does not close an open supply recharge obligation. ISP renewal cycles keep
  opening obligations on a connection in PENDING_DEACTIVATION or DEACTIVATED, the same as
  on a PAUSED connection. The system that tracks ISP renewal cycles (named by engineering)
  keeps them after the record closes.

**Pending amendment content affecting this section:**

- **v1.4 Amendment** (DRAFT, see Section 3) moves the **T8 trigger event** from the
  currently-locked `CL_DEACTIVATION_INITIATED` (shown above) to **`CL_CONNECTION_DEACTIVATED`**,
  and adds a new FACT event, **`CAEO_RESCUE_INTENT`**. The amendment's own text states "No
  new invariants. No existing invariants amended," and it preserves BDN-SYSTEM-01. This is
  a concrete, specific change to a currently-locked trigger binding — not merely an
  interpretive clarification. **PENDING** — same 3-open-decision package as Section 3.
  **[FOR HUMAN REVIEW — see #2]**

- **v1.5 Amendment** (`CAEO_v1_5_Amendment_Recharge_Reevaluation.md`, v1.4 → v1.5, and RV
  (Recharge Validator) v1.2 → v1.3, 2026-05-28, **Status: APPROVED**) adds a new event,
  **`CAEO_ENTITLEMENT_REFRESHED`**, to solve the narrower half of the "Obligation
  Evaluation Gaps" proposal's Gap 2 (a customer already `ENABLED` who recharges without any
  signal being emitted — i.e., a recharge that doesn't correspond to any of T1–T8 above
  because the customer never left ENABLED). This amendment is explicitly **approved**, but
  its own text declares its baseline as "CAEO OS v1.4" — a version that is itself still
  only DRAFT with 3 open founder decisions in its governing brief. It is not stated whether
  `CAEO_ENTITLEMENT_REFRESHED` also resets `cumulative_supply_disruption` the way T3 does
  per INV-CAEO-09 — that invariant's reset rule names T3 specifically, not this new event.
  **[FOR HUMAN REVIEW — see #4]**

- **CL-State-Guard Amendment** (`CAEO_CL_State_Guard_Change_Spec.html`, "CAEO CL-State
  Guard — Proactive Obligation Suppression," v1.0, **Status: Draft**, 2026-06-24) adds a
  `cl_state` guard to **Flow 8** — the obligation-evaluation flow described in this OS's
  §8 (the RV `RECHARGE_WINDOW_APPROACHING` -> proactive-obligation lookup logic) — to
  suppress proactive obligations for connections in Connection Lifecycle's
  `PENDING_DEACTIVATION` or `DEACTIVATED` states. This does not change T1–T8 themselves but
  adds a precondition to obligation creation described in §8 below. Its baseline field
  states "CAEO OS v1.4 (cl_state mirroring added in recharge-rescue-fix amendment)" —
  again treating the still-draft v1.4 as adopted. **PENDING** — not merged.
  **[FOR HUMAN REVIEW — see #2]**

---

## Section 7 — Consequence Mapping

- ENABLED -> BLOCKED (T2, T6): device/network enforcement layer activates captive portal +
  block (CAEO_TRIGGER_BLOCK_ACCESS); Visibility/RMS shows "recharge needed"; SR OS receives
  BLOCKED as mandatory (not sole) classification input.
- BLOCKED -> ENABLED (T3, T5a): enforcement layer restores access
  (CAEO_TRIGGER_ENABLE_ACCESS); Visibility/RMS shows active service; SR OS receives
  ENABLED.
- Any -> BLOCKED_BY_SUPPLY (T4): Visibility/RMS shows "service interrupted"; SR OS receives
  BLOCKED_BY_SUPPLY.
- Entitlement extended (T7): Visibility/RMS shows updated plan end date.
- **No outbound consequences to:** CL OS (unidirectional dependency, CAEO never writes
  back), Compensation OS (customer recharge doesn't touch CSP entitlement/payout), Quality
  OS (CAEO never writes to Quality OS; any Quality scope effects of CL OS PAUSED are
  CL/Quality's business).

**Pending amendment content affecting this section:** the new events introduced by the
pending v1.4 and v1.5 amendments (`CAEO_RESCUE_INTENT`, `CAEO_ENTITLEMENT_REFRESHED`) would
each need a consequence-mapping row of their own (target surface, trigger ID, effect) once
merged, but neither amendment's own text was mapped by Agent 2.6 in enough structural
detail to state those rows here without guessing at the effect column. If `T7` is removed
per the pending v1.6 amendment (Section 5), the "Entitlement extended (T7)" row above would
also need removal — not made here since v1.6 is unmerged. Not restated in structured form
pending human confirmation. **[FOR HUMAN REVIEW — see #6]** (T7-removal ripple only; the
new-event rows are a drafting gap, not a conflict, and are not separately numbered.)

---

## Section 8 — Cross-OS Interfaces

**Reads-from:**
- CL OS v2.0: `CL_CONNECTION_ACTIVATED` (Fact) -> T1/T1-edge instantiation;
  `CL_CONNECTION_PAUSED` (Fact) -> T4; `CL_CONNECTION_ACTIVATED` (activation_source=RESUME)
  -> T5a/T5b; **`CL_DEACTIVATION_INITIATED`** (Fact) -> T8.
- CUSTOMER_RECHARGE_VALIDATOR (named surface, no state store):
  `CUSTOMER_RECHARGE_CONFIRMED` -> T3; `CUSTOMER_RECHARGE_EXPIRED` -> T2;
  `CUSTOMER_PAYMENT_REVERSED` -> T6.
- RV (Recharge Validator): `RECHARGE_WINDOW_APPROACHING` (Fact) -> proactive obligation
  evaluation (ISP recharge window ending) -> potential `SUPPLY_RECHARGE_NEEDED`
  (PROACTIVE). Consumption logic (this is "Flow 8," referenced by the pending CL-State-Guard
  amendment below): look up entitlement for the connection; no record -> log + no emission
  (conservative, FM-CAEO-RN-01); entitlement beyond window_end -> create/no-op obligation +
  emit if none is open for that ISP renewal cycle (STA-82); entitlement not beyond
  window_end -> no emission (no paying customer
  beyond that date).

**Writes-to:**
- SR OS v1.4 (SRS): `CAEO_ACCESS_STATE_CHANGED` on every transition — mandatory
  classification input; SR OS classification engine retains final categorization
  authority.
- Visibility OS v2.0 (RMS): `CAEO_ACCESS_STATE_CHANGED` (service status rendering) and
  `CUSTOMER_ENTITLEMENT_EXTENDED` (updated plan end date).
- TAS (Task Allocation Service): `SUPPLY_RECHARGE_NEEDED` (proactive from
  `RECHARGE_WINDOW_APPROACHING` or reactive from BLOCKED_BY_SUPPLY entry) creates/updates
  CSP task, one per ISP renewal cycle (STA-82); `SUPPLY_RECHARGE_RESOLVED` follows only the
  CSP's claim on that task (STA-82) and never auto-resolves an open task. Each claim closes
  the claiming CSP's oldest open task on that connection that is not a repeat task; when
  the CSP holds only repeat tasks there, the claim is refused, with no payout and no
  window. The CSP's exit process still closes its open tasks, as today (STA-82).

**CUSTOMER_RECHARGE_VALIDATOR rationale:** a new named system surface (parallel to
RECHARGE_VALIDATOR) with no state store, bridging the payment gateway into the canonical
event bus. Exists because Payment & Settlement OS v3.4 governs CSP-side settlement money
only and has no authority over customer payment truth. **Canonicalization-only
constraint:** format validation and canonical event emission only — does not compute
entitlement timestamps, plan durations, or reversal eligibility (those pass through from
the payment gateway). Any business logic beyond canonicalization requires a full Customer
Billing Service, not incremental absorption into this surface. Sole emitted events:
`CUSTOMER_RECHARGE_CONFIRMED`, `CUSTOMER_RECHARGE_EXPIRED`, `CUSTOMER_PAYMENT_REVERSED`.
**OI-CAEO-01 resolved:** CRV-SPEC-01 v1.0 produced and locked concurrently.

**New v1.3 output events:**
- **SUPPLY_RECHARGE_NEEDED** (Fact, derived obligation; emitter CAES; partition key
  connection_id; consumer TAS): payload includes event_id, connection_id, csp_id,
  obligation_ref (reused across PROACTIVE->REACTIVE escalation), reason
  (PROACTIVE/REACTIVE), window_end, customer_entitlement_end, emitted_at. ESR annotation
  flags it explicitly as "NOT a primary CAEO state-transition event" — a derived conclusion
  under the temporary v1.3 scope amendment.
- **SUPPLY_RECHARGE_RESOLVED** (Fact, derived obligation; emitter CAES; consumer TAS):
  payload includes obligation_ref (matching the NEEDED event it resolves) and reason
  (SUPPLY_RESTORED/CUSTOMER_EXPIRED before STA-82). **STA-82:** it fires only when the CSP's
  claim closes the obligation's task, closing the obligation (status=RESOLVED). Supply
  restore (`CL_CONNECTION_ACTIVATED`(RESUME)) and entitlement expiry no longer resolve or
  dissolve an obligation. Engineering sets the reason value for a claim.

**Obligation tracking (supply_recharge_obligations table):** obligation_ref (PK),
connection_id, csp_id, window_end, reason (PROACTIVE|REACTIVE), status
(OPEN|RESOLVED|DISSOLVED, default OPEN), customer_entitlement_end, created_at, updated_at,
resolved_at; indexed on connection_id where status=OPEN. Lifecycle: CREATE on first NEEDED
emission; UPDATE on escalation (PROACTIVE->REACTIVE, same ref); RESOLVE on
the CSP's claim closing the obligation's task (STA-82); no DISSOLVE after STA-82.
**Constraint (STA-82):** one obligation per ISP renewal cycle. A cycle is 30 days; the
first starts when the serving CSP's last ISP renewal window ends with no window after it,
and each next one starts where the one before ends. A completed CSP reassignment starts a
new chain for the new CSP at that moment: its first cycle gets a task at once if it passes
the customer-paid test (INV-CAEO-OB-02), and the old CSP's waiting cycles end. The CSP
serving the connection holds at most C-01 OPEN obligations on it. C-01 is the ISP renewal
task limit: default 3; the Wiom Product team may set 1–5; SPR registration pending.
Obligations for repeat tasks (a task whose cycle overlaps an earlier task or window of the
same CSP on that connection) do not count. A cycle that starts while the serving CSP holds
C-01 OPEN obligations waits, unseen by the CSP; when one closes or C-01 rises, the earliest
waiting cycle gets its obligation if it still passes the customer-paid test. A CSP that no
longer serves the connection keeps its own OPEN obligations until it claims them or exits
(mirrored in INV-CAEO-OB-01). Deterministic dedup rule: same
connection_id + window_end + obligation_ref = same TAS task (TAS uses obligation_ref as its
candidate_id).

**Pending amendment content affecting this section:**

- **v1.4 Amendment** (DRAFT) would change the reads-from row above from
  `CL_DEACTIVATION_INITIATED` -> T8 to `CL_CONNECTION_DEACTIVATED` -> T8, and adds
  `CAEO_RESCUE_INTENT` as a new event whose direction (read or write) and target surface
  were not captured in enough detail by Agent 2.6 to add a row here. **PENDING** — same
  open-decision package as Section 6. **[FOR HUMAN REVIEW — see #2]**
- **v1.5 Amendment** (APPROVED, baseline v1.4) adds `CAEO_ENTITLEMENT_REFRESHED` as a new
  write-to event alongside `CAEO_ACCESS_STATE_CHANGED`; also bumps RV to v1.3 (the RV
  reads-from row above references RV without a version pin in the locked text, so this
  bump does not itself conflict with anything shown here). Not added as a confirmed row
  above pending resolution of #4/#2.
- **CL-State-Guard Amendment** (Draft) adds a `cl_state` precondition to the RV
  consumption logic ("Flow 8") shown in the Reads-from row above — proactive obligations
  would be suppressed when the connection's CL state is `PENDING_DEACTIVATION` or
  `DEACTIVATED`. **PENDING** — same package as Section 6. **[FOR HUMAN REVIEW — see #2]**
  **[FOR HUMAN REVIEW — see #7]**

**Confirmed unaffected:** per the amendment universe's own "What Does NOT Change" table
(in the CL OS-side Patch_5 amendment, checked by Agent 2.6 for CAEO relevance only), CAEO's
existing behavior of resolving its obligation on `RECHARGE_CONFIRMED` is explicitly stated
to be unchanged by that patch.

---

## Section 9 — Invariants (12 numbered INV-CAEO + 4 obligation invariants = 16 total)

- **INV-CAEO-01 (Single Access Authority):** CAEO is sole authority for resolved customer
  access state; no other OS/service/surface may independently compute it. Anchor: P1.
- **INV-CAEO-02 (Supply Truth Independence):** CAEO never writes to CL OS — strictly
  unidirectional CL OS -> CAEO. Customer events have zero effect on connection lifecycle.
  Anchor: BDN-SYSTEM-01.
- **INV-CAEO-03 (Terminological Separation):** all customer events use
  CUSTOMER_RECHARGE_/CUSTOMER_PAYMENT_ prefixes; unprefixed RECHARGE_EXPIRED/
  RECHARGE_CONFIRMED remain exclusively CSP events from RECHARGE_VALIDATOR — no ambiguous
  terminology may conflate the two domains. Anchor: BDN-SYSTEM-01.
- **INV-CAEO-04 (No CSP SLA Contamination):** a BLOCKED customer on an ACTIVE connection
  never touches CSP SLA/quality/enforcement posture; CAEO doesn't write to Quality OS.
  Anchor: P4.
- **INV-CAEO-05 (No CSP Compensation Impact):** customer recharge never affects CSP
  entitlement, CONNECTION_ENTITLEMENT credit, bonus tiers, or settlement — CSP economics
  run entirely off CSP recharge (Compensation OS v2.3). Anchor: Compensation OS v2.3.
- **INV-CAEO-06 (Entitlement Preservation Through Supply Interruption):** entitlement
  end_timestamp is never erased/invalidated during CL OS PAUSED; restoration re-evaluates
  the preserved entitlement. Anchor: P1.
- **INV-CAEO-07 (Extension from Verified Disruption Only):** extension computed
  exclusively from system-verified BLOCKED_BY_SUPPLY duration — no manual path, no ops
  override, fully deterministic against P_CAEO_EXTENSION_THRESHOLD. Anchor: P4 +
  Automation Framework §5.2.
- **INV-CAEO-08 (Dual Truth, Single Experience):** access requires both supply active AND
  entitlement valid; supply-level cut dominates (full cut, no portal) when CL OS = PAUSED;
  portal appears only when supply is active but entitlement missing. Anchor: BDN-SYSTEM-01
  truth table.
- **INV-CAEO-09 (Post-Extension Disruption Reset):** after T7, cumulative_supply_disruption
  resets to 0; a new accumulation cycle begins; no cap on extension count per entitlement
  period. A BLOCKED_BY_SUPPLY interval = one continuous T4-entry-to-T5-exit period;
  multiple intervals accumulate additively within a cycle. Also resets on new recharge
  (T3). Anchor: P1.
- **INV-CAEO-10 (Extension Is Access Fairness, Not Billing):** extension is not a billing
  recomputation/refund/credit — no money moves, no invoice changes; no downstream system
  may treat CUSTOMER_ENTITLEMENT_EXTENDED as a financial event. Anchor: BDN-SYSTEM-01.
- **INV-CAEO-11 (Concurrency Resolution Rule):** simultaneous/near-simultaneous events
  resolve using current CL OS supply truth after applying the full concurrent event set,
  not raw arrival order — when CL OS = PAUSED, resolved state is BLOCKED_BY_SUPPLY
  regardless of entitlement status. Documents the v1.0 B-CA-1 gap (payment reversal during
  BLOCKED_BY_SUPPLY had no transition path since T6 requires from-state ENABLED) and its
  v1.1 fix (T5a/T5b re-verify from payment truth instead of trusting stale
  prior_access_state). Anchor: INV-CAEO-08.
- **INV-CAEO-12 (Idempotency and Replay Safety):** state transitions are idempotent —
  resolved state is always recomputable from the two authoritative inputs (entitlement
  end_timestamp vs. now; current CL OS state); duplicate/replayed events that don't change
  either input produce no transition. Anchor: ESR EC-01 + SS-03.
- **INV-CAEO-OB-01:** at most C-01 OPEN supply recharge obligations per CSP per
  connection_id, one per ISP renewal cycle; obligations for repeat tasks do not count
  (STA-82).
- **INV-CAEO-OB-02:** SUPPLY_RECHARGE_NEEDED only emitted for an ISP renewal cycle that
  passes the customer-paid test: the customer entitlement, as it stands when checked, ends
  after the cycle's start (ending exactly at the start fails). Checked at the warning before
  a window ends, the cycle start, a customer recharge during the cycle, the close of one of
  the serving CSP's tasks or a rise in C-01, and a completed CSP reassignment. This includes
  a past cycle the customer paid into, when its task opens after the entitlement has ended.
  A cycle that failed its last check never gets a task later (STA-82).
- **INV-CAEO-OB-03:** escalation (PROACTIVE->REACTIVE) must reuse the same
  obligation_ref — never a second obligation for the same ISP renewal cycle (STA-82).
- **INV-CAEO-OB-04:** SUPPLY_RECHARGE_RESOLVED must reference a valid open obligation_ref —
  never emitted for non-existent or already-closed obligations.

**Unresolved / pending invariant proposals:**

- **`CAEO_v1_3_1_Amendment_Proposal.md`** ("Obligation Evaluation Gaps," v1.1,
  2026-04-30, **Status: PROPOSAL — Pending Leadership Review**, Author: Satyam (Founder))
  identifies two obligation-evaluation gaps — (1) recharge occurring while a connection is
  `BLOCKED_BY_SUPPLY`, and (2) recharge occurring after the Recharge Validator has already
  no-op'd — and proposes a sweeping "Unified Obligation Evaluation via Live RV Query"
  mechanism plus two new invariants, **`INV-CAEO-OB-05`** and **`INV-CAEO-OB-06`** (these
  would sit alongside OB-01 through OB-04 above). This proposal has never been resolved to
  APPROVED or REJECTED in any file found by Agent 2.6. **Still PENDING.**

- The later, **approved** v1.5 amendment (2026-05-28, see Section 6) solves only Gap 2's
  narrower slice, via a different and smaller mechanism (`CAEO_ENTITLEMENT_REFRESHED`) than
  the proposal's unified approach. No document states that v1.5 supersedes, withdraws, or
  rejects the broader proposal — so `INV-CAEO-OB-05`/`INV-CAEO-OB-06` and the "Unified
  Obligation Evaluation" mechanism remain formally un-adjudicated, and **Gap 1 (recharge
  during `BLOCKED_BY_SUPPLY`) remains entirely unaddressed by any approved amendment** —
  notably, INV-CAEO-11 above already documents that T5a/T5b re-verify entitlement from
  payment truth on supply restoration, which narrows but does not eliminate Gap 1 (a
  recharge during BLOCKED_BY_SUPPLY is captured at the *next* T5a/T5b evaluation, not
  signaled at the moment it happens). **[FOR HUMAN REVIEW — see #4]**

*v1.4's own text states explicitly "No new invariants. No existing invariants amended" —
so nothing from v1.4 changes this section either way, independent of its own draft status.*

*If v1.6's proposed removal of lever T7 (Section 5) were adopted, INV-CAEO-07, -09, and
-10 above — all three of which are written entirely in terms of the extension mechanism —
would need consequential amendment or retirement. v1.6's own text does not address this.
Not made here since v1.6 is unmerged. **[FOR HUMAN REVIEW — see #6]***

---

## Section 10 — Message Block Hooks

CAEO is customer-facing, not CSP-facing — CSPs receive no state-change communications from
CAEO (CSP and customer recharge domains are structurally separate and CSP has no action on
customer access state). Communication required per state: ENABLED (implicit — app shows
active status), BLOCKED (captive portal recharge prompt + app "recharge needed"),
BLOCKED_BY_SUPPLY (app "service interrupted"), CUSTOMER_ENTITLEMENT_EXTENDED (app shows
updated plan end date). PCA (the CSP-facing comms policy) does not apply here, though the
P8 role-appropriate-visibility principle still does: customer sees access state and plan
dates only — never CSP recharge state, supply internals, disruption computation, or
extension threshold logic. **Language standard:** Hindi-primary, budget-Android-first,
copy must pass the "Jitne din recharge, utne din Net" comprehension bar.

*No amendment targets this section directly.* (If T7/extension were removed per the
pending v1.6 amendment, the CUSTOMER_ENTITLEMENT_EXTENDED communication line above would
also need removal — see review item #6 — but this is not made here since v1.6 is
unmerged.)

---

## Section 11 — Partner-Facing Policy Surface

N/A — CAEO generates no CSP-visible communication or policy. CSPs are not informed of
individual customer access states; the domains are kept strictly separate. CSP operational
surface area belongs to Visibility OS v2.0 and CL OS v2.0. If future product needs surface
CSP visibility into customer recharge patterns (e.g. retention), this section would need
amendment — until then, strict separation.

*No amendment targets this section directly.*

---

## Section 12 — Non-Goals

Does not: define connection lifecycle (CL OS v2.0); define CSP recharge validation
(RECHARGE_VALIDATOR); define CSP economics (Compensation OS v2.3); define SLA
measurement/scope (Quality OS v1.12 — CAEO never writes to Quality OS or asserts scope
changes); define complaint classification logic (SR OS v1.4 — CAEO is a mandatory input,
not the classifier); define device management (Asset Custody OS v1.8 — CAEO triggers
portal intent, ACS owns device state); define customer billing/payment processing
(CUSTOMER_RECHARGE_VALIDATOR/payment gateway); define customer pricing/plan
structure/duration (product/commercial); define captive portal content/UX (product);
govern pre-activation entitlement (payment domain, per §1.2).

*No amendment targets this section directly.* The pending v1.6 amendment (Section 5)
frames lever T7's removal as a "Domain Boundary Correction," which is consistent with —
not contradictory to — this section's existing boundary lines; it does not itself add or
change a Non-Goal statement.

---

## Section 13 — Trade-offs Accepted (5)

1. **Entitlement clock runs during supply interruption, mitigated by extension** — chooses
   a simple running clock with post-hoc extension over real-time clock pause (which would
   need bidirectional CAEO<->CL OS coupling). Guardrail: 0% of entitled customers should
   experience BLOCKED_BY_SUPPLY beyond threshold without eventual extension. Flip trigger:
   if delayed-display confusion drives >5% "wrong end date" tickets among BLOCKED_BY_SUPPLY
   cases, reconsider real-time pause.
2. **No grace period by default** — P_CAEO_GRACE_WINDOW = 0, immediate enforcement, tunable
   without amendment (Operational tier). Flip trigger: measurable drop in recharge
   conversion from customers churning at the portal instead of recharging.
3. **Supply precedence in runtime experience** — when both supply and entitlement are down,
   customer sees "service interrupted," not "recharge needed" (avoids false urgency/trust
   loss from telling someone to recharge when the network is down anyway). Flip trigger: if
   the system can't gracefully support recharging mid-outage.
4. **Extension threshold filters small disruptions** — P_CAEO_EXTENSION_THRESHOLD default
   30 minutes; sub-threshold disruptions (router reboots, blips) are not compensated, to
   avoid churn from trivial extensions. Flip trigger: >5% of BLOCKED_BY_SUPPLY incidents
   draw complaints about being uncompensated.
5. **CAEO resolves access, not just entitlement** — gives up "ontological purity" (a
   single-concern OS) so that every downstream consumer gets one resolved answer instead of
   each independently recomputing supply x entitlement. Flip trigger: if the dual-input
   coupling makes CL OS changes force CAEO amendments, reconsider splitting into pure
   entitlement OS + separate resolution layer.

**Pending amendment content affecting this section:** trade-offs 1 and 4 above are both
framed entirely around the extension mechanism (lever T7). If v1.6's proposed removal of
T7 (Section 5) were adopted, both trade-offs would need re-examination or retirement —
v1.6's own text does not address either. Not made here since v1.6 is unmerged.
**[FOR HUMAN REVIEW — see #6]**

---

## Automation Framework Declaration

Must function without founder intervention in Autonomous Mode; not "complete" if it can't
run 30 days without the founder. **Calibration Mode:** first 2 evaluation cycles
post-launch — P_CAEO_GRACE_WINDOW and P_CAEO_EXTENSION_THRESHOLD are tunable; state machine
structure is not. **Autonomous Mode:** all transitions system-triggered; no human approves
access changes; no ops override can grant/revoke access; extension and portal enforcement
are fully deterministic.

*No amendment targets this section directly.* (P_CAEO_EXTENSION_THRESHOLD's Calibration-Mode
tunability would become moot if T7 is removed per the pending v1.6 amendment — folded into
review item #6 rather than listed separately.)

---

## Failure Modes (v1.3, 3 total)

- **FM-CAEO-RN-01:** RECHARGE_WINDOW_APPROACHING arrives with no entitlement record for the
  connection -> log warning, no emission (conservative — can't evaluate without entitlement
  truth).
- **FM-CAEO-RN-02:** SUPPLY_RECHARGE_NEEDED (proactive) emitted but RV receives
  RECHARGE_CONFIRMED before the CSP acts on this signal specifically (other
  channel/auto-detect) -> CL OS stays/returns ACTIVE; the obligation stays OPEN, and its
  task closes only when the CSP claims (STA-82).
- **FM-CAEO-RN-03:** duplicate RECHARGE_WINDOW_APPROACHING for the same
  connection+window_end -> obligation already OPEN, no-op, idempotent.

**Pending amendment content affecting this section:** the CL-State-Guard amendment
(Section 6/8) adds a suppression precondition to the same obligation-evaluation flow that
FM-CAEO-RN-01/02/03 describe; it does not itself add a new failure mode, but once merged
the flow description above should be re-checked against the new `cl_state` guard for
consistency. Not a numbered review item on its own — covered by item #2's general
version-chain caveat.

---

## Appendix A — Proposed ESR Amendment (v2.7 candidate)

All numbers/counts here are proposals, not final until merged at lock-time. Proposes
**CUSTOMER_RECHARGE_VALIDATOR** as a new named system surface (no state store,
canonicalization-only, parallel to RECHARGE_VALIDATOR). Proposes 5 new events:
CUSTOMER_RECHARGE_CONFIRMED, CUSTOMER_RECHARGE_EXPIRED, CUSTOMER_PAYMENT_REVERSED (all
emitted by CUSTOMER_RECHARGE_VALIDATOR), CAEO_ACCESS_STATE_CHANGED and
CUSTOMER_ENTITLEMENT_EXTENDED (both emitted by CAES). Full payload schemas given for each —
e.g. CAEO_ACCESS_STATE_CHANGED carries previous_state/new_state
(ENABLED/BLOCKED/BLOCKED_BY_SUPPLY/CLOSED), transition_id (T1...T8), trigger_event,
entitlement_end (nullable), and supply_state at time of transition;
CUSTOMER_ENTITLEMENT_EXTENDED carries original/extended entitlement_end,
cumulative_supply_disruption_sec, and the extension_threshold_sec in force at the time.

*Pending amendments (v1.4, v1.5) would each add further events here (`CAEO_RESCUE_INTENT`,
`CAEO_ENTITLEMENT_REFRESHED`) once merged — not added to this Appendix pending resolution
of review item #2.*

## Appendix B — Proposed SPR Amendment (v1.8 candidate)

Proposes 2 new Operational-tier parameters (P-numbers TBD, flagged RECON FIX-HIGH-017 as
pending SPR registration because they currently use a non-canonical P_OS_* name pattern):
**P_CAEO_GRACE_WINDOW** (default 0s, range 0-3600s — delay after entitlement expiry before
portal activates) and **P_CAEO_EXTENSION_THRESHOLD** (default 1800s/30min, range 60-86400s
— minimum cumulative disruption to trigger extension).

*If v1.6's T7 removal (Section 5) is adopted, P_CAEO_EXTENSION_THRESHOLD would become an
orphaned parameter — folded into review item #6.*

## Appendix C — Proposed RA Amendment (v2.7 candidate)

Proposes a new service, **Customer Access Entitlement Service (CAES)**, implementing CAEO
v1.1 with state domain "resolved customer access state per connection (3 states + terminal
closure, 9 transitions incl. T1-edge and T8)." Proposes the CUSTOMER_RECHARGE_VALIDATOR
named surface (same canonicalization-only constraint as above). Proposes a new state store,
**CustomerAccessStateStore**, keyed on connection_id, holding resolved state, entitlement
timestamps, and cumulative disruption tracking.

## Appendix D — Open Items (7)

- OI-CAEO-01 (CUSTOMER_RECHARGE_VALIDATOR spec) — **Resolved:** CRV-SPEC-01 v1.0 locked
  concurrently.
- OI-CAEO-02 — SR OS v1.4 amendment needed to add CAEO_ACCESS_STATE_CHANGED as a
  reads-from dependency, wording must preserve SR OS's final-categorization authority.
  **Blocking** SR OS integration.
- OI-CAEO-03 — Visibility OS v2.0 amendment needed for the two consumer events feeding
  customer app rendering. **Blocking** customer app.
- OI-CAEO-04 — the device/network enforcement layer that actually executes captive-portal
  blocking/rendering is undefined (ACS extension? separate surface? device-mgmt spec?);
  CAEO must not issue device commands directly. **Blocking core lever.**
- OI-CAEO-05 — customer app status/Hindi-copy rendering spec, product decision,
  non-blocking for OS lock.
- OI-CAEO-06 — Navigation Guide update to add CAEO for customer access questions; no CL OS
  amendment needed.
- OI-CAEO-07 — confirm Quality OS v1.12 correctly scopes measurement for CL-OS-PAUSED
  connections (CL/Quality interface question, not CAEO authority); non-blocking,
  clarification only.

*None of the pending amendments (v1.4, v1.5, v1.6, CL-State-Guard) resolve or reference any
of the 7 open items above; they remain open independent of the version-chain ambiguity in
review item #2.*

## Appendix E — Consultant Review Resolution Log (2 rounds, 15 total fixes)

**Round 1 (8 fixes):** kept CUSTOMER_RECHARGE_VALIDATOR canonicalization-only (no shadow
authority); added §1.1 Ontological Scope + Trade-off 5 distinguishing resolved-access-state
from pure entitlement; added §1.2 Instantiation Scope pinning CAEO creation to CL ACTIVE
and naming T1-edge; added INV-CAEO-09 (post-extension disruption reset); downgraded SR OS's
relationship to CAEO from "classifier" to "mandatory classification input" (SR OS keeps
final say); stripped all Quality-measurement assertions from CAEO (now defers entirely to
CL/Quality interface); added INV-CAEO-10 (extension is fairness, not billing); reworded all
appendices as "Proposed," with event/parameter counts marked TBD/provisional.

**Round 2 (7 fixes):** added architectural rationale for CUSTOMER_RECHARGE_VALIDATOR's
existence (PS governs CSP settlement money only, nobody else owns customer recharge
truth); tightened BLOCKED's definition to separate entitlement truth from runtime
experience; added INV-CAEO-11 (concurrency resolution — resolve from current CL truth
after the full concurrent event set, not arrival order); locked the T2 evaluation order
(extension check -> grace window -> access block); added INV-CAEO-12
(idempotency/replay safety); clarified enforcement ownership (CAEO decides, enforcement
layer executes on-device); sharpened INV-CAEO-09's accumulation boundary to explicit
"T4-entry-to-T5-exit" intervals.

## Version History

- **v1.0** (2026-03-19): initial release — 13 OSTF sections, 3 states, 7 transitions +
  T1-edge, 4 levers, 12 invariants, 5 trade-offs, extension mechanism with absolute
  threshold, CUSTOMER_RECHARGE_VALIDATOR introduced, grace window param (default 0), 5
  proposed ESR events, 2 proposed SPR params, 1 proposed service (CAES), 1 proposed named
  surface, 2 consultant review rounds (15 fixes). Locked by Founder (Satyam).
- **v1.1** (2026-04-06): B-CA-1 (T5a/T5b re-verify entitlement from payment truth instead
  of trusting prior_access_state — fixes the payment-reversal-during-BLOCKED_BY_SUPPLY
  gap); B-CA-2 (added T8, closes/archives CAEO record on CL_DEACTIVATION_INITIATED);
  cross-OS version refs updated (CL OS v1.1->v1.4, Payment & Settlement OS v1.4->v3.0).
- **v1.2** (2026-04-06): Round-3 mechanical fixes — added CLOSED to the
  CAEO_ACCESS_STATE_CHANGED new_state enum for T8; added audit-trail-only note to T4's
  prior_access_state field; added explicit no-op note for CUSTOMER_RECHARGE_CONFIRMED
  during BLOCKED_BY_SUPPLY.
- **v1.3** ("April 11, 2026" per footer): explicit temporary scope extension for derived
  obligation emission; new input RECHARGE_WINDOW_APPROACHING (from RV); new outputs
  SUPPLY_RECHARGE_NEEDED / SUPPLY_RECHARGE_RESOLVED; obligation tracking table with
  OPEN->RESOLVED/DISSOLVED lifecycle; PROACTIVE->REACTIVE escalation reuses
  obligation_ref; CL OS ref drift fix (v1.5->v1.6, activation_source=RESUME); 3 failure
  modes, 4 obligation invariants added.
- **v1.3.1** (2026-04-14, per Version History table — the actual latest revision): "OS
  Reconciliation fix phase" — event payload schemas added/corrected (ESR v2.27
  authoritative), cross-OS event registrations, parameter fixes, version reference sweep,
  type standardizations. Author: Claude (RECON fix phase).
- **STA-82 amendment** (ISP Renewal Task PRD v2.1, 2026-11-12; these rules approved by
  Dhruv Mathur on 2026-10-26 and 2026-11-04): one obligation per paid ISP renewal cycle, up to
  C-01 per serving CSP (OB-01, OB-03); the customer-paid test covers past cycles (OB-02); an
  obligation closes only when the CSP's claim closes its task — never on entitlement
  expiry, payment reversal, supply restore, deactivation or reassignment; obligations
  continue on PENDING_DEACTIVATION and DEACTIVATED connections; a CSP reassignment starts a
  new chain of cycles for the new CSP. The system that tracks ISP renewal cycles is named by
  engineering (Dhruv, 2026-11-04: ideally not CAEO).

*Pending, unmerged (not part of this Version History as locked): v1.4 (Draft, 2026-05-04),
v1.5 (Approved, 2026-05-28, baseline v1.4), v1.6 (Draft, 2026-06-24, baseline v1.4+v1.5),
CL-State-Guard (Draft, 2026-06-24, baseline v1.4). See review item #2.*

---

## Note on this document's own version/date discrepancy

The locked doc carries three different dates for what should be one lock event: header
"Lock Date: March 19, 2026" (= v1.0's date, per the Version History table), footer
"LOCKED — April 11, 2026" (= v1.3's date), and the Version History table's own v1.3.1 row
dated "2026-04-14" (the actual latest revision, described there as an "OS Reconciliation
fix phase: event payload schemas added/corrected... cross-OS event registrations,
parameter fixes, version reference sweep"). None of these three dates is wrong on its own
terms — each correctly describes a different version in the document's own history — but
the header/footer were not updated when the doc was re-locked at v1.3.1, so a reader
skimming only the top or bottom of the file gets a different "as of" date than the version
actually in force. See review item #1.

---

## For human review

1. **Which lock date is authoritative for a v1.3.1 doc?** The header ("March 19, 2026" —
   v1.0's date), the footer ("April 11, 2026" — v1.3's date), and the Version History
   table's own v1.3.1 row ("2026-04-14") are each individually correct for the version they
   describe, but none was updated to reflect the others at the v1.3.1 re-lock. A reader
   skimming only the header or footer gets a different "as of" date than the version
   actually in force. — *Document status*

2. **Unmerged version-chain gap spanning v1.4 → v1.5 → v1.6/CL-State-Guard.** `v1.4`
   (DRAFT, 3 open Founder Decisions in its governing 7-document rescue-package brief) is
   the declared baseline for `v1.5` (APPROVED), `v1.6` (Draft), and the CL-State-Guard
   amendment (Draft) — none of which have merged back into `latest_locked`. Concretely,
   this leaves the currently-locked T8 trigger (`CL_DEACTIVATION_INITIATED`, Section 6/8)
   standing alongside a drafted-but-unapproved replacement
   (`CL_CONNECTION_DEACTIVATED`), and leaves the locked RV obligation-evaluation flow
   (Section 8, "Flow 8") standing without the CL-State-Guard's proposed suppression
   precondition. It cannot be determined from internal evidence alone whether v1.4 was in
   fact approved after the brief was written (with the brief simply left stale), or
   whether v1.5's "APPROVED" status is itself procedurally premature given its own
   prerequisite is still nominally a draft. — *Sections 3, 5, 6, 8, Appendix A,
   Version History*

3. **v1.6 (lever T7 removal) and the CL-State-Guard amendment both declare the still-draft
   v1.4 (and, for v1.6, also v1.5) as adopted baseline.** Same root cause as #2, but worth
   surfacing separately here because it directly affects whether lever
   `CAEO_LEVER_EXTEND_ENTITLEMENT` (T7) should be shown as removed, retained, or flagged
   pending in the System Lever Inventory once the chain resolves. — *Section 5*

4. **Disposition of the "Obligation Evaluation Gaps" proposal is unresolved.** The broader
   proposal (`CAEO_v1_3_1_Amendment_Proposal.md`, PROPOSAL — Pending Leadership Review,
   2026-04-30) and its two proposed invariants (`INV-CAEO-OB-05`, `INV-CAEO-OB-06`) have
   never been marked APPROVED, REJECTED, or superseded — yet the later-approved v1.5
   amendment (2026-05-28) solves only the narrower half of the same underlying problem via
   a different mechanism (`CAEO_ENTITLEMENT_REFRESHED`, whose interaction with
   INV-CAEO-09's disruption-reset rule is itself unstated), leaving Gap 1 (recharge during
   `BLOCKED_BY_SUPPLY`) completely unaddressed by anything approved. A human decision is
   needed on whether the broader proposal is still live, superseded, or should be formally
   withdrawn. — *Sections 6, 9*

5. **Amendment-universe coverage caveat, carried forward from Agent 2.6.** Five
   GitHub-search-surfaced files containing the string "CAEO" (`RA_Consolidated_Amendment.md`,
   `RT_0_Cover_Page.md`, `RT_3_ESR_v2_24_Amendment.md`, `RT_4_RA_Amendment.md`,
   `CRV_SPEC_01_v1_0_LOCKED.md`, all under `OSAMENDMENTS_1304/`) were not individually
   opened by Agent 2.6 (a scope/effort judgment call, not a silent drop) — circumstantial
   evidence points to these being supporting material for the already-historical RT_2
   amendment or the already-resolved `CUSTOMER_RECHARGE_VALIDATOR` spec, but this is not
   confirmed by direct content verification. If full amendment-universe coverage certainty
   is required before locking, these 5 files still need to be opened and checked. —
   *General / scope*

6. **v1.6's proposed removal of lever T7 would orphan several locked, extension-specific
   provisions that its own text never addresses.** Now that the full locked text is
   available (this rerun), it's visible that T7 (`CAEO_LEVER_EXTEND_ENTITLEMENT`) is
   load-bearing well beyond Section 5: T2's locked evaluation order (Section 6) checks the
   extension condition first; T5b's resolution logic (Section 6) can flip to ENABLED via a
   just-in-time extension; three invariants — INV-CAEO-07, -09, -10 (Section 9) — are
   written entirely in terms of the extension mechanism; two of the five accepted
   trade-offs — #1 and #4 (Section 13) — justify the extension design specifically;
   P_CAEO_EXTENSION_THRESHOLD (Appendix B) would become an orphaned parameter; and the
   CUSTOMER_ENTITLEMENT_EXTENDED communication line (Section 10) and Visibility/RMS
   consequence row (Section 7) would need removal. The v1.6 amendment's own text proposes
   only the lever's removal and does not address any of these consequential changes. This
   was not detectable in the prior placeholder-level draft, which had no locked invariant
   or transition content to check the removal against. — *Sections 6, 7, 9, 10, 13,
   Appendix B*
7. **STA-82 conflicts with the pending CL-State-Guard draft.** STA-82 keeps obligations
   opening on PENDING_DEACTIVATION and DEACTIVATED connections (Section 6, T8). The draft
   would suppress them. Withdraw or revise the draft. — *Sections 6, 8*
8. **Name the system that tracks ISP renewal cycles (STA-82).** If it is CAEO, widen the
   v1.3 temporary scope extension in §0 to cover it. — *§0, Section 8*
