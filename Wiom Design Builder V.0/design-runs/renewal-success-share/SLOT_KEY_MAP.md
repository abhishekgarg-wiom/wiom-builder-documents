# **LOCKED — v1.2 · Rider 1 (S8–S10 message keys) applied by the operator on the pre-authorization (sitting §11 T3.3-A), Aug 31 2026**

# SLOT → KEY MAP — renewal-success-share

Traceability bridge: every `SCREEN_HIERARCHY.md` slot that carries text, exactly once, mapped to its `SC_DRAFT.md` §2 key(s). design-qa's F-C check runs on this table. Keys carry no values (values arrive via copy-agent post-lock, except §2.2-flagged rows whose value owner is the CM-STRINGS human copy owner).

Conventions: one row per slot; a slot may map to multiple keys only where COMPONENT_SPEC declared the split ("two keys, one slot" cases are quoted). Data-only content (names, amounts, ids, timestamps) is marked `[data]` — server display-ready fields per SC §1, not keys.

## renewal-success

| slot-id | state(s) | SC key(s) | Notes |
|---|---|---|---|
| renewal-success.headline | default · shared · share-unavailable · artifact-degraded | `recharge.success.title` | `{count}` |
| — same slot, re-entry variant | re-entry mode | `recharge.success.title.reentry` | `{count}`, `{when}` — one slot, state-selected key (Hierarchy re-entry delta) |
| renewal-success.commission-status | default · shared · share-unavailable · artifact-degraded · re-entry (conditional) | `recharge.success.commission.recorded` | server selects via §1.2 `commission.label_key`; amount = `{amount}` from server display field; slot absent when block absent (INV-T2) |
| renewal-success.share-benefit | all success states | `recharge.success.shareBenefit` | — |
| renewal-success.receipt-card | all states | `recharge.receipt.label.amount` + `recharge.receipt.label.reference` (via nested slot below) | identity, amount value, date-time = `[data]` (§1.2 `receipts[]`); the conditional validity label attaches to the **capture-region artifact chrome, never this field stack** (COMMS A7 — per the Q4-ratified placement, Amendment 1 CH-C3; QA-8a resolved); artifact-chrome and share-payload keys (`recharge.receipt.title`, `recharge.receipt.issuer`, `recharge.receipt.label.validity`, share text1–3) are declared in the coverage cross-check below — SA-UPSTREAM-2 (narrowed) |
| renewal-success.receipt-reference | all states | `recharge.receipt.label.reference` | value = `[data]` `reference_display`, verbatim, never truncated (INV-C3) |
| renewal-success.receipt-share-action | default · shared (as re-send) · artifact-degraded · re-entry | `recharge.receipt.share.cta` | one key across ladder variants (Primary/Secondary/Tertiary are realization, not copy) |
| renewal-success.receipt-share-status | shared | `recharge.receipt.shared.badge` + `recharge.receipt.shared.meta` | COMPONENT-declared "two keys, one slot": badge term + `{when}` meta |
| renewal-success.batch-context | default · shared · share-unavailable · artifact-degraded (absent in re-entry) | `recharge.success.batchContext` | `{count}` = `pending_count` |
| renewal-success.exit-action | default/shared/etc. (server variant) · re-entry (HOME) | `recharge.success.cta.continue` · `recharge.success.cta.done` · `recharge.success.cta.home` | one slot, server-selected key via §1.2/§1.3 `ctas.exit.label_key` (INV-R2) |
| renewal-success.share-fallback-status | share-unavailable | `recharge.share.fallback.status` | — |
| renewal-success.share-fallback-action | share-unavailable | `recharge.share.fallback.cta` | post-copy toast key `recharge.share.copied.toast` is NOT a hierarchy slot (COMPONENT hand-off row) — listed in §2.2 only |

## recharge-customer-list (delta states only — inherited states carry no new slots)

| slot-id | state | SC key(s) | Notes |
|---|---|---|---|
| recharge-customer-list.confirm-headline | confirm decision | `recharge.confirm.sheet.title` | `{count}` |
| recharge-customer-list.confirm-roster | confirm decision | `recharge.confirm.sheet.total` | rows themselves = `[data]` (identity + amount); total-row label only, n>1 |
| recharge-customer-list.confirm-consequence | confirm decision | `recharge.confirm.sheet.consequence` | — |
| recharge-customer-list.confirm-commit-action | confirm decision | `recharge.confirm.sheet.commit` | ≤14 Hindi chars cap rides the key's surface |
| recharge-customer-list.confirm-cancel-action | confirm decision | `recharge.confirm.sheet.cancel` | ≤14 Hindi chars |
| recharge-customer-list.processing-status | processing | `recharge.processing.title` + `recharge.processing.body` | COMPONENT-declared "one slot → two keys" (dialog Title + Body) |
| recharge-customer-list.fail-headline | confirm-failed | `recharge.fail.title` | — |
| recharge-customer-list.fail-safety | confirm-failed | `recharge.fail.safety` | — |
| recharge-customer-list.fail-cause | confirm-failed | `recharge.fail.cause` | one wide framing, no per-cause branching (Hierarchy ruling) |
| recharge-customer-list.fail-retry-action | confirm-failed | `recharge.fail.cta.retry` | — |
| recharge-customer-list.fail-dismiss-action | confirm-failed | `recharge.fail.cta.dismiss` | — |
| recharge-customer-list.fail-help | confirm-failed | `recharge.fail.help` | destination = the shipped feature/support surface (PC gate §10 item 12, applied at the §11 lock — Bundle 1 CH-10; SA-UPSTREAM-1 closed at design level; code-truth verifies the route pre-build) |
| recharge-customer-list.unknown-headline | confirm-unknown | `recharge.unknown.title` | forbidden frame: failure vocabulary |
| recharge-customer-list.unknown-safety | confirm-unknown | `recharge.unknown.safety` | — |
| recharge-customer-list.unknown-recheck-action | confirm-unknown | `recharge.unknown.cta.recheck` | — |
| recharge-customer-list.unknown-help | confirm-unknown | `recharge.unknown.help` | same resolved destination (CH-10 closure) |

