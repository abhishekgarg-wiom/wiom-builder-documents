# Attention Framework — Scenarios, Flows, States

Catalog of every scenario the framework must handle, the flow each follows, and the UI states each surface must support. Driven by `Unified_Attention_Framework_v1_3.md`.

Read alongside:
- `FEATURE_STATUS.md` — what's owned, version roadmap
- `IMPLEMENTATION_PLAN.md` — module structure, skill chain, backend contracts

---

## 0. Index

**Scenarios** are organised by source class (§3):

- A. Belief-break scenarios (5) — §4a locked list
- B. Proof-moment scenarios (6) — §4a non-quiz layer
- C. Task-event scenarios (TASK_EVENT, §3.1)
- D. System-state scenarios (SYSTEM_STATE, §3.2)
- E. Program-state scenarios (PROGRAM_STATE, §3.4) — CI
- F. Reference-change scenarios (REFERENCE_CHANGE, §3.5) — policy
- G. Human-conversation scenarios (HUMAN_CONVERSATION, §3.3) — v1 routes through bell
- H. Bell mechanics scenarios (read, group, archive, overflow)
- I. Priority-resolution collision scenarios
- J. Push lifecycle scenarios (foreground / background / killed)

**Flows** are step sequences for each scenario.

**States** are catalogued per surface at the end.

---

## A. Belief-Break Scenarios (5) — Tier 3 → Tier 2 (renderer)

All 5 are LOCKED in §4a. Each fires **proactively, BEFORE the consequence**, and triggers the inform → quiz atomic flow.

| ID | Trigger event | Old model | New model | Fires when |
|---|---|---|---|---|
| **A1** | First NetBox assigned | Idle device has no cost | Unused asset = daily loss | First NetBox row appears in CSP's inventory |
| **A2** | First earnings credited | My money, take whenever | 2×/week, governed days | First credit lands in wallet |
| **A3** | First connection activated | Unclear payout | ₹300 per recharge | First successful activation |
| **A4** | First pickup task assigned | Pickup is unpaid chore | ₹50 per pickup | First pickup row in feed |
| **A5** | Onboarding OR first quality eval | Bonus is fuzzy | Quality → bonus + routing | Onboarding day OR first quality score available |

### Standard belief-break flow (applies to all 5)

```
[backend] event fires with is_first_occurrence = true
   ↓
[client] AttentionDispatcher receives event
   ↓
[client] check foreground state:
   ├── on Bell screen          → suppress, queue for next foreground tick
   ├── inside task wizard step → defer until user exits
   └── otherwise               → continue
   ↓
[ui] navigate to BeliefBreakInformScreen (full-screen)
   ↓
[ui] render: title_hi, body_hi (what + why + consequence), CTA "ठीक है"
   ↓
[user] taps "ठीक है"
   ↓ (same flow, NO separate entry point)
[ui] navigate to BeliefBreakQuizScreen
   ↓
[ui] render: question_hi, 2-3 options, CTA "जवाब दें"
   ↓
[user] selects option, taps "जवाब दें"
   ↓
[client] POST /attention/belief-break/{event_type}/answer
   ↓
[backend] returns { correct: bool, correct_option_id, complete: true }
   ↓
   ├── correct=true  → ui shows "✓ सही" (1.5s) → pop back to wherever user was
   └── correct=false → ui highlights correct option in green, shows correction text → CTA "ठीक है" → pop back
   ↓
[backend] marks belief-break complete (event_type × csp_id)
   ↓
NEVER FIRES AGAIN for this CSP × this event_type
```

### States — BeliefBreakUiState
- `Inform(payload)` — title, body, CTA
- `Quiz(payload, selectedId?)` — question, options, current selection
- `Submitting` — after tap, awaiting backend ack (max 2s timeout, retry once, fall through to local-correct)
- `AnsweredRight` — green checkmark, 1.5s auto-dismiss
- `AnsweredWrong(correctId, correctionText)` — red on selection, green on correct, CTA "ठीक है"
- `Complete` — about to pop back, no-op state for nav

