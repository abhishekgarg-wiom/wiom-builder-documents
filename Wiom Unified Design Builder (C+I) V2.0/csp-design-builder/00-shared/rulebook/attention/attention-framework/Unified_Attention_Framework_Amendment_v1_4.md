# Unified Attention Framework — Amendment v1.4

**Status:** READY FOR LOCK
**Amends:** Unified Attention Framework v1.3
**Principle:** v1.3 content unchanged except where explicitly replaced below.

---

## Change 1: `is_first_occurrence` → `occurrence_number`

### Why

Boolean is limiting. Integer is same implementation cost, supports future behavior without schema changes.

### Replace everywhere

| Before | After |
|---|---|
| `is_first_occurrence = true` | `occurrence_number == 1` |
| `is_first_occurrence` flag | `occurrence_number` field |
| "Add `is_first_occurrence` flag to belief-break-eligible events" | "Add `occurrence_number` (integer) to all attention-eligible events" |

### Affected sections

**Exec summary "What to do" #2:**
```
Before: Add `is_first_occurrence` flag to belief-break-eligible events. (Owner: Devender)
After:  Add `occurrence_number` (integer) to all attention-eligible events. (Owner: Devender)
```

**§4 Belief break lifecycle:**
```
Before: Event fires with is_first_occurrence = true
After:  Event fires with occurrence_number == 1
```

**§4 Rules:**
```
Before: `is_first_occurrence` must be in the event payload from backend
After:  `occurrence_number` must be in the event payload from backend — integer, 1-indexed, tracked per CSP per event type
```

**§4a Implementation table:**
```
Before: `is_first_occurrence` flag per event type per CSP | Backend
After:  `occurrence_number` (integer) per event type per CSP | Backend
```

**§12 First occurrence memory:**
```
Before: Backend tracks via `is_first_occurrence` flag in event payload
After:  Backend tracks via `occurrence_number` field in event payload. Belief break fires when occurrence_number == 1. Future rules may use occurrence_number > N for escalated behavior.
```

**§18 Implementation architecture:**
```
Before: → is_first_occurrence check (belief break only — backend)
After:  → occurrence_number check (belief break at ==1, future rules at >N — backend)
```

**§18 Backend owns:**
```
Before: `is_first_occurrence` flag (per CSP per event type)
After:  `occurrence_number` (integer, per CSP per event type)
```

### What this enables (not v1, but schema-ready)

| occurrence_number | Behavior |
|---|---|
| == 1 | Belief-break (inform + quiz) |
| == 3 | Future: escalated messaging ("फिर से: SLA breach") |
| > 5 | Future: repeat offender pattern detection |
| Any > 1 | Future: "फिर से" prefix on repeat events |

---

## Change 2: Level 2 split into 2a / 2b

### Why

Current Level 2 says "silent or light haptic." New task arrival needs sound — CSP is in the field, phone in pocket. Silent push = missed work. Sound on push notification is standard mobile behavior (WhatsApp, PhonePe), not dispatch aggression.

### Replace §7 Level 2 with

```
### Level 2a — Push / silent

No sound, no vibration. Notification appears in tray.

Use for:
- Slot accepted by customer
- Task status update (routine)
- Policy update
- Install deadline approaching (not imminent)

### Level 2b — Push / sound + vibration

Phone pings and buzzes. CSP hears it in pocket.

Use for:
- New task arrival (install, service, pickup)
- Customer rescheduled
- Belief-break inform
- Service SLA approaching breach (reminder)
```

---

## Change 3: Level 3 redefined — 2×2 matrix, provisioned not activated

### Why

v1.3 conflated "sound + vibration" with "overlay." Sound is normal (Level 2b). Overlay is aggressive (Level 3). Must be separated. And when overlay IS needed, two axes matter: sound and dismissibility. Define the cells now so activation is a product decision, not an engineering build.

### Replace §7 Level 3 with

