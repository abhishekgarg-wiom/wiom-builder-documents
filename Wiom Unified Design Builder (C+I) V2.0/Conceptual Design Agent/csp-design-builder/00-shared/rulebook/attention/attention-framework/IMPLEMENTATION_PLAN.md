# Attention Framework — Implementation Plan

**Doctrine:** `Unified_Attention_Framework_v1_3.md` (locked).
**Branch:** `attention-v1`
**Build target for v1–v3:** `app-mock-debug.apk` (already on emulator).

---

## 1. Architecture decision

### Why this is BOTH Tier-2 and Tier-3

Per `ARCHITECTURE_CONTEXT.md` decision tree:

| Sub-piece | Tier | Rationale |
|---|---|---|
| Bell list rendering | **Tier 2** | A bell item = `{type, identity_line, attention_line, deep_link, timestamp, read_at}`. Pure renderer. New event types = backend adds; no app release. |
| Belief-break inform screen | **Tier 3** then Tier 2 | New UX pattern (full-screen, inform → quiz). Build the screen once as a generic renderer fed by backend payload (`title, body, cta_label, quiz: {question, options[], correct_id}`). Adding the 6th belief-break event then becomes Tier 2. |
| Belief-break quiz screen | **Tier 3** then Tier 2 | Same logic — render `{question, options, correct_id}` from API. |
| Banners on owning surfaces | Tier 2 | Existing surfaces. This feature only contributes the visibility rule (`while state is true`). |
| Push handler | Tier 3 (one-time) | Generic handler that converts FCM payload → `AttentionItem` → routes to the dispatcher. |
| Heads-up template (Level 3) | Tier 3 but gated | Built once, never activated in v1. |
| Foreground suppression | Tier 3 once | Generic rule applied to all incoming attention. |

**Result:** the only Tier-3 work is the **bell screen, the inform screen, the quiz screen, and the push handler**. Everything else is governed by this feature but rendered by existing or generic renderers.

### Module structure (vertical slice)

Per `android-feature-architecture/SKILL.md`:

```
feature/attention/
├── data/
│   ├── AttentionRepository.kt            (interface)
│   ├── MockAttentionRepository.kt        (v1)
│   ├── RealAttentionRepository.kt        (v4)
│   ├── dto/                               (BellItemDto, BeliefBreakEventDto, AttentionPayloadDto)
│   ├── mapper/                            (DTO ↔ domain)
│   ├── store/                             (LocalAttentionStore — Room or DataStore for v1 mock state)
│   └── di/AttentionDataModule.kt
├── domain/
│   ├── model/
│   │   ├── AttentionItem.kt               (sealed: TaskEvent | SystemState | HumanMessage | ProgramState | ReferenceChange)
│   │   ├── SourceClass.kt                 (enum, §3)
│   │   ├── Lifetime.kt                    (enum: BeliefBreak | TaskCorrection | Permanent)
│   │   ├── Priority.kt                    (1..5, §13)
│   │   ├── IntensityLevel.kt              (NONE | PUSH | HEADS_UP | STRONG, §7)
│   │   ├── BeliefBreakEvent.kt            (event_type, inform payload, quiz payload, is_first_occurrence)
│   │   └── BellItem.kt                    (id, identity_line, attention_line, deep_link, group_key, ts, read_at, state_resolved)
│   └── usecase/
│       ├── DispatchAttentionUseCase.kt    (§3..§7 orchestrator)
│       ├── ResolveSurfaceUseCase.kt       (§6)
│       ├── ResolvePriorityUseCase.kt      (§13)
│       └── MarkBellReadUseCase.kt
├── presentation/
│   ├── bell/
│   │   ├── BellScreen.kt                  (composable, route)
│   │   ├── BellViewModel.kt
│   │   └── BellUiState.kt                 (Loading | Empty | Items | Error)
│   ├── beliefbreak/
│   │   ├── BeliefBreakInformScreen.kt
│   │   ├── BeliefBreakQuizScreen.kt
│   │   ├── BeliefBreakViewModel.kt
│   │   └── BeliefBreakUiState.kt          (Inform | Quiz | Answered(Right) | Answered(Wrong) | Complete)
│   ├── debug/
│   │   └── AttentionDebugPanel.kt         (trigger any of 5 belief-breaks, reset, force priority collision)
│   └── components/
│       ├── BellItemRow.kt
│       ├── BellGroupHeader.kt             (within-event-type grouping, §5b)
│       └── BellEmptyState.kt
└── navigation/
    ├── AttentionRoutes.kt                 (BELL, BELIEF_BREAK_INFORM, BELIEF_BREAK_QUIZ)
    └── AttentionNavGraph.kt
```

