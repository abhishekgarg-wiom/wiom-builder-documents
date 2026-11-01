# Feature: Bell — Notification Inbox

**Current version:** v1 (mock-backed, in progress)
**Branch:** `Bell-icon-v1`
**Governing spec:** Unified Attention Framework v1.3 · `docs/BACKEND_SUPPORT_NOTIFICATIONS.md`

---

## What this feature is

The **bell** is a cross-surface attention inbox reached from the header bell icon. It is a
**routing layer, not a content store** — every item deep-links to its owning surface and the
bell never duplicates content. Backend owns truth, admission, grouping and all display strings;
the app renders the list, marks items read, and routes on tap.

This is the **frontend** workstream (UI + interaction). The backend/architecture workstream is
tracked separately against `docs/BACKEND_SUPPORT_NOTIFICATIONS.md`.

---

## v1 scope (this branch)

| # | Item | Status |
|---|------|--------|
| 1 | Header bell icon visible in **mock + debug** builds (gated off in prod/staging release) | reusing existing `WiomHeader` scaffold |
| 2 | Badge unread count driven by `bell_unread_count` on `/home/feed` (NOT hardcoded) | building |
| 3 | `feature/bell` module — inbox screen (`bell_graph` route) | building |
| 4 | Inbox list: item rows (title, subtitle, relative time, unread dot, grouped count) | building |
| 5 | Data layer: `BellApiService` (`GET /bell/items`, `POST /bell/items/{id}/read`) + `BellRepository` | building |
| 6 | Mark-read on tap → badge/list update | building |
| 7 | Deep-link navigate on tap → owning surface (safe: unknown routes no-op) | building |
| 8 | Neutral empty state + loading + error states | building |
| 9 | Mock fixtures for all states | building |
| 10 | Maestro test IDs on every variable element | building |

**Out of scope for v1 (separate workstreams):** push / FCM delivery (`POST /push/register`),
belief-break inform+quiz flow, proof-moment ledger highlights. These are defined in
`docs/BACKEND_SUPPORT_NOTIFICATIONS.md` §2–§4 and intentionally not built here.

---

## Data contract (v1.3 — what the backend must send)

`GET /bell/items?csp_id={id}&limit=50&after_cursor={cursor}` →

```json
{
  "items": [{
    "id": "bell-001",
    "source_class": "REFERENCE_CHANGE",
    "event_type": "POLICY_UPDATE",
    "title_display": "<server-composed Hindi>",
    "subtitle_display": "<server-composed Hindi>",
    "deep_link": "policies_graph",
    "created_at": "2026-04-27T10:00:00Z",
    "is_read": false,
    "grouped_count": 1,
    "group_key": "POLICY_UPDATE_2026-04-27T10"
  }],
  "unread_count": 3,
  "has_more": false,
  "next_cursor": null
}
```

`POST /bell/items/{id}/read` → `200 OK` (marks read, decrements unread).
Badge: `bell_unread_count` on `/home/feed` (already present on `FeedApiResponse`).

**App owns:** rendering, read/unread visual state, tap→mark-read→navigate, empty state.
**Backend owns:** truth, occurrence tracking, admission (material-change test), grouping
(same `event_type` within 1h), ordering (latest first), max-50 cap, and **all display strings**.

### Backend requirement flagged (gap vs locked contract)

`created_at` is raw ISO (for ordering). v1 renders a **client-side relative time** via label keys
(`bell.time.*`) as an interim. Per the framework's "server-composed display strings" principle,
the backend SHOULD eventually send a `created_at_display` server-composed string (sibling of
`title_display`). Tracked here; not invented into the DTO until backend confirms.

---

## Where the code lives

```
core/model/.../bell/BellNotification.kt        domain model + SourceClass enum
core/network/.../service/BellApiService.kt      Retrofit service + DTOs (@SerialName)
core/data/.../repository/BellRepository.kt       interface
core/data/.../repository/RealBellRepository.kt   impl (flowOn IO) + DTO→domain mapper
core/data/.../repository/di/BellRepositoryModule  Hilt @Binds
feature/bell/                                    module: BellRoutes, BellNavGraph, BellViewModel, BellInboxScreen
app/src/main/assets/bell_labels_hi_en.json       all bell strings (Hindi-primary)
app/src/mock/assets/mocks/bell/*.json            mock fixtures
```

Badge threading touches `feature/home` + `core/model` + `core/data` minimally and additively
(new field with default `0`) — no behavior change to existing home rendering.

---

## Backend dependencies (MUST be handled server-side)

The bell is a thin client over a server-owned inbox. The app **never** decides content,
admission, ordering, or destinations. Each item below is a hard backend dependency for go-live:

| # | Dependency | Owner | Notes |
|---|-----------|-------|-------|
| 1 | `GET /bell/items` returns the inbox | Backend | Latest-first, max 50, grouped server-side. App renders as-is. |
| 2 | `POST /bell/items/{id}/read` marks read | Backend | App fires on tap; backend is the source of truth for unread count. |
| 3 | `bell_unread_count` on `/home/feed` | Backend | Drives the header badge. **Already present on `FeedApiResponse`.** |
| 4 | **`title_display` / `subtitle_display`** — content | Backend | Server-composed Hindi, rendered verbatim. App has **no** content strings for items. |
| 5 | **`deep_link`** — per-item destination | Backend | **The route each item opens is decided by the backend.** App navigates the route string as-is and no-ops unknown routes. The app does NOT map event types → screens. |
| 6 | Admission (what enters the bell) | Backend | Source-class rules + material-change test (§1.4). App shows whatever it receives. |
| 7 | Grouping (`grouped_count` / `group_key`) | Backend | Same `event_type` within 1h. App only renders the count chip. |
| 8 | Ordering | Backend | Latest first; app applies **no** client sort. |

**Deep-linking contract (explicit):** the backend sends a `deep_link` route string per item
(e.g. `wallet_graph`, `policies_graph`, `recharge_graph`, `task_drilldown/{id}/{family}/{state}`).
The frontend's only job is to navigate that string and fail safe if the route is unknown — it
must never infer a destination from `event_type` or `source_class`. New destinations are shipped
by the backend emitting new `deep_link` values for routes the app already registers; no app
release is required as long as the target route exists.

## Next versions

- **v2:** deep-link coverage for all owning surfaces; pull-to-refresh; pagination (`after_cursor`).
- **v3:** real backend integration (swap mock flavor for live `/bell/*`).
- **Separate:** push/FCM, belief-breaks, proof moments.