```
### Level 3 — Screen overlay (PROVISIONED — not active in v1)

Reserved for when CSP must stop current activity and respond.

**What Level 3 adds beyond Level 2b:** Heads-up notification overlaying other apps, regardless of what CSP is currently doing.

**What Level 3 does NOT own:** Sound and vibration alone. Those belong to Level 2b and are active in v1. Level 3 = overlay. Sound/dismissibility are sub-level decisions.

#### Level 3 sub-levels (2×2 matrix)

Two axes. Each use case picks one cell.

Axis 1 — Sound:
  Silent: overlay appears, no audio. CSP sees it when they glance at phone.
  Sound + vibration: overlay appears AND phone pings/buzzes. CSP can't miss it.

Axis 2 — Dismissibility:
  Dismissible: CSP can swipe away. Item goes to feed/bell. No forced action.
  Non-dismissible: CSP must tap to acknowledge (act or dismiss with reason).

┌────────────────┬──────────────────────────────────────┬──────────────────────────────────────┐
│                │            Dismissible               │          Non-dismissible             │
├────────────────┼──────────────────────────────────────┼──────────────────────────────────────┤
│ Silent         │ 3a — "look at this when ready"       │ 3a-ND — "must see this"              │
│                │ Use: deadline warning, recovery       │ Use: critical system state change     │
│                │ reminder                             │ (wallet frozen, exit recommended)     │
├────────────────┼──────────────────────────────────────┼──────────────────────────────────────┤
│ Sound +        │ 3b — "hear + see, act when ready"    │ 3b-ND — "stop everything, act now"   │
│ vibration      │ Use: express install arrival,         │ Use: competing dispatch (first to     │
│                │ priority service request              │ accept wins), emergency service       │
└────────────────┴──────────────────────────────────────┴──────────────────────────────────────┘

#### Activation rules

Level 3 is activated PER USE CASE, not globally. Each activation requires:

1. Product decision: "This use case is dispatch-critical because ______"
2. Cell selection: which of the 4 sub-levels applies
3. Timeout behavior: what happens if CSP doesn't respond in N seconds
4. Fallback: where does the item go after overlay is dismissed/expired

| Future use case | Cell | Why this cell | Timeout |
|---|---|---|---|
| Express install (customer waiting now) | 3b-ND | Customer is waiting. CSP must respond. | 2 min → auto-decline, reassign |
| Priority service (same-hour SLA) | 3b | Urgent but CSP may be mid-task. Dismissible. | 5 min → escalate |
| Device recovery hard deadline | 3a | Important but not second-critical. Silent overlay. | 30 min → bell reminder |
| Competing dispatch (multi-CSP zone) | 3b-ND | First to accept wins. Must respond. | 60 sec → goes to next CSP |
| Critical system state (wallet frozen) | 3a-ND | CSP must see it but no immediate action required. | None — persists until acknowledged |

#### What is NOT activated in v1

All of Level 3. Maximum notification intensity in v1 = Level 2b (push + sound + vibration, no overlay).

No cell in the matrix is active until a specific use case is designated as dispatch-critical by product decision.

#### When to activate

Dispatch mode becomes relevant when: the time between task arrival and CSP response directly affects customer conversion or experience. Today that's not true — CSP schedules within 24 hours. When Wiom launches express tiers, priority SLAs, or competitive dispatch, the relevant cell activates.
```

---

## Change 4: §8 Install and Service rules updated

### Replace §8 with

```
## §8. Install and Service Attention Rules

### Install

New install request → Level 2b (push + sound + vibration). Tap → task drilldown.

Subsequent install updates (slot accepted, rescheduled) → Level 2a (push, no sound).

Install deadline approaching → Level 2a (push, no sound).

### Service

New service request → Level 2b (push + sound + vibration). Tap → task drilldown.

Service SLA approaching breach → Level 2b (push + sound + vibration) + repeat reminder once, 15 minutes before breach.

Subsequent service updates → Level 2a (push, no sound).

### Pickup

New pickup task → Level 2b (push + sound + vibration). Tap → task drilldown.

Subsequent pickup updates → Level 2a (push, no sound).

### Rule

New work arrival = Level 2b (CSP must hear it).
Updates to existing work = Level 2a (CSP sees it when they check).
SLA breach imminent = Level 2b + one repeat.
Screen overlay = Level 3 (not v1).
```

---

## Change 5: Per-scenario notification table (NEW — add after §8)

