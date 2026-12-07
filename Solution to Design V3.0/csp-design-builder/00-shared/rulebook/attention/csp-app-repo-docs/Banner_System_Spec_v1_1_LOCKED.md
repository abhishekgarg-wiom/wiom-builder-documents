# Banner System Spec v1.1

**Date:** April 27, 2026 (v1.1 amendment)
**Original:** April 11, 2026 (v1.0 LOCKED)
**Status:** LOCKED
**Companion to:** TAS Build Spec v2.2 §14b, Home Visual Spec v2.3 §4, Component Registry §2.5, CI Frontend Implementation Note v1.2

---

## §1. Purpose

Banner answers: **"Is there something structurally true about my situation right now?"**

```
Cards = "something changed — act on this"
Banner = "something is structurally true — know this before you act"
```

Not a top card. Not a notification. Not a filter. A persistent screen-level awareness layer.

---

## §2. Three Banner Sources

| Source | Authority | Examples | Who Proposes |
|---|---|---|---|
| **Runtime** | App/Gateway | Offline, stale data, sync failed | Home Gateway |
| **OS-governed** | Source OS | SLA at risk, payout blocked, capability reset, exit in progress | OS state reads |
| **Task-governed** | TAS (from queue projection) | Overdue tasks, active outage, batch growing, unseen updates | TAS banner proposals |

### Hard rule:

Every banner must be derivable from one of these three authorities. No independent logic. Every banner carries a `derived_from` field tracing to its source. If you can't point to the authority → the banner doesn't exist.

### Banner guard (enforceable test):

```
Test: Remove the banner entirely. 
Is any information lost that isn't already visible in the card feed or chips?

  YES → banner is introducing new semantics → REJECT. 
        Banner must not create awareness that doesn't exist elsewhere in the system.

  NO  → banner is correctly summarizing existing state → ALLOW.
        Banner is a convenience layer, not a new truth.
```

**This test must pass for every banner condition before it can be added to the taxonomy (§4).** Banner cannot introduce new logic, new computations, or new governance. It can only surface what TAS queue_projection or OS state reads already know.

---

## §3. Banner Precedence

One banner visible. Others accessible via "+N more."

| Priority | Type | Source | Example |
|---|---|---|---|
| P1 | Runtime blocker | Gateway | "ऑफ़लाइन — पिछला डेटा दिख रहा है" |
| P2 | OS structural blocker | OS read | "पेआउट रोका गया — सपोर्ट से संपर्क करें" |
| P3 | OS warning | OS read | "सेवा गुणवत्ता समीक्षा में — काम कम हो सकता है" |
| P4 | Task warning | TAS | "3 tasks overdue" / "Zone X outage — 8 affected" |
| P5 | Task info | TAS | "12 recharges pending" / "5 unseen updates" |

### "+N more":

```
┌─────────────────────────────────────────────────┐
│ ⚠ ऑफ़लाइन — पिछला डेटा दिख रहा है        +2 more │
└─────────────────────────────────────────────────┘

Tap "+2 more" → bottom sheet listing all active banners ranked by priority.
Each tappable → opens its own detail.
```

### "+N more" sheet constraints:

```
The all_banners sheet is inspect-and-open only.

ALLOWED:
  - Shows ranked list of active banners
  - Each banner tappable → opens its own bounded detail (NAVIGATE or OPEN_DETAIL)
  - Shows severity icon + text for each banner

NOT ALLOWED:
  - No grouping, filtering, or sorting controls in the sheet
  - No actions within the sheet (no dismiss from sheet — dismiss only from primary banner)
  - No banner creation or configuration from the sheet
  - No navigation that bypasses the banner's own tap_target

The sheet is a ranked read-only list. Nothing more.
```

---

## §4. Banner Taxonomy

### §4.1 — Runtime Banners (P1)

| Condition | Severity | Text Key | Dismissible | Tap |
|---|---|---|---|---|
| OFFLINE | WARNING | `banner.offline` | No | NONE |
| STALE_DATA | INFO | `banner.stale_data` | No | NONE |
| PARTIAL_LOAD | INFO | `banner.partial_load` | No | NONE |

Runtime banners NEVER dismissible. Clear when condition clears.

### §4.2 — OS-Governed Banners (P2-P3)

