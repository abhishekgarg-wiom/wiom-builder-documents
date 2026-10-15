---
feature: Attention Framework
current_version: v1 (mock-only, shipping on branch attention-v1)
status: v1 built — bell + belief-break inform/quiz + debug panel; APK installed on emulator. Doctrine: v1.3 base + v1.4 amendment (6 changes folded).
next_version: v2 (live unread badge wiring, foreground dispatcher, proof-moment side-bar)
code_path: feature/attention/
spec_path: docs/features/attention-framework/Unified_Attention_Framework_v1_3.md (base)
amendment_path: docs/features/attention-framework/Unified_Attention_Framework_Amendment_v1_4.md (6 changes; folded into IMPLEMENTATION_PLAN + IntensityLevel enum)
amendment_v1_5_path: docs/features/attention-framework/Unified_Attention_Framework_Amendment_v1_5.md (1 change; A1 trigger relocated to first carry fee debit, B1 removed from proof-moments list)
plan_path: docs/features/attention-framework/IMPLEMENTATION_PLAN.md
catalog_path: docs/features/attention-framework/SCENARIOS_FLOWS_STATES.md
labels: app/src/main/assets/attention_labels_v1.0_hi_en.json
dependencies: [foundation, home-shell, wallet, netbox-module, assurance-strip, policies]
repository: AttentionRepository (interface) → MockAttentionRepository (v1)
classification: Cross-cutting · 1 Tier-3 surface (Bell + belief-break) + 4 Tier-2 renderers (banners, feed badges, ledger highlights, push)
---

## Why this feature exists

The CSP has one brain. The app must have one attention system. v1.3 of the doctrine + v1.4 amendment are locked — see `Unified_Attention_Framework_v1_3.md` and `Unified_Attention_Framework_Amendment_v1_4.md`. Without a single attention engine, the app accumulates parallel notification systems (notifications, banners, badges, feed items, drilldown badges) that compete, duplicate, and overwhelm the CSP. This feature centralises the rules.

## v1.4 amendment status (locked 2026-04-30)

| # | Amendment | Status in this build |
|---|---|---|
| 1 | `is_first_occurrence` → `occurrence_number` (int, 1-indexed) | Code comments + KDocs updated. Backend contract field renamed. Mock store unchanged (boolean per type ≡ `occurrence_number == 1`). |
| 2 | Level 2 split: 2a (silent) + 2b (sound + vibration) | `IntensityLevel` enum reflects split (`PUSH_SILENT` / `PUSH_SOUND`). v1 mock doesn't fire pushes — values are spec only. |
| 3 | Level 3 redefined as 2×2 matrix (sound × dismissibility): 3a / 3a-ND / 3b / 3b-ND | `IntensityLevel` enum reflects all 4 sub-levels. All provisioned, none active. |
| 4 | §8 install/service/pickup rules: new = 2b, updates = 2a, SLA breach = 2b + 1 repeat | Doc-only for v1 (push handler is v3). Logged in IMPLEMENTATION_PLAN. |
| 5 | New §8a Notification Reference Table (14 scenarios) | Added to IMPLEMENTATION_PLAN as the v3 dispatcher source-of-truth. |
| 6 | SLA breach repeat reminder — 1 repeat, 15min before, server-gated | Doc-only for v1 (no SLA scenarios in mock). Captured in plan. |

## What this feature owns vs touches

**OWNS** (lives inside `feature/attention/`):
- Bell surface (the cross-surface attention inbox, §5b)
- Belief-break inform screen (one-time, per event type, §4)
- Belief-break quiz screen (inline mandatory, §4a)
- `AttentionRepository` interface + `MockAttentionRepository` (v1) + `RealAttentionRepository` (v4)
- `AttentionDispatcher` — surface decision (feed / bell / banner / owning surface) + intensity decision (none / push / heads-up)
- Foreground push handler + deep-link resolver

**TOUCHES** (consumed by, but not owned by this module — these modules read attention state via `AttentionRepository`):
- Home banner — CI permanent guidance (`feature/home/`)
- Home feed task cards + proof-moment highlights (`feature/home/`)
- Wallet HOLD banner (`feature/wallet/`)
- NetBox carry-fee strip (`feature/netbox-module/`)
- Earnings ledger highlighted entries (`feature/wallet/` earnings drilldown)
- Policies surface (`feature/policies/`) — reference change deep-links
- App-shell push registration (`app/`)

## Version Roadmap

