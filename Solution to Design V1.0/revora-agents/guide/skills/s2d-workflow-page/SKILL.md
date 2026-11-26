---
name: s2d-workflow-page
description: Builds the Gate W page from the solution workflow and its critique, and writes the one Gate W question for the builder. Use when the workflow critique has passed, or reached its cap, and the run is started with guide:gate-w.
---

# Gate W page (S4c) and the Gate W turn

Procedure: §7 "S4, S4b, S4c" and "Gate W — the solution workflow". Skill lane: `01-solution-to-design-agent/skills/solution-workflow-board/SKILL.md` with its `template.html` (paths relative to `<docs>/Solution to Design V1.0/`). Contracts §7 and RV-3.

## Input

`run-state.md`, `MISSION_NOTEBOOK.md`, `SOLUTION_WORKFLOW.md`, `WORKFLOW_CRITIQUE.md`, `PRD_TRACE.md`, the handoff notes since your last run.

## Steps

1. **Append** the notebook lines of every handoff note written after your own last note. If the critique was not PASS and `workflow-loops` is 2/2, every open PUSHBACK or BLOCK finding becomes an item the builder rules on at Gate W, one per line (contracts §8).
2. **Page.** Apply the solution-workflow-board skill in full: its sections in its order, its rules, its self-check. Save `SOLUTION_WORKFLOW.html` in the run folder. It is a view; the files stay the source.
3. **Publish (RV-3).** Attach `SOLUTION_WORKFLOW.html` to the Linear issue (or keep it in the run folder when there is no issue). Keep the same file name for every version; say the version in the page header and in the attachment's title.
4. **Gate W turn.** Write `gate-w-turn-<n>.md`, attach it to Linear tagged to the builder, and put its text in your last message before the `Next:` line (contracts §7):
   - the page (file name and version, and where it is attached);
   - the happy flows, one line each; the corner cases counted by class; the screens, new and changed;
   - each open `DD-` decision with the workflow's recommendation; every `SW-` flag the builder owns; the open critique findings left at the cap;
   - the `PRD-` questions with their owner, and which flows each blocks;
   - the critic's verdict;
   - for an amendment mid-run: only the changed part, and which stages it will re-open;
   - if the notebook holds a delegation `DEVIATION`, one line saying so and that the builder's own words are still owed at this gate;
   - then one question: "Is this the solution workflow to build, with these rulings?"
   Ask nothing else in this turn. Rulings come in the builder's reply (contracts §7).
5. **Notebook.** Log `APPLIED solution-workflow-board (S4c) — out: SOLUTION_WORKFLOW.html <version>` and `PAUSED AT W`. Mark S4c DONE. **Run state:** `Stage: W`.

## Output and Next

- `SOLUTION_WORKFLOW.html`, `gate-w-turn-<n>.md`, the notebook, the run state, a handoff note.
- Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.
- `Next: gate-w`.

## Self-check

- [ ] The board skill's own self-check passes.
- [ ] The page shows the workflow version the gate will confirm.
- [ ] Every `DD-` item has its options and a recommendation; every builder-owned flag is listed.
- [ ] One question only, in the procedure's words.