### Forbidden states (per §4a)
- ❌ Skippable — there is no `Skipped` state
- ❌ "Later" — there is no `Deferred` state
- ❌ Score / streak / next-question — there is no `NextQuestion` state
- ❌ Re-take — `Complete` is terminal forever

---

## B. Proof-Moment Scenarios (6) — Tier 2 (renderer)

Per §4a these are NOT belief breaks. No quiz. No interrupt. Just a **highlighted ledger entry** confirming the rule fired in real life.

| ID | Proof moment | Where | What CSP sees |
|---|---|---|---|
| **B1** | First carry-fee debit | Earnings ledger | Highlighted row: "−₹20 कैरी शुल्क" |
| **B2** | First ₹300 credit | Earnings ledger | Highlighted row: "+₹300 रिचार्ज" |
| **B3** | First ₹50 pickup credit | Earnings ledger | Highlighted row: "+₹50 पिकअप" |
| **B4** | First blocked withdrawal | Wallet | Disabled CTA + reason: "अगला दिन: बुधवार" |
| **B5** | First bonus = 0 / reduced | Earnings drilldown | Bonus block shows zero outcome |
| **B6** | First routing reduction | CI banner / Quality | "नया काम अभी कम मिलेगा" |

### Proof-moment flow

```
[backend] state event includes flag is_proof_moment_first = true
   ↓
[client] event lands in feed/wallet/earnings as it normally would (Level 1)
   ↓
[ui] component (LedgerRow / WalletStrip / CIBanner) reads flag → applies
     "highlight" decoration (gold-tint or side-bar — PC-5)
   ↓
[user] sees the entry. May tap to drill into it. No interrupt. No quiz.
   ↓
[backend] marks proof-moment shown (or just stops sending the flag once shown)
```

### States — proof-moment decoration
- `Standard` — normal ledger row
- `Highlighted(proof_kind)` — gold tint or side-bar (decision in PC-5)
- `Highlighted_Read` — once user has scrolled past it, decoration may persist or fade (PC-5b)

---

## C. Task-Event Scenarios — Tier 2

Per §3.1 — task changed in a way that may affect action. Lifetime = TaskCorrection (§4B) or none (just a render update).

| ID | Trigger | Surface | Intensity | Bell? |
|---|---|---|---|---|
| C1 | New install task arrives | Home feed (top) | Level 2 (push when bg) | No (already in feed) |
| C2 | New service ticket arrives | Home feed | Level 2 | No |
| C3 | Customer accepted slot | Home feed task card update | Level 1 | No |
| C4 | Customer rescheduled | Home feed task card + reminder | Level 2 | No |
| C5 | Slot proposal expired | Task card + return-to-queue | Level 2 | No |
| C6 | New pickup task | Home feed | Level 2 (and triggers A4 if first) | No |
| C7 | Install delayed (TaskCorrection) | Task drilldown | Level 1 (in-context) | No |
| C8 | Complaint escalated | Task drilldown + feed badge | Level 2 | No |
| C9 | Service same-day urgent | Home feed (top) | Level 2 (Level 3 when dispatch mode active — gated) | No |

### Task-event flow

```
[backend] task state changes
   ↓
[client] delta sync pulls new task / task update
   ↓
[client] AttentionDispatcher: source_class = TASK_EVENT
   ↓
[client] §6: "can CSP act on this as work right now?" → yes → Home feed
   ↓
[ui] task card appears or updates
   ↓ (background only)
[push] FCM payload arrives with deep-link to task drilldown
   ↓
[user] taps push → cold/warm start → resolve → land in task drilldown
```

---

## D. System-State Scenarios — Permanent Guidance

Per §3.2 — state changed, CSP should know. Lifetime = Permanent (§4C). No quiz. Visible while true.