| Condition | OS Source | Severity | Text Key | Dismissible | Tap |
|---|---|---|---|---|---|
| PAYOUT_BLOCKED | Payment OS | CRITICAL (P2) | `banner.payout_blocked` | No | NAVIGATE → Wallet |
| EXIT_ACTIVE | Exit OS | CRITICAL (P2) | `banner.exit_active` | No | NAVIGATE → Exit detail |
| SLA_AT_RISK | Quality OS | WARNING (P3) | `banner.sla_at_risk` | **No** | OPEN_DETAIL → Quality explanation |
| CAPABILITY_INTERVENTION | CI OS | WARNING (P3) | `banner.ci_active` + `banner.ci_active.subtitle` | **No** | NAVIGATE → CI Detail Surface |
| CUSTODY_ATTENTION | Custody OS | WARNING (P3) | `banner.custody_attention` | Yes | OPEN_DETAIL → explanation sheet |

**OS blockers (P2):** NOT dismissible. Clear when OS state changes.
**OS warnings (P3):** SLA_AT_RISK and CAPABILITY_INTERVENTION are NOT dismissible — they represent active business conditions the CSP cannot choose to ignore. They clear when OS state changes (SLA recovers, CI reaches terminal state). CUSTODY_ATTENTION is dismissible — re-surfaces when device count requiring attention increases.

**CAPABILITY_INTERVENTION specifics:** This banner replaces the previous `CAPABILITY_RESET` entry. It is a 2-line banner (title + subtitle) with chevron, navigating to the CI Detail Surface on tap. The CI Detail Surface is defined in CI Frontend Implementation Note v1.2 — it is NOT part of the banner system. The banner system only resolves and renders the banner. The CI `ci_intervention` block in the Home response is raw data for the CI Detail Surface; it does NOT drive the banner. The Gateway reads CI OS state to produce the banner in the standard `banner` payload.

**Worsening comparator for dismissible OS banners:**

| Banner | Resurface When | Comparator |
|---|---|---|
| CUSTODY_ATTENTION | Device count increases | `current_device_count > dismissed_at_value` |

### §4.3 — Task-Governed Banners (P4-P5)

| Condition | TAS Source | Severity | Text Key | Dismissible | Tap |
|---|---|---|---|---|---|
| ACTIVE_OUTAGE_MAJOR | Active incident + affected_count > P_MAJOR_OUTAGE_THRESHOLD | WARNING (P3) | `banner.active_outage` | **No** | OPEN_DETAIL → incident detail |
| ACTIVE_OUTAGE_MINOR | Active incident + affected_count ≤ P_MAJOR_OUTAGE_THRESHOLD | WARNING (P4) | `banner.active_outage` | Yes | OPEN_DETAIL → incident detail |
| OVERDUE_EXISTS | `threshold_state = OVERDUE` count | WARNING (P4) | `banner.overdue_tasks` | Yes | OPEN_DETAIL → overdue task list |
| HIGH_UNSEEN | Total unseen > threshold | INFO (P5) | `banner.unseen_updates` | Yes | OPEN_DETAIL → unseen task list |
| BATCH_LARGE | Batch count > threshold | INFO (P5) | `banner.batch_attention` | Yes | OPEN_DETAIL → batch detail |

**Outage severity split:** Major outages (affecting > P_MAJOR_OUTAGE_THRESHOLD connections, default: 10) are NOT dismissible — they represent a structural situation the CSP must be aware of until resolved. Minor/localized outages are dismissible — re-surface if affected_count increases.

Task banners derive from TAS queue_projection (TAS §14b). No independent logic.

**Worsening comparators for dismissible task banners:**

| Banner | Resurface When | Comparator |
|---|---|---|
| ACTIVE_OUTAGE_MINOR | Affected count increases | `current_affected > dismissed_at_value` |
| OVERDUE_EXISTS | Overdue count increases | `current_overdue_count > dismissed_at_value` |
| HIGH_UNSEEN | Unseen count increases | `current_unseen > dismissed_at_value` |
| BATCH_LARGE | Batch count increases | `current_batch_count > dismissed_at_value` |

---

## §5. Tap Behavior

