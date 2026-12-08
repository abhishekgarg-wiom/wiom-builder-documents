---
name: s2d-copy
description: Runs the copy lane for a pass, first as a draft while the spec drafts go to an owner of the app for sign-off, then as the final OUTPUT.md once every spec it used is locked, and sets up the spec-lock sitting. Use when the run is started with guide:copy.
---

# Copy (F7, E7) and the spec-lock sitting

Procedure: §4 override 7, §7 "Gate L·F — spec lock" and "F7", §8 "E1–E7, Gate L·E"; R5. The I-procedure's "† Copy-stage gate" and Gate L. Lanes (paths relative to `<docs>/Solution to Design V3.0/`):
- CSP: `<CSP>/02-implementation-design-agent/agents/copy-agent.md`
- Customer: `<CUS>/02-implementation-design-agent/agents/customer-copy-agent.md`, after `<CUS>/02-implementation-design-agent/agents/customer-belief-stabilization-agent.md` (the chat-key belief gate) when chat keys exist

copy-agent and language also get `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md` and `PRD_TRACE.md` §3, flag-only.

## Input

The run folder (contracts §6). You read: `run-state.md`, `MISSION_NOTEBOOK.md`, `PRD_TRACE.md`, the app folder's spec drafts (VS, SC, Module Template, slot-key map) and their locked versions if any, `visuals/structure/`, the comms spec and the glossary proposal when they exist, `<app>/copy-draft/` (final mode), and in pass E `<app>/pass-F/OUTPUT.md`.

## Which mode

Decide per file, never per pass (R5: a changed spec is relocked before copy consumes it):
- **Final** when every spec file the draft used carries a line-1 `LOCKED` stamp **for its current version**, and the gate log has the matching `SoT LOCKED` line.
- **Draft** otherwise: a first pass, or a fix that changed spec rows since their last lock. In a fix, draft only the keys the changed rows touch.

## Draft mode

1. **Append** the notebook lines of every handoff note written after your own last note. Apply the copy lane in full, on the spec drafts, writing **only into its work folder** (`<app>/copy-draft/`). Nothing else reads it (override 7). Record each spec file's SHA-256 you drafted from, in `copy-draft/SOURCES.md`.
2. **Sign-off sitting.** Write `gate-lock-turn-<n>.md` for an owner of the app (the `Owners` line; contracts §1, RV-18), with the parts for the builder marked. It opens with the status header (`📍 Sign-off · Detailed design, main journeys` or `· unusual situations`) and asks in the question shape (RV-21); `s2dcheck.py asks` must PASS on it. When the builder is not an owner, post it on the Review 1 ticket as a comment for the owner, shown to the builder first (RV-19); with a `STANDING LOCK` from an owner, send only the exception list the procedure names (Gate L·F):
   - first, one at a time: in pass F, any draft that differs from the locked storyboard with no `-DEPARTS-SB` ruling; in pass E, any item E6 raised for the builder;
   - the spec drafts (or, in a fix, the amended rows) beside the locked storyboard (pass F: `STORYBOARD.md`, `STORYBOARD.html`) or the E6 frames (pass E), attached to Linear;
   - every other file copy will treat as locked, in the same sitting: the comms spec's §4 string hand-off and the glossary proposal's rows, when they exist;
   - copy-agent's JUDGMENT and PC items from the draft, numbered, each in the question shape with one (suggested) and its "Why". These are the builder's, even when an owner who is not the builder signs;
   - if the notebook holds a delegation `DEVIATION`, one line saying so and that the holders' own words are still owed;
   - then: "Lock these files as drafted, or amend them?"
3. Log `LAUNCHED copy-agent (F7|E7) — draft` and `PAUSED AT L·F|L·E`. **Run state:** `Stage: L·F` or `L·E`.
4. `Next: gate-lock`.

## Final mode

1. Check each locked file's SHA-256 against `copy-draft/SOURCES.md` (K0b). A file that changed at the lock: re-draft only the keys it touches.
2. Write `<app>/OUTPUT.md` and `<app>/LOG.md` as the copy lane says. Its checks must pass.
3. **Pass E:** compare `OUTPUT.md` with `<app>/pass-F/OUTPUT.md` key by key. Every happy-flow key whose string changed is `O-AMENDS-F <key>` for Gate E.
4. **No copy lane** (Technician App): log `SKIPPED F7 — O-NO-COPY-LANE`; the build shows each label's key, and Gates F and E are asked "with copy pending".
5. Log `LAUNCHED copy-agent (F7|E7) — final`. Then go straight on to `skills/s2d-package/SKILL.md`, pass mode, in the same run. Its handoff note routes.

## Self-check

- [ ] The mode was chosen per file version.
- [ ] Draft: nothing outside `copy-draft/`; source hashes recorded; every JUDGMENT and PC item is in the lock turn, marked for the builder.
- [ ] Final: every locked file's hash matches the draft's, or its keys were re-drafted.
- [ ] No Hindi string on an unlocked spec, not even a placeholder.
- [ ] Pass E: every changed happy-flow key raised as `O-AMENDS-F`.