### Add §8a. Notification Reference Table

```
## §8a. Notification Reference Table

| Scenario | Level | Push | Sound | Vibration | Overlay | Repeat | Tap destination |
|---|---|---|---|---|---|---|---|
| New install request | 2b | ✅ | ✅ | ✅ | ❌ | ❌ | Task drilldown |
| New service request | 2b | ✅ | ✅ | ✅ | ❌ | ❌ | Task drilldown |
| New pickup task | 2b | ✅ | ✅ | ✅ | ❌ | ❌ | Task drilldown |
| Customer rescheduled | 2b | ✅ | ✅ | ✅ | ❌ | ❌ | Task drilldown |
| Slot accepted | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Task drilldown |
| Service SLA breach imminent | 2b | ✅ | ✅ | ✅ | ❌ | ✅ (once, 15 min before) | Task drilldown |
| Install deadline approaching | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Task drilldown |
| Task status update (routine) | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Task drilldown |
| Belief-break inform | 2b | ✅ | ✅ | ✅ | ❌ | ❌ | Inline inform + quiz |
| Policy update | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Policy page via bell |
| Wallet credit/debit | 1 | ❌ | ❌ | ❌ | ❌ | ❌ | — (feed only) |
| Wiom message (material) | 2a | ✅ | ❌ | ❌ | ❌ | ❌ | Owning surface via bell |
| CI activated | 1 | ❌ | ❌ | ❌ | ❌ | ❌ | — (banner appears on next Home visit) |
| Quality state change | 1 | ❌ | ❌ | ❌ | ❌ | ❌ | — (chip updates on next Home visit) |
| | | | | | | | |
| **PROVISIONED — not active in v1** | | | | | | | |
| Express install (future) | 3b-ND | ✅ | ✅ | ✅ | ✅ non-dismissible | ❌ | Task drilldown. Timeout 2 min → auto-decline. |
| Priority service (future) | 3b | ✅ | ✅ | ✅ | ✅ dismissible | ❌ | Task drilldown. Timeout 5 min → escalate. |
| Device recovery deadline (future) | 3a | ✅ | ❌ | ❌ | ✅ dismissible | ❌ | Task drilldown. Timeout 30 min → bell. |
| Competing dispatch (future) | 3b-ND | ✅ | ✅ | ✅ | ✅ non-dismissible | ❌ | Accept/decline. Timeout 60 sec → next CSP. |
| Critical system state (future) | 3a-ND | ✅ | ❌ | ❌ | ✅ non-dismissible | ❌ | Owning surface. No timeout — persists. |

**Rule:** This table is the single reference for engineering. No scenario gets a notification behavior not listed here. New scenarios require a product decision + table update.
```

---

## Change 6: SLA breach repeat reminder (NEW — add to §8)

Already included in Change 4 (§8 rewrite) and Change 5 (notification table).

**Rule:**
- One repeat reminder, 15 minutes before SLA breach deadline
- Same Level 2b (push + sound + vibration)
- If CSP has already acted → no reminder (server checks before sending)
- If CSP opens the task between first notification and reminder → no reminder
- Maximum 1 repeat per task per SLA deadline. Never more.

---

## Amendment Summary

| # | Change | Type | Impact |
|---|---|---|---|
| 1 | `is_first_occurrence` → `occurrence_number` | Schema | 7 references updated. Same behavior now, scalable later. |
| 2 | Level 2 → 2a (silent) + 2b (sound) | Behavior | New tasks get sound in v1. Not gated. |
| 3 | Level 3 = 2×2 matrix (sound × dismissibility) | Provisioned | 4 sub-levels defined. None active in v1. Activation is per use case by product decision. |
| 4 | §8 Install/Service/Pickup rules | Behavior | New arrival = 2b. Updates = 2a. SLA breach = 2b + repeat. |
| 5 | §8a Notification reference table | NEW | Single engineering reference for all notification behaviors. |
| 6 | SLA breach repeat reminder | NEW | One repeat, 15 min before breach, server-gated. |

---

*Unified Attention Framework Amendment v1.4*
*Amends v1.3. Six changes. All behavioral — no architectural change to the framework.*
