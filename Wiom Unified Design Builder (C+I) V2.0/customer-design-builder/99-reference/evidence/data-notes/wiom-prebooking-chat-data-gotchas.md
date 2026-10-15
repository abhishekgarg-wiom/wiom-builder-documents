> Vendored from the maintainer's working notes (Rukmum, Jul 2026 — point-in-time observations; verify against current data before asserting). Moved into the repo per merge-readiness M7, Oct 13 2026.

---
name: wiom-prebooking-chat-data-gotchas
description: Data-quality traps in the Wiom pre-booking chat CSV extracts that silently corrupt period comparisons
metadata: 
  node_type: memory
  type: project
  originSessionId: 406ddb94-2395-4935-acf0-d8dd641e3882
  modified: 2026-07-23T12:12:23.483Z
---

Traps found in `~/Desktop/chat_inputs_booking_window_may15_jul22.csv` (verified 23 Jul 2026).
Re-check these on any fresh extract before comparing periods:

- **Text logging was dead 17 May – 4 June 2026** (`INPUT_TEXT` 100% null), and 33% null on 5 June.
  Rows still exist and are countable, so volume metrics are fine — but every theme/verbatim/chip
  figure must be restricted to **6 June onwards**.
- **~41% of raw rows are exact duplicates.** 3,730 raw → 2,200 after de-duplicating on
  `USER_ID + INPUT_TEXT + INPUT_TIMESTAMP`. Any figure off the raw file is inflated ~1.7×.
- **The CSV has no page/screen column.** Only `PROFILE_COST_BREAKDOWN_FLOW` and
  `EVENT_COST_BREAKDOWN_FLOW` (variants A–I1). The six `APP_PAGE_NAME` pages require running
  Query 1 in `~/Desktop/prebooking_chat_extract.sql` against Snowflake.
- **The two variant columns disagree on 14.5% of rows** where both are populated. Dominant pattern
  is `PROFILE = UNASSIGNED` while `EVENT` carries a real letter, implying PROFILE lags assignment
  — **trust `EVENT_COST_BREAKDOWN_FLOW`** as the record of what was shown.
- **Variants ran sequentially, not concurrently** (A ends 14 Jun; H/I/I1 are July-only), and only
  **6 users** appear in both June and July. Period comparisons are partly variant comparisons on
  disjoint cohorts.
- **~46% of messages are canned chip taps**, and the chip roster changed between periods — a theme's
  volume can move purely because a button appeared or disappeared. Detect chips as identical strings
  ≥12 chars used by 3+ distinct users, and always split chip vs typed.

**Why:** each of these independently produces a plausible-looking but wrong period-over-period read.

**How to apply:** run all six checks before any conclusion. Denominators in
[[wiom-funnel-denominators]].
