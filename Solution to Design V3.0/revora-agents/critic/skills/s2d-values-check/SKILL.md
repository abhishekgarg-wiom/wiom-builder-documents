---
name: s2d-values-check
description: Scores the built pass against Wiom's values from the prototype's captures, as the wioms-way lane, into WIOMS_WAY_SCORECARD.F.md for the happy flows or WIOMS_WAY_SCORECARD.md for the whole solution. Use when the run is started with critic:values, or first in critic:check.
---

# Values check (F10, E10)

Lanes (paths relative to `<docs>/Solution to Design V3.0/`):
- CSP: `<CSP>/00-shared/agents/wioms-way.md`
- Customer: `<CUS>/00-shared/agents/customer-wioms-way.md`

Procedure: §6 rows F10 and E10; §7 "F10 — values"; §8 "E10–E12"; the alias table and overrides in §4. The I-procedure's "I9 contract (wioms-way)". Read the lane in full: it is your instructions.

## Input

`run-state.md`, `MISSION_NOTEBOOK.md` (read only), `<app>/PASS_F.md` (pass F) or `<app>/PASS_E.md` (pass E), in pass F the review canvas's renders (`<app>/review-canvas/png/`: drawn screens, no build, contracts RV-25; the scorecard's header says "drawn screens, no build") and the Guide's handoff note; in pass E the prototype capture (`prototype.zip`, unzipped to `<app>/prototype/`: its `capture/` PNGs and UI dumps) and the Builder's handoff note. After a redraw or a rebuild: the boards it changed or the build report's "Screens this round can change", and the last scorecard.

## Steps

1. Apply the lane with the alias table: where it says `DESIGN_PACKAGE.draft.md`, read the pass package; where it says Gate V, read Gate E; its I9 is F10 or E10 here.
2. Score from the captures, the APK's own screens. Every ❌ or ⚠️ becomes a `W-` flag naming its owning lane (as the I-procedure's I9). Rewrites are proposals routed to their lane, never applied.
3. Write the lane's verdict verbatim as `<app>/WIOMS_WAY_SCORECARD.F.md` (pass F) or `<app>/WIOMS_WAY_SCORECARD.md` (pass E). After a rebuild (a HOLD fix, or a change asked at Gate F or E: procedure §7 "Changes asked at Gate F", §8), re-score only the redrawn or recaptured screens and the `W-` flags they touch; the rest carries, and the header says so.
4. Notebook lines: `LAUNCHED wioms-way (F10|E10) …` and the verdict.

## Next

- Pass F: `Next: guide:gate-f`. Packet: the whole run folder (contracts §6).
- Pass E: go on to `skills/s2d-design-qa/SKILL.md` in the same run. Its routing is in `skills/s2d-coverage/SKILL.md`, which writes the run's one handoff note.

## Self-check

- [ ] Scored from captures of the APK, not from specs or frames.
- [ ] Every ❌ and ⚠️ is a `W-` flag with its owning lane.
- [ ] No rewrite applied; each is a routed proposal.