| ID | Trigger | Owning surface | Other surfaces |
|---|---|---|---|
| D1 | Wallet HOLD activated | Wallet (banner + balance treatment) | none |
| D2 | Wallet HOLD lifted | Wallet (banner disappears, no celebration) | none |
| D3 | Carry fee active | NetBox (drilldown shows fee count + total) | Earnings ledger row links to NetBox |
| D4 | Carry fee stopped | NetBox state changes; banner disappears | none |
| D5 | Quality at risk | Assurance Strip Quality chip changes color | CI surface links if INTERVENTION_ACTIVE |
| D6 | Payout frozen | Wallet banner | Bell may carry one-time inform |

### System-state flow

```
[backend] state flag turns true (e.g. wallet_state = HOLD)
   ↓
[client] delta sync pulls new state
   ↓
[ui] owning surface renders banner / chip / strip (decoration is tied to live state)
   ↓
(state remains true → banner stays; no one-time logic)
   ↓
[backend] state flag turns false
   ↓
[ui] banner disappears next render. NO celebration screen.
```

### States — banner visibility
- `Hidden` — state false → no banner
- `Visible(payload)` — state true → banner with payload
- `Transitioning` — short fade-out as state flips false (no new screen)

---

## E. Program-State Scenarios (CI) — §14

Per §14 — CI is permanent guidance, NOT a belief break. No quiz. Banner IS the attention mechanism (no bell duplicate).

| ID | Trigger | Surface | Notes |
|---|---|---|---|
| E1 | `ci_state = INTERVENTION_ACTIVE` | Home banner (support-first: "Wiom मदद करेगा") | Non-dismissible |
| E2 | Tap home banner | Navigate to CI surface | Surface explains state + support + action |
| E3 | CI terminal state | All CI UI disappears | NO completion screen |
| E4 | CI ledger entry | Earnings ledger shows visually distinct support money | Links to CI surface |

### CI flow

```
[backend] ci_state ∈ { INTERVENTION_ACTIVE, RECOVERY_CONFIRMED, ... }
   ↓
[ui] home banner visible iff INTERVENTION_ACTIVE
   ↓
[user] tap banner → CI surface
   ↓
[backend] ci_state turns terminal (e.g. RESOLVED)
   ↓
[ui] banner disappears + ledger no longer highlights CI rows
   (per §14: NO terminal-state screen)
```

---

## F. Reference-Change Scenarios — §3.5

Policy / account info changed. Lifetime = depends; usually one-time bell entry that persists until tapped, then archives.

| ID | Trigger | Surface | Intensity |
|---|---|---|---|
| F1 | New policy published (e.g. carry fee rate change) | Bell entry → deep-link to Policies surface | Level 2 |
| F2 | Payout rule change | Bell entry → deep-link to Wallet > Withdraw rules | Level 2 |
| F3 | KYC status change (re-submission needed) | Bell entry + Wallet banner if blocking | Level 2 |

### Flow
```
[backend] reference document updates
   ↓
[client] delta sync pulls bell item with source_class = REFERENCE_CHANGE
   ↓
[ui] bell badge increments
   ↓ (background)
[push] notification → tap → deep-link
   ↓
[user] opens bell or taps push → lands on Policies / Wallet
   ↓
[backend] mark read
```

---

## G. Human-Conversation Scenarios — §15

v1: Wiom message routes through bell only IF it passes the §15 admission rule ("does this change action, consequence, or operating context?").

| ID | Trigger | Bell? | Notes |
|---|---|---|---|
| G1 | "आपका payout KYC issue से रुका है" | Yes | Material — affects action |
| G2 | "NB-4821 का customer cancel कर रहा है" | Yes (links to that task drilldown) | Task-specific, changes next action |
| G3 | "नई policy: carry fee rate change" | Yes (links to Policies) | Material |
| G4 | "Hi, hope you're doing well" | **No** | Generic — admission rule blocks |
| G5 | "Monthly update: everything looks good" | **No** | No new info, blocked |

Frontend assumes backend has applied the §15 admission rule. Frontend simply renders what the API returns. **Test for QA:** ensure no message of type G4/G5 ever lands in the bell payload.

---

## H. Bell Mechanics Scenarios — §5b spec