**Cross-feature consumers** read attention state via the `AttentionRepository` interface, which is already in `feature/attention/data/`. No `shared/` module needed for v1 — promote later if and only if 2+ features genuinely need to import the type.

---

## 2. Skill chain per version

| Version | Skills to run, in order | Why |
|---|---|---|
| v0 (this) | none — planning only | |
| v1 | `android-feature-navigator` → `android-feature-architecture` (create dirs) → `android-spec-to-presentation` (Bell + 2 belief-break screens) | No SC yet → presentation-only with mock data |
| v2 | `android-spec-to-presentation` (proof-moment component, group header) → `android-rendering` review (5 build rules check) | Generic renderer rules apply to bell items |
| v3 | `android-integrating-sdks` (FCM push) → `android-spec-to-presentation` (heads-up template) | New SDK integration |
| v4 | `vs-sc-implementation` (orchestrates `android-spec-to-data` → `android-domain-mapping` → `android-spec-to-presentation` → pre-build gate → post-build) | Full SC arrives, full feature wiring |

Every build pass before declaring done: `android-pre-build-gate` (mandatory per `CLAUDE.md`).

---

## 3. Backend contract (what we'll need from BE for v4)

Per §18 of the doctrine:

### 3a. Bell list endpoint
```
GET /attention/bell?since={ts}&cursor={c}
→ {
    items: [
      {
        id, source_class, identity_line, attention_line,
        deep_link, group_key, ts, read_at, state_resolved
      }, ...
    ],
    next_cursor, badge_count
  }
```

### 3b. Belief-break event payload (push or polled) — v1.4 Change 1
```
{
  source_class: "SYSTEM_STATE" | ...,
  lifetime: "BELIEF_BREAK",
  occurrence_number: 1,                 // int, 1-indexed, per CSP per event_type.
                                         // Belief break fires when == 1. Future
                                         // rules use > N for escalated behavior.
  event_type: "FIRST_NETBOX_ASSIGNED" | "FIRST_EARNINGS_CREDITED" | ...,
  inform: { title_hi, body_hi, cta_label_hi, why_hi },
  quiz:   { question_hi, options: [{id, label_hi}], correct_id, correction_text_hi? }
}
```

### 3c. Belief-break completion
```
POST /attention/belief-break/{event_type}/answer
body: { selected_option_id }
→ { correct: boolean, correct_option_id, complete: true }
```

### 3d. Bell read/unread sync
```
POST /attention/bell/{id}/read
→ { read_at }
```

### 3e. FCM payload contract
```
data: {
  attention_id, source_class, intensity_level,
  identity_line, attention_line, deep_link
}
notification: { title, body }   // Android system fallback only
```

These are PCs to confirm with backend (Devender, per §18). Until then, mock impl mirrors these shapes.

---

## 4. Foreground / background / killed behaviour matrix

Updated for v1.4 Changes 2 + 3.

| App state | Incoming intensity | Behaviour |
|---|---|---|
| **Foreground, on Home** | Level 1 (NONE) | Append to feed, no notification. |
| Foreground, on Home | Level 2a (PUSH_SILENT) | In-app top banner (dismissible), no system push, item written to bell if applicable. |
| Foreground, on Home | Level 2b (PUSH_SOUND) | In-app top banner + light haptic. Suppress system push (already on Home). |
| Foreground, on Home | Level 3* (gated) | Downgraded to Level 2b in v1. Logged as anomaly. |
| Foreground, on Bell | Any | Suppress system push; bell list updates live; no in-app banner (already on bell). |
| Foreground, on belief-break inform/quiz | Anything | **Suppress** — current attention is atomic (§4a). Queue; resume after quiz completes. |
| Background | Level 1 | No push. Item appears next foreground. |
| Background | Level 2a | System notification, no sound, no vibration. Tap → deep-link to owning surface. |
| Background | Level 2b | System notification + sound + vibration. Tap → deep-link. |
| Background | Level 3* (gated) | Downgraded to Level 2b in v1. |
| Killed | Level 1 | No push. |
| Killed | Level 2a/2b | Push wakes app to MainActivity → cold-start → resolve deep-link → land on owning surface. |

**Rule:** A push notification never opens the bell. Bell is for noticing, not for landing. Push always deep-links to the **owning surface**.

**v1.4 §8a Notification Reference Table** is the authoritative scenario × intensity map for the v3 dispatcher. See `Unified_Attention_Framework_Amendment_v1_4.md` Change 5 — 14 rows covering install/service/pickup/belief-break/policy/wallet/CI + 5 future Level-3 cells. Engineering must not add a scenario not on that table without a product decision and table update.

---

## 5. Non-negotiable rules carried forward