| Tap Action | Behavior | Used By |
|---|---|---|
| `NONE` | No tap. Informational. | Offline, stale data |
| `NAVIGATE` | Opens module or chip drilldown. Standard navigation. | Payout → Wallet. Exit → Exit detail. |
| `OPEN_DETAIL` | Opens bounded bottom sheet with explanation or entity list. Feed NEVER modified. | Overdue → task list. SLA → breakdown. |

### OPEN_DETAIL bottom sheet:

```
┌─────────────────────────────────────────┐
│  3 tasks overdue                        │
├─────────────────────────────────────────┤
│  [🔧] Restore · #4021 · Sector 15      │  ← tappable → drilldown
│  45 मिनट overdue                         │
├─────────────────────────────────────────┤
│  [🔨] Install · #4089 · Green Park      │  ← tappable → drilldown
│  2 घंटे overdue                          │
├─────────────────────────────────────────┤
│  [🔨] Install · #4102 · Rajouri Garden  │  ← tappable → drilldown
│  3 घंटे overdue                          │
└─────────────────────────────────────────┘
  [swipe down to close — feed unchanged]
```

### Hard rules:

- Sheet shows **pre-computed entity list** (explicit `task_ids`), NOT a filter query
- Gateway resolved the list at composition time — static, not dynamic
- Banner tap NEVER silently mutates the Home feed
- **Selection, not filtering**

---

## §6. Dismiss & Re-Surface

### §6.1 — Dismiss rules:

| Type | Dismissible? | Clears When |
|---|---|---|
| Runtime (P1) | No | Condition clears (reconnect, refresh) |
| OS blocker (P2) | No | OS state changes (payout unblocked, exit completes) |
| OS warning — SLA_AT_RISK (P3) | **No** | OS state changes (SLA recovers) |
| OS warning — CAPABILITY_RESET (P3) | **No** | OS state changes (capability restored) |
| OS warning — CUSTODY_ATTENTION (P3) | Yes | Dismiss → re-surfaces if device count increases |
| Task warning — ACTIVE_OUTAGE_MAJOR (P3) | **No** | Outage resolves |
| Task warning — ACTIVE_OUTAGE_MINOR (P4) | Yes | Dismiss → re-surfaces if affected count increases |
| Task warning — OVERDUE_EXISTS (P4) | Yes | Dismiss → re-surfaces if overdue count increases |
| Task info (P5) | Yes | Dismiss → re-surfaces if count increases |

**Non-dismissible banners clear automatically** when the underlying condition changes in the source system. No CSP action needed. No ops action needed. The source system is authoritative.

### §6.2 — Re-surface logic:

**Dismiss ≠ resolve. Dismiss = "I've seen this." Re-surface = "situation worsened since you last looked."**

```
Rule: re-surface only when current_value > dismissed_at_value

Example:
  1. Banner: "3 tasks overdue" → CSP dismisses (dismissed_at_value = 3)
  2. CSP resolves 1 → count = 2 → NO re-surface (improved)
  3. New overdue → count = 3 → NO re-surface (same as dismissed)
  4. Another overdue → count = 4 → RE-SURFACE: "4 tasks overdue" (worsened)
```

Prevents: dismiss → reappears → dismiss → reappears (spam).
Ensures: dismiss → worse → reappears (meaningful).

### §6.3 — Dismiss state:

| Field | Stored By | Where |
|---|---|---|
| banner_condition | Home Gateway | Per-CSP |
| dismissed_at | Home Gateway | Timestamp |
| dismissed_at_value | Home Gateway | Value when dismissed |