| ID | Scenario | Expected behaviour |
|---|---|---|
| H1 | Empty bell | Show empty state: "कोई नई सूचना नहीं" (neutral, not celebratory) |
| H2 | 5 unread items, all different event types | Render 5 separate rows. Badge = 5. Latest first. |
| H3 | 5 recharge events within 1 hour | Render as single grouped row: "5 नए रिचार्ज". Badge = 1. |
| H4 | 5 recharge events spread over 4 hours | Render as 5 separate rows (group window = 1h) |
| H5 | Mix: 3 recharge (within 1h) + 2 policy updates | 1 grouped recharge + 2 policy rows. Badge = 3. |
| H6 | Tap unread item | Mark read, badge decrements, item greys, deep-link fires |
| H7 | Tap already-read greyed item | Deep-link fires, no badge change |
| H8 | Underlying state resolves while item still in bell | Item auto-archives next render |
| H9 | Item is read AND state resolved | Item archives immediately on next render |
| H10 | Item is read but state still active | Item stays greyed for max 7 days, then archives |
| H11 | Bell receives 51st item | Oldest archives. (>50 = upstream problem; PC-flag for product if it happens.) |
| H12 | CI banner is active | NO bell item for CI (forbidden, §6 CI-specific) |
| H13 | Push arrives while user is on bell | No system notification; bell live-updates; no in-app banner |
| H14 | Pull-to-refresh on bell | Force delta sync; re-render |

### States — BellUiState
- `Loading` — first-load, no cache
- `Empty` — zero unread, zero archive-eligible items
- `Items(grouped: List<BellRowOrGroup>, badge: Int)` — populated
- `Error(retry: () -> Unit)` — sync failed, show last cache + retry chip

---

## I. Priority Resolution Scenarios — §13

When N triggers fire concurrently, only the highest gets interruptive treatment.