From `CLAUDE.md` §"Non-Negotiable Rules" + this doctrine:

1. No hardcoded labels — every Hindi string from `attention_labels_v1.0_hi_en.json` (v1) or API (v4)
2. No hardcoded thresholds — bell max-50, group-window-1h, archive-7d come from a config repository (constants in v1, SPR in v4)
3. No per-event-type screens — one `BeliefBreakInformScreen` and one `BeliefBreakQuizScreen` rendering any payload
4. Server owns `occurrence_number` — client never tracks (A1, v1.4 Change 1)
5. Bell ordering = received order from API; no client `sort()`
6. No Level 3 activation in v1
7. Bell does not own anything (§5b) — every item must have a `deep_link`
8. No business logic — `DispatchAttentionUseCase` is a deterministic mapping function with zero side effects beyond writing to local store and firing nav events

---

## 6. Risks & mitigations

| Risk | Mitigation |
|---|---|
| Belief-break fires while user is mid-task → execution interrupt | Dispatcher checks foreground route; if user is inside a task drilldown's CTA flow (e.g. install wizard step), defer belief-break inform until they exit |
| Multiple belief-breaks queue up at app open | Show them sequentially in priority order (§13). Never two informs visible simultaneously. |
| Bell becomes a message dump | §15 admission rule enforced at backend. Frontend assumes the rule has been applied; renders whatever the API sends. |
| CI banner duplicated in bell | Hard rule (§5a, §6 CI-specific): `MockAttentionRepository` rejects `source_class = PROGRAM_STATE` & `program = CI` from being a bell item. Real repo also rejects. |
| Designer adds a celebratory "you completed quiz!" screen | §4 rule lock + reviewer skill (`android-rendering`) flags any "completion celebration" composable. |
| First-occurrence drift between mock and real | Mock state is reset-able from debug panel; real state is backend-only. Test plan for v4 includes a "fresh CSP" QA scenario. |
| Foreground suppression breaks legitimate banners | Belief-break inform/quiz alone suppresses — all other foreground attention shows. |

---

## 7. Definition of Done — per version

### v1 done means:
- [ ] `feature/attention/` exists with the directory structure above
- [ ] `AttentionRepository` interface compiles, `MockAttentionRepository` provides 5 belief-break events + 5 sample bell items
- [ ] Bell screen renders empty + items + grouped (§5b)
- [ ] Belief-break inform → quiz flow plays end-to-end for all 5 v1 events
- [ ] Debug panel: trigger any belief-break, reset all, see bell read/unread state
- [ ] `app-mock-debug.apk` builds clean, all 10 pre-build-gate checks pass
- [ ] No hardcoded Hindi — all strings via `attention_labels_v1.0_hi_en.json`
- [ ] No `BuildConfig.FLAVOR == "mock"` checks anywhere in `feature/attention/` (binding via Hilt only)

### v2 done means:
- [ ] Group header renders ("5 नए रिचार्ज") when same `event_type` within 1 hour
- [ ] Tap on bell item marks read, badge decrements, item greys for 7d / state-resolved (whichever first)
- [ ] Earnings ledger shows highlighted proof-moment entries (5 from §4a) — pattern committed to Component Registry
- [ ] Wrong-answer flow shows correction inline; backend ack mocked

### v3 done means:
- [ ] Foreground push → in-app top banner; suppresses system tray
- [ ] Background push → system notification → tap → cold-start deep-link → owning surface
- [ ] Priority resolver picks highest of N concurrent triggers (§13)
- [ ] Level-3 template exists in code with feature-flag `attention.level3.enabled = false` (gated)

### v4 done means:
- [ ] `RealAttentionRepository` replaces mock via single Hilt binding change
- [ ] All 5 backend contracts (3a–3e) wired
- [ ] First-occurrence flag honoured from backend; client store removed
- [ ] QA pass: fresh CSP profile sees all 5 belief-breaks; second login sees none

---

## 8. Open architectural decisions (need 1 review session before v1)

1. Bell entrypoint placement (PC-1) — affects `feature/home-shell/` change
2. Whether `AttentionRepository` should be promoted to `shared/attention-api/` or stay in `feature/attention/data/` (recommendation: stay until v3 push handler in `app/` proves the second consumer)
3. Whether belief-break screens are full-screen or full-bleed bottom-sheet (recommendation: full-screen — §4a "atomic moment" works against partial dismissal)
4. Whether the foreground in-app banner uses the existing Snackbar pattern from `core/common/composables/` or a new `WiomAttentionBanner` (recommendation: new component — Snackbar is for transient confirmations, this is attention)

These are blockers for the v1 spec-to-presentation run. Resolve in the kickoff review.