| Version | Scope | Mock-first? | APK target |
|---|---|---|---|
| v0 | Planning — scenarios, flows, states, skill chain (this) | n/a | none |
| v1 | Bell skeleton + AttentionRepository + Mock + 5 belief-break inform/quiz mocks + Bell route in nav. **Pure mock — no backend.** | yes | mock-debug |
| v2 | Belief-break event integration (mock event triggers → inform → quiz → completion in mock store). Proof-moment highlight pattern in earnings ledger. Group/grouping/read mechanics on bell. | yes | mock-debug |
| v3 | Push notification handler + deep-link resolver + foreground suppression. Level-3 heads-up template (gated, NOT active). Priority resolver. | yes (mock FCM) | mock-debug |
| v4 | API integration — `RealAttentionRepository`, real `is_first_occurrence` flag, real quiz completion sync, real bell read/unread sync. | no | staging-debug |

## v1 Acceptance (mock-only)

The CSP can:
1. Open Bell from home shell → see empty state, then mock items, grouped + ordered correctly
2. Trigger any of the 5 belief-break events from debug panel → see inform → quiz → answer → "✓ सही" or correction → never see it again on that mock CSP profile
3. See proof-moment highlight on a mock earnings ledger entry
4. Reset belief-break state from debug panel (so the experience can be re-played)

No real network calls, no real push, no real backend.

## Read order for any next session

1. `docs/features/attention-framework/FEATURE_STATUS.md` (this)
2. `docs/features/attention-framework/IMPLEMENTATION_PLAN.md`
3. `docs/features/attention-framework/SCENARIOS_FLOWS_STATES.md`
4. `docs/features/attention-framework/Unified_Attention_Framework_v1_3.md` (the doctrine)
5. `docs/skills/ARCHITECTURE_CONTEXT.md` (3-tier framework)
6. `docs/skills/android-feature-navigator/SKILL.md` (auto-loaded; routes to feature-architecture, then spec-to-presentation, then spec-to-data, then domain-mapping)
7. `docs/features/foundation/CSP_App_Component_Registry_v1_1.md` (shared patterns — drilldown spine, blocks, exception links)

## Resolved Decisions (locked 2026-04-29)

| # | Decision | Implementation note |
|---|---|---|
| PC-1 | **Bell icon in top app bar** — home shell only, top-right of `WiomTopAppBar` | `feature/home-shell/` adds icon; opens `BellRoute` from `feature/attention/navigation/` |
| PC-2 | **Badge visible on home shell only** — not on other screens | `AttentionRepository.unreadCount` is consumed only by home-shell top app bar; no shared shell propagation |
| PC-3 | **Belief-break fires foreground only** | Dispatcher checks `ProcessLifecycleOwner.RESUMED` before navigating; cold-start lands on push deep-link target normally; queued belief-break fires after user is settled |
| PC-5 | **3dp side-bar on left edge** of proof-moment row; calm tone — credit-green for credits, NetBox-orange for debits; persists 7 days then drops to standard | New shared component: `ProofMomentRowDecoration` — register in `docs/features/foundation/CSP_App_Component_Registry_v1_1.md` |
| PC-6 | **Tap → grey → 7 days → auto-archive** for all bell items | Single retention rule; no item-type-specific behavior |
| PC-7 | **Identity line: full** (from backend); **attention line: truncated to 60 chars** (app-side ellipsis) | Backend payload sends both untruncated; app truncates `attention_line` only for heads-up template in v3 |
| PC-8 | **Tap-only marks read** — opening the bell does nothing to read state | Only `BellViewModel.onItemTap()` fires `markRead()`; bell screen open is a no-op for read state |
| PC-9 | **All four reset mechanisms** — `AttentionDebugPanel` with: (a) master "reset all belief-breaks", (b) per-event reset row × 5, (c) per-event "trigger now" button × 5, (d) deep-link `/debug/attention?reset=all` for QA scripts | Route registered in `AttentionRoutes`; debug panel only present in mock + staging variants |
| PC-10 | **DataStore-backed flag per `event_type`** | `feature/attention/data/store/AttentionCompletionStore.kt` wraps DataStore; reset path goes through this store; v4 swap = replace store reads with API calls |

| PC-4 | **Keep doctrine §4a + §17** — wrong → correction shown + correct option highlighted in green + one CTA `[ठीक है]` → belief-break complete forever. No restart. No retry. No loop. | Backend payload `correction_text_hi: String?` (nullable); UI fallback template `"सही जवाब: {correct option label}"` when null. POST `/attention/belief-break/{event_type}/answer` returns `{correct, correct_option_id, complete: true}` regardless of right/wrong. |

## Non-goals (v1–v4)

- No conversation surface (HUMAN_CONVERSATION routes via bell only — §3 v1 nuance, deferred to v2 of the doctrine)
- No Level-3 dispatch mode activation (gated until product designates a dispatch family — §7)
- No full-screen launchers by default (§9)
- No client-side first-occurrence tracking (backend-owned, A1 — §12)
- No quiz scoring, streaks, or gamification (§4a, §17)
- No re-implementation of CI banner — CI's existing banner stays in `feature/home/`; this feature only governs its rules
