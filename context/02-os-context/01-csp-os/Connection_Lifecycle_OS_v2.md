# Connection Lifecycle OS — v2.0 (Locked) + Amendments Merged

> **What this document is:** the current locked Connection Lifecycle OS doc (v1.7.1),
> merged with every amendment found in `working_amendments/` for this OS, in the doc's own
> original section format (S1–S12 + Appendices) — not a review report. Every place where
> the locked text and an amendment don't cleanly combine, or where this agent cannot
> determine the right call from source content alone, is marked inline with **[FOR HUMAN
> REVIEW — see #N]** and listed at the end. Nothing ambiguous has been silently resolved.

## S1 — Objective

Multiple locked OSs operate on the connection object, but no single OS defines what a
connection *is*, structurally. Without a canonical lifecycle authority, connection state
becomes fragmented and inconsistently interpreted across OSs.

**One-line lock:** There is exactly one place that defines what a connection is, what
states it can be in, and what events move it between them — and nothing else.

*No amendment touches this section.*

## S2 — Scope & Boundary

**Out of scope (this OS deliberately does not):** route or allocate connections (D&A OS
owns this), evaluate quality (Quality OS), calculate compensation (Compensation OS),
manage devices (Custody OS), define zones/capacity (Capacity OS), manage exit (Exit OS),
govern customer behavior, or schedule technicians.

*No amendment touches this section.*

## S3 — Primitives Implemented

- **P1 — System-Led Demand:** connection requests enter only through CL OS; the object is
  system-created, system-governed, system-owned. No CSP creates connections.
- **P2 — Customer Ownership Centralized:** CL OS ensures no CSP or external actor can
  unilaterally alter connection state.
- **P4 — Risk Centralization:** connection state transitions absorb lifecycle complexity
  centrally; CSPs respond to signals, they don't bear connection state risk.
- **P8 — Role-Appropriate Visibility:** connection state is visible to relevant actors;
  internal transition logic, event payloads, and gate conditions are not exposed.
- **P10 — Exit Easier Than Violation:** deactivation is a clean, always-available path. No
  connection can be trapped in an unresolvable state.
- **P11 — Replaceability:** no connection creates structural dependency on a specific CSP;
  reassignment is D&A OS's domain, CL OS connection state persists through reassignment.

*No amendment touches this section, except: the pending v1.8 rescue-flow amendment
partially softens P10 — deactivation-in-progress becomes reversible via an opt-in,
customer-paid rescue action (see S4, PENDING_DEACTIVATION) — deactivation itself remains
always available. **[FOR HUMAN REVIEW — see #1]** whether that softening should be
reflected in P10's own wording once v1.8 merges.*

## S4 — States & Transitions

### S4.1 — States (6, unchanged by any amendment)

| State | Definition |
|---|---|
| REQUESTED | Connection request exists. Awaiting allocation. Not active stock, not quality-measured, not compensation-eligible. |
| PENDING_INSTALL | CSP assigned and accepted. Awaiting physical installation. |
| ACTIVE | Live service. Connection is operational. Active stock, quality-measured, compensation-eligible. |
| PAUSED | Service temporarily unavailable. Locked v1.2 trigger: `RECHARGE_EXPIRED`. |
| PENDING_DEACTIVATION | Deactivation initiated. Settlement and asset recovery in progress. Not compensation-eligible (settlement via Compensation OS), except payments for actions completed before the connection entered PENDING_DEACTIVATION and ISP renewal obligation payouts, which are due in every state. |
| DEACTIVATED | Terminal state. Connection permanently ended. No transition out (INV-CLO-05). |

**[FOR HUMAN REVIEW — see #2]** PENDING_DEACTIVATION's meaning shifts from "terminal-bound"
to "terminal-bound unless a qualifying rescue payment arrives in time" if the pending v1.8
rescue-flow amendment merges — a semantic change, not just a new transition.

### S4.2 — Parameters & Thresholds (8, unchanged by any merged amendment)

P74–P80, `P_BINDING_WAIT` — all timers/counters. **[FOR HUMAN REVIEW — see #3]**
`P_BINDING_WAIT` is still marked "PENDING SPR REGISTRATION (RECON FIX-HIGH-029)" as of the
v1.7.1 lock — status of that registration cannot be confirmed from source content.

If v1.8.1 (Stale Expiry Guard, **PENDING**) merges: adds a new field
`latest_recharge_window_end` and a stale-expiry guard on the ACTIVE→PAUSED transition.

If Patch_5 (Proactive Recharge, **PENDING**) merges: allows `RECHARGE_CONFIRMED` to be
accepted as a same-state renewal while ACTIVE (currently rejected outside PAUSED), with a
monotonicity guard on the renewal window. **[FOR HUMAN REVIEW — see #4]**

### S4.3 — Transitions

| # | From → To | Trigger | Gate | Status |
|---|---|---|---|---|
| T1 | REQUESTED → PENDING_INSTALL | `ALLOCATION_ACCEPTED` | — | Locked |
| T2 | PENDING_INSTALL → ACTIVE | `CUSTOMER_INSTALLATION_CONFIRMED` | device-binding gate | Locked |
| T3 | PENDING_INSTALL → REQUESTED | `INSTALLATION_FAILED` | — | Locked |
| T4 | ACTIVE → PAUSED | `RECHARGE_EXPIRED` | — | Locked |
| T5 | PAUSED → ACTIVE | `RECHARGE_CONFIRMED` | qualifying obligation-window gate | Locked; gate **MERGED** |
| T6 | ACTIVE → PENDING_DEACTIVATION | — | — | Locked |
| T7 | PAUSED → PENDING_DEACTIVATION | — | — | Locked |
| T8 | PENDING_DEACTIVATION → DEACTIVATED | timeout only (v1.3) | — | Locked |
| T9 | REQUESTED → DEACTIVATED | system kill | — | Locked |
| T10 | REQUESTED → PENDING_DEACTIVATION | system kill | — | Locked |
| T11 | PENDING_INSTALL → PENDING_DEACTIVATION | system kill | — | Locked |
| T12 | PENDING_INSTALL → PENDING_DEACTIVATION | P78 retry exhaustion | — | Locked |
| T13 (T_CANCEL) | PENDING_INSTALL → PENDING_DEACTIVATION | `USER_CANCELLATION` | source-gated to CUSTOMER_APP only, skips T3 retry, clears device binding "per INV-CLO-BIND-02" | **MERGED** (Patch_4) |
| T14 (T_RESCUE) | PENDING_DEACTIVATION → PAUSED | `CAEO_RESCUE_INTENT` | gated by `deactivation_reason` eligibility | **PENDING** (v1.8) |
| T_RESCUE_ACTIVE | PENDING_DEACTIVATION → ACTIVE | `CAEO_RESCUE_INTENT`, conditional | only if `latest_recharge_window_end` still future | **PENDING PROPOSAL**, depends on T14 + v1.8.1 both merging first |

**ISP renewal claim, by state:** `RECHARGE_CONFIRMED` from a CSP's ISP renewal claim is
accepted in PAUSED (T5 gate), PENDING_DEACTIVATION and DEACTIVATED. In PENDING_DEACTIVATION
and DEACTIVATED it changes no state; only the customer's payment brings a connection back
from PENDING_DEACTIVATION (T14). A claim by a CSP that no longer serves the connection
changes no state.

**Exit closure, by state:** `SYSTEM_DEACTIVATION` from Exit OS carries one
`deactivation_reason` from a fixed list: `EXIT_REALLOCATION_FAILURE`,
`ENFORCEMENT_TERMINAL_ACTION`, `EXIT_LAPSED` (a lapsed connection, closed at exit stage S4
entry) or `ZONE_SUPPLY_EXHAUSTED` (a U2 connection, closed when P_U2_MAX_DAYS ends). No
free text, no other reason. In ACTIVE or PAUSED it takes T6 or T7. In PENDING_DEACTIVATION
it is accepted too: the state does not change, and the exit reason is recorded on the
connection. In DEACTIVATED it changes no state.

**[FOR HUMAN REVIEW — see #5]** T13 cites "per INV-CLO-BIND-02" as its authority for
clearing device binding — no invariant by that ID is defined anywhere in this document
(confirmed by grep). The behavior itself (clear device binding on cancellation) is clearly
stated regardless; only the citation is unverifiable.

**Reassignment, by state:** `REASSIGNMENT_COMPLETE` from D&A OS is accepted in ACTIVE and
PAUSED. For an exit move it is also accepted in PENDING_DEACTIVATION when the connection is
paid (its plan has not expired), so every paid connection of an exiting CSP can move to a
staying CSP.

## S5 — Cross-OS Interfaces

**Upstream (reads from):** D&A OS (`ALLOCATION_ACCEPTED`, `REASSIGNMENT_COMPLETE`),
RECHARGE_VALIDATOR (`RECHARGE_EXPIRED`, `RECHARGE_CONFIRMED`), Exit OS
(`SYSTEM_DEACTIVATION`), Custody OS (`DEVICE_DEPLOYED`, supporting evidence only). Payment
& Settlement OS and Enforcement & FPV OS were explicitly removed from this list at v0.7.

**Downstream (writes to):** D&A OS, Quality OS, Capacity OS, Custody OS, CAEO, QS
(Quality Service — a different consumer from "Quality OS" despite the similar name),
Dashboard OS (pending).

If v1.9 (**PENDING**) merges: adds Quality OS as a consumer of `CL_CONNECTION_ACTIVATED`.
**[FOR HUMAN REVIEW — see #6]** Quality OS is already listed above as a consumer of this
same event for measurement-start purposes — unclear from either document whether v1.9 adds
a materially different consumption purpose or simply restates the existing dependency.

If the serviceability coverage-learning patch (**PARTIALLY MERGED**) fully merges: adds
CCS (Capacity OS's coverage component) as a consumer of `INSTALLATION_FAILED` (already
live for the `COVERAGE_NOT_FEASIBLE` case) and `INSTALLATION_COMPLETE` (not yet live) for
the `BACKHAUL_ISSUE` case. **[FOR HUMAN REVIEW — see #7]**

## S6 — Invariants

INV-CLO-01 through INV-CLO-15 (15 base invariants, locked; INV-CLO-15 amended below):
single-state exclusivity, event-driven transitions, forward-effective state, signal
emission, DEACTIVATED terminality, no batch-customer operations, state persistence through
reassignment, PAUSED semantics, event-based resume, idempotency, object completeness,
scope discipline, append-only history, backward-compatibility, recharge-confirmation
idempotency.

**INV-CLO-15 as amended:** RECHARGE_VALIDATOR may emit more than one `RECHARGE_CONFIRMED`
per connection in a 30-day period, one per ISP renewal obligation. Each ISP renewal
obligation is paid once per CSP. The window a claim records is the closed obligation's own
30 days, even a past one. Enforcement stays at RECHARGE_VALIDATOR, not CL OS.

**Merged from Patch_4 (Cancellation):** `INV-CLO-NEW` ("A connection must NEVER be ACTIVE
unless device binding exists in Custody OS. Structurally impossible, not degraded state.
T2 gate enforces.") and `INV-CLO-CANCEL-01/02/03` (USER_CANCELLATION source-gating,
direct-to-PENDING_DEACTIVATION routing with no retry, mandatory `deactivation_reason`
propagation).

**[FOR HUMAN REVIEW — see #8]** these four merged invariants were never assigned proper
`INV-CLO-[N]` sequence numbers (next available: `INV-CLO-16`) and have blank rationale
cells in the source doc.

If v1.8.1 merges: adds `INV-CLO-STALE-01`. If Patch_5 merges: adds
`INV-CLO-RECHARGE-01`.

## S7 — Failure Modes & Rollback

**[FOR HUMAN REVIEW — see #9]** `FM-CLO-CANCEL-04` ("ACS unbind fails during T_CANCEL")
states "Same as FM-CLO-BIND-01 (Patch 3)" — no failure mode by that ID is defined anywhere
in this document (confirmed by grep). Behavior described is plausible; citation is
unverifiable.

## S8 — Trade-offs Accepted

TRD-CLO-01 through -07 (independent connections vs. hierarchy; single PAUSED state;
composable holds deferred; event-based resume only; timeout-only deactivation completion;
resume intent as execution-layer; retry via REQUESTED re-entry instead of a separate
FAILED state). Locked doc uses a 4-column format (Trade-off / What We Chose / What We Gave
Up / Why) with no Guardrail Metric or Flip Trigger columns — unchanged by any amendment.

## S9 — Non-Goals

Does not route/allocate, evaluate quality, calculate compensation, manage devices, define
zones/capacity, manage exit, govern customer behavior, or schedule technicians — each
naming which OS owns that concern instead. Unchanged by any amendment.

---

## For human review (every item this agent could not resolve from source content alone)

1. Should P10's wording note the v1.8 rescue-flow softening once v1.8 merges? — S3
2. PENDING_DEACTIVATION's meaning changes from terminal-bound to conditionally-reversible
   if v1.8 merges — confirm this is an intended semantic shift, not just a technical add. — S4.1
3. Is `P_BINDING_WAIT`'s SPR registration (RECON FIX-HIGH-029) now complete? — S4.2
4. Patch_5 (Proactive Recharge) is dated April 13, 2026 — within days of this doc's own
   lock date (April 6) and before its Version History's v1.7.1 entry (April 14) — yet was
   never merged. Deliberate exclusion, or an oversight during the lock process? — S4.2
5. `INV-CLO-BIND-02`, cited by T13 as the authority for clearing device binding, is not
   defined anywhere in this document. Locate it, or replace the citation. — S4.3
6. Does v1.9's "add Quality OS as consumer" describe a new consumption purpose, or restate
   the existing `CL_CONNECTION_ACTIVATED` → Quality OS dependency already listed? — S5
7. Was the serviceability patch's missing half (`BACKHAUL_ISSUE` classification,
   `INSTALLATION_COMPLETE` → CCS contract) deliberately deferred, rejected, or simply not
   yet actioned? — S5
8. `INV-CLO-NEW` and `INV-CLO-CANCEL-01/02/03` were never assigned proper sequence numbers
   or given rationale text — assign numbers (e.g. `INV-CLO-16` onward) and backfill
   rationale, or confirm this is intentional. — S6
9. `FM-CLO-BIND-01`, cited by `FM-CLO-CANCEL-04`, is not defined anywhere in this document.
   Locate it, or replace the citation. — S7

**Also carried forward, not a merge conflict but worth the reviewer's attention:** the
locked doc's own "Lock Status" footer says "Transitions (12) unchanged," but the body
defines 13 (T1–T12 plus the merged T13) — the footer was never updated after the Patch_4
merge.