Not in TAS (TAS proposes, doesn't track dismiss). Not in OS (OS doesn't know about banners). Not in frontend (can't be trusted). Server-authoritative at Gateway.

---

## §7. Banner Resolution Algorithm (Home Gateway)

```
On Home load:

1. Collect banner proposals:
   a. Runtime state → 0-N runtime banners
   b. OS state reads → 0-N OS banners
   c. TAS queue response → 0-N task banners

2. For each dismissible banner:
   → Look up dismiss state for this CSP + condition
   → If dismissed AND current_value ≤ dismissed_at_value → suppress
   → If dismissed AND current_value > dismissed_at_value → re-surface

3. Sort remaining by priority (P1 > P2 > P3 > P4 > P5)

4. Return:
   → primary_banner: highest priority
   → additional_count: N-1
   → all_banners: full ranked list
```

---

## §8. Home Response Banner Payload

```json
{
  "banner": {
    "primary": {
      "condition":      "SLA_AT_RISK",
      "severity":       "WARNING",
      "source":         "QUALITY_OS",
      "derived_from":   "quality_os.composite_sla_state = AT_RISK",
      "text_key":       "banner.sla_at_risk",
      "subtitle_key":   null,
      "text_params":    {},
      "tap_action":     "OPEN_DETAIL",
      "tap_target":     { "type": "CHIP_DRILLDOWN", "chip": "quality" },
      "dismissible":    true,
      "priority":       3
    },
    "additional_count": 1,
    "all_banners": [
      { "...primary..." },
      {
        "condition":    "OVERDUE_EXISTS",
        "severity":     "WARNING",
        "source":       "TAS",
        "derived_from": "queue_projection.threshold_state = OVERDUE",
        "text_key":     "banner.overdue_tasks",
        "subtitle_key": null,
        "text_params":  { "count": 3 },
        "tap_action":   "OPEN_DETAIL",
        "tap_target":   { "task_ids": ["uuid1", "uuid2", "uuid3"] },
        "dismissible":  true,
        "priority":     4
      }
    ]
  }
}
```

**Example: CI banner payload (2-line with subtitle):**

```json
{
  "condition":      "CAPABILITY_INTERVENTION",
  "severity":       "WARNING",
  "source":         "CI_OS",
  "derived_from":   "ci_os.ci_state = INTERVENTION_ACTIVE",
  "text_key":       "banner.ci_active",
  "subtitle_key":   "banner.ci_active.subtitle",
  "text_params":    {},
  "tap_action":     "NAVIGATE",
  "tap_target":     { "type": "ROUTE", "route": "ci_detail/CI-2024-0042" },
  "dismissible":    false,
  "priority":       3
}
```

`subtitle_key` is optional. When null → single-line banner. When present → two-line banner with subtitle below title.

---

## §9. Banner API

### Dismiss:

```
POST /home/{csp_id}/banner/dismiss
Body: { "condition": "OVERDUE_EXISTS", "dismissed_value": 3 }
Response: 200 OK
```

No separate "get banners" endpoint. Banners are part of Home response.

---

## §10. What Banner System Is NOT

| Not This | Why |
|---|---|
| A notification system | Screen-level state, not push |
| A second TAS | Does not invent business conditions. Derives from TAS or OS. |
| A priority system for cards | Doesn't reorder cards. Cards follow attention. |
| A filter system | Tap opens bounded detail. Never modifies feed. |
| An independent rules engine | Does not create new business conditions. Performs resolution, precedence, and dismiss-state logic over conditions derived from TAS and OS. |
| A persistence mechanism for cards | Banner persists at screen level. Cards follow normal ordering. |
| A governance system | No invariants. No state machine. No events. |

**Precision note:** The banner system IS NOT "zero logic." Home Gateway performs resolution (precedence), dismiss tracking (worsening comparison), and composition (selecting primary banner). What it does NOT do is invent new business conditions — every banner condition must trace to TAS queue_projection or an OS state read via the `derived_from` field.

---

## §11. Ownership

| Concern | Owner |
|---|---|
| Runtime conditions | Home Gateway |
| OS conditions | Source OS |
| Task conditions | TAS (from queue_projection) |
| Resolution + precedence | Home Gateway |
| Dismiss state | Home Gateway |
| Re-surface logic | Home Gateway (one comparison) |
| Rendering | Frontend (Component Registry §2.5) |

Nobody owns "the banner system." Three propose. Gateway resolves. Frontend renders.

---

## §12. Hindi Label Keys

| Key | Semantic Intent |
|---|---|
| `banner.offline` | Offline — showing last data |
| `banner.stale_data` | Data may be outdated |
| `banner.partial_load` | Some data could not load |
| `banner.payout_blocked` | Payout blocked — contact support |
| `banner.exit_active` | Exit in progress |
| `banner.sla_at_risk` | Service quality under review — work may reduce |
| `banner.ci_active` | सुधार कार्यक्रम चालू — Wiom मदद करेगा |
| `banner.ci_active.subtitle` | नया काम अभी थोड़ा कम मिलेगा |
| `banner.custody_attention` | Device issue needs attention |
| `banner.overdue_tasks` | {count} tasks overdue |
| `banner.active_outage` | {zone} outage — {count} connections affected |
| `banner.unseen_updates` | {count} unseen updates |
| `banner.batch_attention` | {count} pending items need attention |

---

## §13. Rendering

Uses Component Registry §2.5 banner component. No new components.

### §13.1 — Position

**Below Assurance Strip, above task feed.** All banners render in the same position. No banner renders above the Assurance Strip. The strip is the CSP's live dashboard — it scans metrics first, then sees structural awareness (banner), then actionable tasks (feed).

### §13.2 — Layout

| Property | Value |
|---|---|
| Height | 44dp min (single line), auto-expand for 2-line |
| Margin | 12dp horizontal, 4dp top |
| Left accent | 3dp, severity map |
| Background | Severity map |
| Icon | 18dp, severity |
| Title | `type.bannerText` (14sp/600) — always present |
| Subtitle | `type.bodySmall` (12sp/400) — optional, renders below title when `subtitle_key` is present |
| Chevron | `›` right-aligned, `text.hint`, 16dp — shown when `tap_action ≠ NONE` |
| "+N more" | Right-aligned (before chevron if both), `type.bodySmall`, `text.secondary`, tappable |
| Dismiss | 24dp tap target. Only if dismissible. Rightmost element (after chevron). |
| Max visible | 1. Server resolves. Client renders. |

### §13.3 — Single-line vs two-line banners

| Variant | When | Layout |
|---|---|---|
| Single-line | `subtitle_key` absent | Icon + title + ["+N more"] + [chevron] + [dismiss] |
| Two-line | `subtitle_key` present | Icon + (title over subtitle) + ["+N more"] + [chevron] + [dismiss] |

Two-line banners are used when the condition needs both awareness AND context. Example: CI banner — title: "सुधार कार्यक्रम चालू — Wiom मदद करेगा", subtitle: "नया काम अभी थोड़ा कम मिलेगा". Single-line banners are the default for all other conditions.

---

---

## Lock Patches Applied

| # | Patch | What Changed |
|---|---|---|
| 1 | "No logic" wording | §10: "does not invent business conditions; performs resolution and dismiss-state logic" |
| 2 | SLA + Capability non-dismissible | §4.2: SLA_AT_RISK and CAPABILITY_RESET are non-dismissible. Clear when OS state changes. |
| 3 | Outage severity split | §4.3: ACTIVE_OUTAGE_MAJOR (>10 affected, P3, non-dismissible) vs ACTIVE_OUTAGE_MINOR (≤10, P4, dismissible) |
| 4 | all_banners sheet constrained | §3: inspect-and-open only. No grouping, filtering, actions. Dismiss only from primary. |
| 5 | Worsening comparators explicit | §4.2 + §4.3: every dismissible banner has an explicit resurface comparator |
| 6 | Dismiss rules updated | §6.1: reflects per-condition dismissibility, not per-type |
| 7 | CI replaces CAPABILITY_RESET | §4.2: `CAPABILITY_RESET` → `CAPABILITY_INTERVENTION`. Source: CI OS (not Enforcement OS). Tap: NAVIGATE → CI Detail Surface (not OPEN_DETAIL). Governed by CI Frontend Implementation Note v1.2. |
| 8 | Subtitle support | §8 + §13: `subtitle_key` field added to payload. When present, banner renders 2-line (title + subtitle). When null, single-line (backward compatible). |
| 9 | Chevron on tappable banners | §13: Chevron `›` shown when `tap_action ≠ NONE`. Right-aligned before dismiss icon. |
| 10 | Position locked | §13.1: All banners below Assurance Strip, above task feed. No banner above the strip. Single position for all banners ensures precedence system works. |
| 11 | CI flows through banner system | §4.2 note: `ci_intervention` block in Home response is raw data for CI Detail Surface, NOT a banner. Gateway reads CI OS state → produces standard banner in `banner` payload. No bypass. |

---

*Banner System Spec v1.1 | April 27, 2026 | LOCKED*
*Amended from v1.0 (April 11, 2026).*
*Three sources. One resolution. One banner visible. "+N more" for the rest.*
*Banner = persistent awareness. Cards = actionable attention. Two surfaces. Zero overlap.*
*Guard: remove banner → is info lost not in feed/chips? If yes → reject. If no → allow.*
*v1.1: CI integration, subtitle support, position locked, chevron on tap.*