| ID | Scenario | Expected behaviour |
|---|---|---|
| I1 | App opens, queued: belief-break (P1 inform) + new install (P2) | Show belief-break inform; install card lands in feed silently. Belief-break completes → user lands on feed → install card visible. |
| I2 | Wallet HOLD (P3) + new task (P2) arrive in same delta sync | New task gets push (Level 2). Wallet HOLD banner appears on wallet — no interruptive treatment (it's permanent). |
| I3 | Belief-break A1 + Belief-break A4 fire same session | Show A1 first (whichever fired first), then A4 after A1 completes. Sequential, never simultaneous. |
| I4 | CI activates (P4) + policy update (P4) | CI banner shows on home. Policy enters bell. Both visible, neither interrupts the other. |
| I5 | Urgent service P1 (when dispatch mode active) + everything else | P1 wins; others queue/feed/bell. (Currently gated; v1 has no P1.) |

### Flow
```
[client] dispatcher receives N events in same tick
   ↓
[client] sort by priority (1 lowest number = highest)
   ↓
[client] highest gets interruptive surface (inform-screen / heads-up / banner)
   ↓
[client] rest land in their default surface (feed / bell / owning)
   ↓
[client] queue persists across foreground/background
```

---

## J. Push Lifecycle Scenarios — §10

| ID | Scenario | Expected behaviour |
|---|---|---|
| J1 | App in foreground, on Home, Level-2 push arrives | Suppress system tray; show in-app top banner with same identity_line; tap → owning surface |
| J2 | App in foreground, on belief-break inform, Level-2 push arrives | Suppress entirely; queue; deliver after belief-break complete |
| J3 | App in background, Level-2 push | System notification (silent). Tap → resolve deep-link → owning surface (NOT bell). |
| J4 | App killed, Level-2 push | System notification. Tap → cold start MainActivity → resolve deep-link → owning surface. |
| J5 | App in background, Level-2 push, user dismisses tray notification | Item still in bell; no second push. Bell shows on next open. |
| J6 | Level-3 push (when gated off, attempted by backend by mistake) | Client treats as Level-2 (downgraded). Logs anomaly. |
| J7 | Push notification deep-link points to a deleted task | Land on Home with Snackbar: "यह काम अब उपलब्ध नहीं है" |

---

## K. State Catalog — by surface

### Bell screen (`BellUiState`)
| State | Trigger | Visual |
|---|---|---|
| `Loading` | First open, no cache | Skeleton rows (3) |
| `Empty` | 0 items | "कोई नई सूचना नहीं" centered |
| `Items` | ≥1 item | List, latest first, grouped per H3-H4 |
| `Error` | Sync fail | Last cache + "फिर से try करें" chip |

### Belief-break inform screen (`BeliefBreakUiState.Inform`)
| State | Visual |
|---|---|
| Loading payload | Spinner (rare — payload arrives with event) |
| Inform | Title + body + single CTA "ठीक है" |
| Inform → animating to Quiz | 200ms transition, no separate state |

### Belief-break quiz screen (`BeliefBreakUiState.Quiz`)
| State | Visual |
|---|---|
| Quiz unselected | Question + options (none selected) + CTA disabled |
| Quiz selected | Question + options (one selected) + CTA enabled |
| Submitting | CTA → spinner |
| AnsweredRight | Tick over selected option, "✓ सही" toast, 1.5s auto-dismiss |
| AnsweredWrong | Red dot on user choice, green dot on correct, correction text below, CTA "ठीक है" |

### Banners on owning surfaces
| Surface | States |
|---|---|
| Home (CI) | Hidden / Visible(payload) / Hidden-after-terminal (no animation) |
| Wallet | Hidden / HOLD-active / FROZEN / SETTLING (existing wallet states; this feature only governs visibility rule) |
| NetBox | Hidden / Carry-fee-active(count, total) |
| Assurance Strip | (existing chip states; this feature only governs the proof-moment highlight on Quality chip) |

### Push / heads-up
| State | Visual |
|---|---|
| System notification (Level 2) | Title + body, no sound, system icon |
| Heads-up (Level 3, gated OFF in v1) | Same template, sound, vibration — NOT activated |
| In-app foreground banner | Top-anchor, dismiss after 5s OR on tap |

### Earnings ledger (proof-moment row)
| State | Visual |
|---|---|
| `Standard` | Normal row |
| `Highlighted` | Decoration per PC-5 (gold-tint or side-bar) |
| `Highlighted_Read` | Decoration persists or fades per PC-5b |

---

## L. Test scenarios for QA (v1 mock-only)

| ID | What to test | Pass condition |
|---|---|---|
| QA-1 | Trigger belief-break A1 (first NetBox) | Inform screen → quiz screen → answer right → "✓ सही" → pop back. Trigger A1 again → does NOT fire. |
| QA-2 | Trigger belief-break A2, answer wrong | Correction shown, correct option highlighted green, dismiss → does NOT fire again. |
| QA-3 | Reset all belief-breaks via debug panel | All 5 fire-able again on next trigger. |
| QA-4 | Open empty bell | Shows "कोई नई सूचना नहीं" |
| QA-5 | Trigger 5 mock recharge events within 1 hour | Bell shows 1 grouped row "5 नए रिचार्ज", badge = 1 |
| QA-6 | Trigger CI INTERVENTION_ACTIVE | Banner visible on home; NO bell item created |
| QA-7 | Tap belief-break inform "ठीक है" | Goes directly to quiz (no other entry point reachable) |
| QA-8 | Press back from quiz | Back gesture is suppressed (mandatory) |
| QA-9 | Force priority collision (debug) — A1 + new install | Inform fires; install lands in feed; complete inform → see install in feed |
| QA-10 | Trigger proof-moment B1 (first carry-fee debit) | Earnings ledger row highlighted; no quiz |

---

## M. Out of scope (v1)

- Conversation surface (deferred to doctrine v2 + this feature v5+)
- Level 3 dispatch heads-up (gated, never activated in v1–v3)
- Background sync scheduling (handled by existing `core/data` sync; this feature only consumes)
- Analytics events (will be added in v2 once names are agreed with data team)
- Localisation beyond Hindi (English fallback exists in label JSON; other languages out of scope)
