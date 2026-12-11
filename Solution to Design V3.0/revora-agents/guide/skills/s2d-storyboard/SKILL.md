---
name: s2d-storyboard
description: Draws the storyboard for Gate W·V, each happy flow of the solution workflow as phone screens on the shipped app's captures and the design system's parts with every open decision as screen options, or redraws only the screens a workflow fix, an amendment or the builder's notes touch, and stamps it at the lock. Use when the solution workflow has just been written or fixed in this run, or gate intake has a storyboard change round or the Gate W·V yes.
---

# Storyboard (S4d) and its change rounds

Procedure: §4 override 8; §6 (S4d, S4e); §7 "S4d, S4e — the storyboard, beside the critic" and "Gate W·V — the solution workflow and its storyboard"; §11; R3, R4, R8. Lane: `01-solution-to-design-agent/agents/storyboard-agent.md`. Format: `01-solution-to-design-agent/formats/storyboard-format.md`. Kit: `01-solution-to-design-agent/skills/solution-storyboard/kit/` (`PARTS.md`, `build_storyboard.py`, `storyboard.html`). Paths relative to `<docs>/Solution to Design V3.0/`. Contracts RV-1, RV-14, RV-15.

You apply the storyboard lane yourself (contracts RV-1). Read the lane, the format and `PARTS.md` in full. The lane's hard rules bind you: draw the workflow and nothing else, happy flows only, shipped screens on their capture, kit parts only, every string a marked draft, never a change after the lock.

## Modes

| Mode | When | You do |
| --- | --- | --- |
| Draw | Steps 6 and 8 (contracts §3): right after `s2d-solution-workflow` wrote a version that passes `s2dcheck.py workflow`, in the same run | The first `storyboard.json`, or, after a workflow fix or amendment, a new version redrawing only the screens the new workflow version touches |
| Change round | Gate intake at Gate W·V, the builder's reply carries change notes on screens that keep the workflow as it is | A new version redrawing only the screens the notes touch |
| Lock | Gate intake, an app owner's yes at Gate W·V (Review 1) | The stamp: `status`, `picks`, and a rebuild |

## Input

`run-state.md`, `MISSION_NOTEBOOK.md`, `SOLUTION_WORKFLOW.md` (the version this run wrote or confirmed), `PRD_TRACE.md` §3, each app folder's `PERSONA_BRIEF.md`, `SHIPPED_BASELINE.md` and `baseline/` (screenshots from the app's screenshot repo; unzip `<app>/baseline.zip` when the folder is not there), and `CODE_TRUTH_REPORT.md` for a `CODE ONLY` screen. A change round also: the gate reply and `STORYBOARD_REVIEW.md`. A redraw also: the previous `storyboard.json`.

## Steps: draw and change round

1. **Keep the old version.** Before any redraw, move `storyboard.json` to `storyboard.<YYYYMMDD-HHMM>.json` and `STORYBOARD.md` to `STORYBOARD.<YYYYMMDD-HHMM>.md`. Never overwrite.
2. **Draw** as the lane's method says (steps 1–6): one flow per `HF-`, each shipped screen on its capture with the new part placed in (an `insert` or an `overlay`; coordinates on a 360-wide screen), new screens from the kit's parts, draft strings with `"copy": "draft"`, each open `DD-` as a board (or `"board": false` with the reason), a `key` on each tapped part and a `tap` on each screen step. A redraw raises `version`, changes only the touched screens and steps, and adds a `changes` row per step quoting the reason (the critic's finding, the amendment, or the builder's note verbatim).
3. **A note that changes a flow, a step or a screen of the workflow** is not a storyboard change: raise `SB-WORKFLOW-GAP`, and route the run to `guide:workflow-fix` (gate intake writes that note).
4. **Build and check**, from `<docs>/Solution to Design V3.0/`:
   - `python3 -I 01-solution-to-design-agent/skills/solution-storyboard/kit/build_storyboard.py <run>/storyboard.json` writes `STORYBOARD.html` and `STORYBOARD.md` in the run folder. A FAIL line is yours to fix in `storyboard.json`; never edit the built files.
   - `python3 01-solution-to-design-agent/checks/s2dcheck.py storyboard <run>/SOLUTION_WORKFLOW.md <run>/storyboard.json`. Fix until it passes.
   - No `--png` here: you export the screens at F9, at the start of the review canvas (`skills/s2d-review-canvas/SKILL.md`, contracts RV-15).
5. **Look once** at every capture screen in `STORYBOARD.html`: the new part sits where it should, and hides no shipped row the flow needs.
6. **Flags.** Every `SB-` flag in the file's `flags` list and in the notebook's ledger, with its owner. Log `LAUNCHED storyboard-agent (S4d)` (draw) or `STORYBOARD CHANGED v<m> → v<m+1> — <reason> — steps <ids>` (change round), and `CHECK storyboard — PASS`. **Run state:** `Stage: S4d`, `Latest versions: storyboard v<m>`.

## Steps: lock

Only on the builder's recorded yes at Gate W·V (gate intake writes `WORKFLOW CONFIRMED` and `STORYBOARD LOCKED` first):
1. In `storyboard.json`, set `"status": "LOCKED v<m> by <name>, <ts>"` and `"picks"`: every board's option as its `RULING DD-` line gives it. This is the one content edit allowed (procedure R4).
2. Rebuild with `build_storyboard.py`. The page now shows the locked picks and takes no more marks.
3. Attach the new `STORYBOARD.html` to Linear (RV-3).

## Output and Next

- `storyboard.json`, `STORYBOARD.md`, `STORYBOARD.html` (the page is attached to Linear at the gate step, `s2d-workflow-page`), the notebook, the run state.
- Draw mode writes the run's handoff note, under this skill, `stages: S4, S4d` (with the workflow's files from `s2d-solution-workflow` in `## Files written`), and ends `Next: critic:workflow`.
- Change round and lock: no note of your own; gate intake writes it and routes (contracts §7).

Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.

## Self-check

- [ ] Every happy flow of the app drawn, and nothing the workflow does not have.
- [ ] Every shipped screen on its capture, or `no_capture` with the reason and `SB-NO-CAPTURE`.
- [ ] Every open `DD-` present with the workflow's letters and recommendation.
- [ ] Every string a draft; `"copy": "draft"`.
- [ ] `build_storyboard.py` built and `s2dcheck.py storyboard` passes.
- [ ] A redraw kept the old files, raised the version and listed each change with its reason.
- [ ] A lock stamp only on the builder's recorded yes, with the picks from the `RULING` lines.
