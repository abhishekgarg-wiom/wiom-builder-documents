# recharge-calendar-iterations — precedent pointer

**Status:** v0.1 DRAFT — not locked. **Lock authority:** Ashish Agrawal. **Maintainer:** Rukmum (Design).
**Evidence class: DESIGN-EXPLORATION** — 11 visual variants of one surface; no variant chosen, nothing shipped or tested with customers.

## What was explored

The Splash screen "रिचार्ज वाला घर का नेट" (Figma **CA Sep Sprint 2026**, file `2eedz4zZ2nA6j3EYjREcgR`, node 3001:20042) keeps its exact 360×720 layout, but the static 212×200 illustration slot is replaced by a **live animated day-range calendar** cycling 1 → 2 → 7 → 14 → 28 दिन — making day-count flexibility the thing the surface *shows*, not says (Sep 2026, maintainer project record).

Eleven variants, slot-only changes, three families:

- **कैलेंडर/ग्रिड**: V1 card calendar (range band sweep — Airbnb/Google Calendar), V2 tile bloom (GitHub-contribution/Duolingo-streak grid), V3 round dial (Apple-Fitness arc), V4 duration bar (Google Flights), V5 week strips.
- **इंटरनेट-पैटर्न**: V6 end-date pin "कब तक चलेगा" (Jio calendar-month validity — the END date as hero; recorded as likely the most useful for a customer), V7 tear-off calendar, V8 charge meter (रिचार्ज = charge), V9 day path, V10 odometer.
- **हमारा अपना इलस्ट्रेशन**: V11 the existing Splash drawing kept whole with a synthetic 4×7, 1–28 day block (deliberately NOT a real month — the real 5-row month congested the slot; 28 दिन fills it exactly).

Motion decision: the range appears in **one expanding sweep** (420ms, 34ms row stagger) — a day-by-day count-up was built and rejected as jittery. Notes carried forward: micro-interaction sweet spot 200–500ms; "motion grows from the point of focus"; a filled grid reads as one picture instead of a number.

## Where the artifacts live (maintainer's-machine paths, as recorded; not re-verified)

- `./recharge-days-calendar-home.html` (in this folder) (single screen = V1)
- `./recharge-calendar-11-variations.html` (in this folder) (all 11 side by side)
- **Shared artifact:** https://claude.ai/code/artifact/e466bd97-7ed1-411b-95e7-37c5d9806675 — "ग्यारह रिचार्ज कैलेंडर" (three families + a plan-pin control bar freezing all eleven at one duration)
- Source record: maintainer project memory — `project_home_recharge_day_calendar`

## What it established (hypotheses only)

- A day-range calendar can carry the days-not-bill paradigm as a standing visual on an always-seen surface — teaching by looking, not reading.
- Jio's calendar-month validity is the recorded market precedent for framing recharge by its end date (V6).
- Range-sweep (one picture) beats count-up (a number) for this slot — a motion judgment, maintainer-attested, untested.
- **No variant was selected.** The exploration licenses a surface *class*, not a component — exactly how RB-20 cites it.
- What the shipped Splash/home surface renders today: `[ASSUMPTION — verify via customer-code-truth-agent]`.

## What cites it

- `doctrines/Recharge_Belief_Doctrine_v0.1_DRAFT.md` — RBD-12 (the day-calendar is the home paradigm surface).
- `skills/wiom-customer-ux/recharge-belief-model.md` — RB-20 (home mental-model surface; "no variant is chosen; this row licenses the surface class, not a component").

## Verification TODO

- [ ] Code truth: what the Splash/home validity display renders today — customer-code-truth-agent on `customer-app-kotlin`.
- [ ] Comprehension: does any calendar variant measurably improve "कब तक चलेगा" understanding vs the static illustration? Needs a customer-measurement-agent gate before RBD-12 can lock.
- [ ] Variant selection is a future customer-design-run (journey → hierarchy → ui-elements → wiom-motion), not a pick from this folder.
- [ ] Figma tokens recorded in the exploration (booking_cta_bg `#ff66c9` with dark `#161021` label) repeat the CTA-token conflict flagged in `evidence/payment-psychology/` — same ds-steward item, one resolution.

## Sitting record

*(empty — no sitting has reviewed this file)*
