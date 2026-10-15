> Vendored from the maintainer's working notes (Rukmum, Jul 2026 — point-in-time observations; verify against current data before asserting). Moved into the repo per merge-readiness M7, Oct 13 2026.

---
name: wiom-funnel-denominators
description: Wiom new-app-user denominators for the pre-booking chat analysis — June and July 2026
metadata: 
  node_type: memory
  type: project
  originSessionId: 406ddb94-2395-4935-acf0-d8dd641e3882
  modified: 2026-07-23T12:12:10.533Z
---

New app users entering the Wiom app funnel, supplied by the user on 23 Jul 2026 and not
derivable from any local file:

- **June 2026 (full month, 30 days):** 48,118
- **1–22 July 2026 (22 days, month-to-date):** 49,800 — confirmed by the user as MTD actuals,
  not a full-month projection. July's daily entrant rate is therefore ~41% above June's
  (1,604/day → 2,264/day).

**Why:** every pre-booking chat metric has to be expressed per 1,000 entrants; raw chat counts
across a 30-day and a 22-day window are not comparable, and the MTD-vs-full-month reading flips
the deflection verdict.

**How to apply:** use these as the denominator for chatters-per-1k and messages-per-1k. For the
text-clean window (6–30 June, because `INPUT_TEXT` is empty 17 May – 5 Jun), prorate June to
48,118 × 25/30 ≈ 40,098. See [[wiom-prebooking-chat-data-gotchas]].