## Message surfaces (COMMS §4 slots — not hierarchy slots; declared per the toast/chrome convention)

| COMMS slot | surface | SC key(s) | Notes |
|---|---|---|---|
| S8 | M2 push title | `recharge.push.confirmRecorded.title` | `{count}` = §1.5 `grouped_count`, grouped form only; lock-screen privacy rule rides the key |
| S9 | M2 push body | `recharge.push.confirmRecorded.body` | — |
| S10 | B1 bell item title + body | `recharge.bell.confirmRecorded.title` + `recharge.bell.confirmRecorded.body` | BSN item shape carries two fields — "two keys, one slot", declared here exactly as COMMS §4 defines S10 ("B1 bell title/body"); T3.2: Usage Rule 7 governs the grouped-form term |

## Coverage cross-checks

- **Slot coverage:** every text-carrying slot in SCREEN_HIERARCHY.md appears exactly once above (**28 hierarchy slot rows**, incl. the re-entry headline variant row — unchanged), **plus 3 COMMS message-slot rows (S8–S10, Rider 1)** which are message surfaces, not hierarchy slots. Slots with no text of their own (none exist — every Hierarchy slot carries text or `[data]`) — n/a.
- **Key coverage:** every §2.1/§2.3–§2.6 SC key maps to exactly one slot above. §2.2 artifact keys attach as follows, none to a hierarchy slot: `recharge.receipt.title` (A1) + `recharge.receipt.issuer` (A6) + `recharge.receipt.label.validity` (A7, conditional) → the **capture-region artifact chrome** (VS §4 row 4, Amendment 1, per the Q4-ratified placement); `recharge.receipt.share.text1..3` → the share payload; `recharge.share.copied.toast` → the toast (CSP-read exception, QA-8b) — declared here so no key is an orphan and no slot is double-mapped. **§2.8 message keys** (`recharge.push.confirmRecorded.title/.body`, `recharge.bell.confirmRecorded.title/.body`) map to the COMMS message slots S8–S10 in the message-surfaces table above — exactly once each, no hierarchy slot claimed. **Dormant key declaration:** the prepared `recharge.success.commission.ledgerLocator` (Bundle §F) maps to **no slot** and joins no count until hierarchy-agent admits the locator (SA-UPSTREAM-3); **active registry count 39 → 43 (Rider 1, +4 message keys)**.
- **Superseded keys** (SC §2.7) map to no slot — orphaned by Amendment 1, listed there.

*LOCKED v1.1 lineage (line-1 stamp governs). Locked together with SC_DRAFT + VS_DRAFT + MODULE_TEMPLATE_DRAFT.*

---

**Amendment 1 applied (Aug 31 2026):** SoT Amendment Bundle 1 (`SOT_AMENDMENT_BUNDLE_1_DRAFT.md`) applied in place by the operator per the lock sitting record (`DESIGN_RUN_PLAN.md` §11) — v1.0 → v1.1. Diffs landed in this file: CH-E1 (rides Q4's RATIFIED placement — QA-8a resolved), CH-E2 (chrome/share/toast attachments enumerated; dormant ledgerLocator declared; active count stays 39), CH-E3. Prior line-1 stamp: LOCKED v1.0, Ashish Agrawal, Aug 27 2026 (A-5 supersession confirmed in the same lock).

**Rider 1 applied (Aug 31 2026):** `SOT_AMENDMENT_RIDER_1_DRAFT.md` applied in place by the operator on the pre-authorization (sitting §11 T3.3 Route A) — v1.1 → v1.2; diffs landed: R-04 (Message surfaces section, 3 slot rows / 4 keys), R-05 (cross-checks: 28 hierarchy + 3 message rows; count 39 → 43), R-06 (fail-help / unknown-help rows updated to the CH-10 closure). Prior line-1 stamp: LOCKED v1.1, Aug 31 2026.
