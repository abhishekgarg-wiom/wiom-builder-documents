# **LOCKED — v1.0 · locked by Ashish Agrawal (lock authority), Aug 27 2026, via chat instruction to the operator. A-5 supersession confirmed in the same lock.**

# Visual Spec Amendment — ISP Recharge v1.1 → v1.2 (Amendment 1)

**Amendment to:** `wiom-csp-app-jul28/docs/features/recharge-batch-flow/ISP_Recharge_Visual_Spec_v1.1_LOCKED.md` (LOCKED 2026-04-14)
**Version lineage:** v1.1 LOCKED → **v1.2 DRAFT** (this amendment; the locked file is not edited in place — lock produces v1.2)
**Date raised:** 2026-08-27 · run `renewal-success-share` · drafted by spec-author-agent per Journey flag **J-SPEC-AMEND**
**Status:** DRAFT — humans lock. Scope: STANDARD_FLOW only (AUTO_RECHARGE_FLOW untouched — Journey scope ruling).
**Companions:** `VS_DRAFT.md` (the new surface + delta states this amendment hands off to), `SC_DRAFT.md` (contract), `SLOT_KEY_MAP.md`, `MODULE_TEMPLATE_DRAFT.md` — all this run dir.

---

## 1. Change ledger

| # | What changed | Upstream authority | Locked-spec sections touched | v1.1 invariants (§11.4) touched |
|---|---|---|---|---|
| **A-1** | **Dialog retirement / M-1 merge.** `CommissionSuccessDialog` (§6.3, `CommissionCalculated` state) is **retired for STANDARD_FLOW**. User-visible chain becomes: confirm → processing (one continuous state covering the calculate+release chain, no user tap between calls) → **`renewal-success` full screen** on release success. `CommissionReleased` stops being a no-UI side-effect state (§6.4) and instead navigates to the new `recharge_success` destination carrying the release payload. Closes the shipped pre-release promise gap (OQ-5) structurally: the terminal surface renders **after** release. Backend chain semantics (auto-chain vs merged endpoint) → SC SA-ENDPOINT-NEEDED-4 / J-CALC-RELEASE-MERGE. | Journey §2 merge M-1 + merge test vs the 2026-04-14 deletion (same forced-tap count; the tap now buys the रसीद moment); Journey flag J-SPEC-AMEND; CODE_TRUTH row 14 | §3 (nav map + new route), §6 branch table, §6.3 (retired), §6.4 (replaced), §7.2 (`CommissionCalculated` removed from user-visible space), §7.3 T8–T14 (rewritten, §3 below), §9 (keys superseded), §12 R-21…R-25 (rewritten) | **R-05** (CommissionCalculated dialog rules — retired with the dialog) · **R-10** (no-UI terminal state — replaced by navigation to `renewal-success`) · R-04 preserved (processing non-dismissable, now spanning the whole chain) · R-07 preserved and extended (back from `renewal-success` → Home) · R-09 unchanged (cited: VM scope drives EC-1/EC-2 recovery design) |
| **A-2** | **Selection preservation through failure (contra the OQ-11 wipe class).** The selection set survives: cancel from the confirm surface (already T6), **and every definite-failure path** — retry from confirm-failed is one tap on the preserved set, dismiss returns to loaded with selections kept. The v1.1 behavior of wiping selection via wholesale `loadCustomers()` on any failure collapse is retired for these paths. **Deliberately NOT amended (no silent scope-widening):** the header-refresh wipe on `loaded` (OQ-11's original case) and cold-re-entry restoration (EC-1) — both stay open as **H-RESELECT** (needs contract-level selection memory; not this amendment). | Journey EC-3 (structural requirement: "contradicts the shipped wipe-on-reload behavior, OQ-11; noted in J-SPEC-AMEND"); Hierarchy fail-safety slot; SC INV-C6 | §7.3 (failure transitions no longer reset to bare `None`), §11.3 OQ-11 (partially resolved — failure half; refresh half remains open) | No §11.4 invariant contradicted; adds a new v1.2 invariant **R-11**: "Selections survive confirm-surface cancel and every confirm-failed path; retry never requires re-selection." |
| **A-3** | **`pending_count` becomes server-returned.** The release response carries `pending_count` (SC §1.2); the client-side frozen derivation `total − selected` at confirm time (§7.6) is retired. The continue-vs-done exit is server-decided via `ctas.exit.variant` (SC INV-R2) — the client never derives the variant. | Journey §7 (schema-drivable list); SC §1.2 + INV-C5/INV-R2; renderer doctrine (`android-rendering`) | §7.6 (retired), §6.4 branch table (pendingCount source), §8.5 (release result extension — by reference to SC §1.2) | **R-06** (frozen `pendingRechargeCount` — retired, replaced by server field) |
| **A-4** | **Two NEW states: `confirm-failed` and `confirm-unknown`.** Definite failure (either call `isSuccess=false` / error / offline-at-submit) → confirm-failed (Illustration sheet, Critical): safety-first, no blame, retry/dismiss/help. Response-lost timeout → confirm-unknown (Alert dialog, info tone, `backDismissible=false`): checking frame — never failure vocabulary — recheck/help only, no dismiss edge (back-press dead-key carried open as COMPONENT U-4). Closes the silent-collapse gaps **G1–G5** (§11.2); G6 (partial) stays open (J-PARTIAL / SC INV-C9). Retry idempotency requirement rides SC INV-C4 (J-IDEMPOTENT). Timeout classification is declared client plumbing (J-CLIENT-LOGIC; SC INV-R4). Full realization: VS_DRAFT §5.3–§5.4; keys SC §2.5–§2.6. | Journey §4 list state table (both NEW rows) + EC-4/EC-5; Hierarchy fail-*/unknown-* slots; COMPONENT containers; MOTION T10–T16; PERSONA §5 fear #4 / §7 | §7.2 (two new dialog-layer states), §7.3 (new transitions, §3 below), §11.2 G1–G5 (closed), §12 R-32 (retired — silent collapse no longer spec-sanctioned) | No v1.1 invariant contradicted; adds v1.2 **R-12**: "No confirm-chain failure is ever silent: every terminal outcome renders exactly one of renewal-success / confirm-failed / confirm-unknown" (measurement hygiene S3 depends on it) |
| **A-5** | **Confirm surface supersession (recorded, not silently widened).** The v1.1 `ConfirmationDialog` (§6.1) is superseded by the confirm-decision **bottom sheet** with verification roster + consequence line (VS_DRAFT §5.1). This exceeds J-SPEC-AMEND's three named items but is forced by the run's locked-lane outputs (Hierarchy confirm-decision slots — fear-#4 verification; COMPONENT container decision-table ruling: scrollable roster cannot live in a dialog). Flagged explicitly so humans confirm the supersession at lock rather than discover it. | Hierarchy confirm decision state (H-1); COMPONENT containers (wiom-dialog §6.9/§6.10, wiom-bottomsheet §4) | §6.1 (superseded by reference), §7.3 T5–T7 (surface changes, edges identical), §9 (confirm keys superseded), §12 R-19/R-20 (rewritten) | R-03 preserved (bottom-bar CTA behavior untouched); T6 escape semantics preserved verbatim (cancel keeps selections) |

**Sections NOT touched (scope guard):** §2 entry points, §4 list layout/states (loading/error/empty/loaded), §5 components catalog, §8.1–§8.4/§8.6 models, §10 tokens, §11.3 open questions other than OQ-5/OQ-11 dispositions below. The locked list surface remains the locked authority.

## 2. Open-question dispositions

| OQ | Disposition under this amendment |
|---|---|
| OQ-5 | **Closed by A-1** (structure): no success claim can render pre-release (SC INV-T1); the calculate-vs-release copy gap is unexpressable in the v1.2 contract. Endpoint merge choice remains backend's (SA-ENDPOINT-NEEDED-4). |
| OQ-11 | **Partially resolved by A-2** (failure paths). Refresh-wipe + cold-re-entry restoration remain open → H-RESELECT (routed: contract-level selection memory or a future amendment). |
| OQ-1 | Untouched here; the confirm-headline key's semantic intent (SC §2.3: claiming commission for cash in hand) encodes the "claiming, not executing" reading — copy resolves it at the copy stage. Recorded, not closed. |
| OQ-15 | Superseded for the new surface: v1.2 amounts are server-formatted display strings (SC convention 3); the client `"%.0f"` format never applies to `renewal-success`. |

## 3. Transition-table delta (§7.3, STANDARD_FLOW)

Unchanged: T1–T7 edges (T5–T7 re-hosted on the confirm sheet per A-5, same semantics). Replaced/new:

| # | From | Event | To (v1.2) | Authority |
|---|---|---|---|---|
| T8' | confirm surface | commit | `processing` — one state across the whole chain (no intermediate surface) | A-1; MOTION T8 |
| T9' | processing | chain success (release `isSuccess=true`) | navigate `recharge_success` with the §1.2 payload | A-1; MOTION T9 |
| T10' | processing | definite failure (either call) or offline-at-submit | `confirm-failed` (selections preserved) | A-4/A-2; MOTION T10 |
| T11' | processing | response lost (timeout classification) | `confirm-unknown` | A-4; MOTION T11 |
| T12' | confirm-failed | retry | `processing` (same `idempotency_key`, `attempt_number`+1) | A-2; SC INV-C4 |
| T13' | confirm-failed | dismiss (CTA/handle/scrim/back) | `loaded`, selections kept | A-2; MOTION T13 |
| T14' | confirm-failed / confirm-unknown | help | escalation path — **target unresolved** (J-ESCALATION-TARGET / SA-UPSTREAM-1) | Journey §3; MOTION T14/T16/M-DEP-1 |
| T15' | confirm-unknown | recheck | reload list (rows gone ⇒ registered ⇒ रसीद via E3/B1; rows present ⇒ safe retry) | Journey EC-4; MOTION T15 |
| T16' | `renewal-success` | continue / done / back / share loop | per VS_DRAFT §3–§4 (owned by the new spec, not this one) | Journey §3 |

## 4. Label-key delta (§9)

- **Superseded (orphaned, never renamed/deleted here):** `recharge.confirm.title`, `recharge.confirm.body`, `recharge.confirm.yes`, `recharge.confirm.cancel`, `recharge.processing`, `recharge.commission.title`, `recharge.commission.body`, `recharge.commission.pending`, `recharge.commission.cta.rechargeNow`, `recharge.commission.cta.otherTasks` (join the OQ-24 orphan list; cleanup pass unchanged).
- **New keys:** SC_DRAFT §2 (39 keys) via `SLOT_KEY_MAP.md`. The long-orphaned `recharge.released.*` keys are NOT reused (SC §2.7 rationale).
- No values in this amendment; copy is `COPY: PENDING SoT LOCK`.

## 5. Contract delta (§8.5)

Release result extends per SC_DRAFT §1.2 (`confirm_batch_id`, `receipts[]`, `commission`, `pending_count`, `ctas`, `confirmed_at*`; request `idempotency_key`) — all SA-ENDPOINT-NEEDED (nothing served today). `rechargeTicketId`/`rechargeReferenceId` are surfaced, not invented (CODE_TRUTH row 19). §8.5's `status == 0` sentinel and existing fields remain for compatibility.

## 6. v1.2 invariant set (post-amendment)

R-01, R-02, R-03, R-04 (scope extended to the whole chain), R-07 (extended to `renewal-success`), R-08, R-09 unchanged · **R-05, R-06, R-10 retired** (ledger above) · **R-11, R-12 added** (ledger above) · new-surface invariants live in SC §3 (INV-T*, INV-R*, INV-C*, INV-A*), not duplicated here.

## 7. Validation-checklist impact (§12)

R-19–R-25 rewritten against the sheet + new terminal edge; R-32 retired (silent collapse is no longer spec-sanctioned — its replacement is the SC §4.1 processing assertion + MEASUREMENT S3 ≥98% attributability). A full v1.2 checklist is assembled at lock, not in this draft.

---

*DRAFT — NOT LOCKED. On human lock this becomes ISP Recharge Visual Spec v1.2 (amendment applied beside the preserved v1.1 file); until then v1.1 LOCKED remains the sole build authority and no build may consume this draft.*
