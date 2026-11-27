---
name: s2d-workflow-page
description: Builds the two Gate W·V pages, the storyboard page the builder reviews and the workflow page with the full text, and writes the Gate W·V turn with its one question for the builder. Use when the workflow critique has passed, or reached its cap, and the run is started with guide:gate-w.
---

# Gate W·V pages (S4c, S4e) and the Gate W·V turn

Procedure: §7 "S4, S4b, S4c", "S4d, S4e" and "Gate W·V — the solution workflow and its storyboard". Skill lanes: `01-solution-to-design-agent/skills/solution-workflow-board/SKILL.md` with its `template.html`, and `01-solution-to-design-agent/skills/solution-storyboard/SKILL.md` with its kit (paths relative to `<docs>/Solution to Design V1.0/`). Contracts §7, RV-3 and RV-16. The Next value is still `gate-w`: it names Gate W·V.

## Input

`run-state.md`, `MISSION_NOTEBOOK.md`, `SOLUTION_WORKFLOW.md`, `WORKFLOW_CRITIQUE.md`, `PRD_TRACE.md`, `storyboard.json` and `STORYBOARD.md`, the handoff notes since your last run.

## Steps

1. **Append** the notebook lines of every handoff note written after your own last note. If the critique was not PASS and `workflow-loops` is 2/2, every open PUSHBACK or BLOCK finding becomes an item the builder rules on at Gate W·V, one per line (contracts §8).
2. **Workflow page.** Apply the solution-workflow-board skill in full: its sections in its order, its rules, its self-check. Save `SOLUTION_WORKFLOW.html` in the run folder. It is a view; the files stay the source.
3. **Storyboard page.** Check that `storyboard.json` draws the workflow version the gate will confirm (`s2dcheck.py storyboard`; a stale storyboard is `SP-STALE`: redraw with `skills/s2d-storyboard/SKILL.md` first). Then apply the solution-storyboard skill's §3, steps 1–3: put the workflow page's file name in `links`, and build `STORYBOARD.html` with `build_storyboard.py`. Its §3 step 4 (publish with a review store) does not apply in Revora (RV-16).
4. **Publish (RV-3).** Attach `STORYBOARD.html` and `SOLUTION_WORKFLOW.html` to the Linear issue (or keep them in the run folder when there is no issue). Keep the same file names for every version; say the version in each page's header and in the attachment's title.
5. **Gate W·V turn.** Write `gate-w-turn-<n>.md`, attach it to Linear tagged to the builder, and put its text in your last message before the `Next:` line (contracts §7):
   - the storyboard page first (file name, version, where it is attached), and how to review it here: open it in a browser, walk each flow's strip or tap through it, try the options on each decision board (the flows redraw), then **reply** with each screen to change and what to change (by its step id, such as `hf2-send`), each pick you make (`DD-1 (c)`), and a yes when it is right. Marks made on the page are not saved in Revora (RV-16): the reply is the record;
   - the workflow page (file name and version) for the full text: trace map, critique, out of scope, build notes;
   - the happy flows, one line each with their screen count; the corner cases counted by class; the screens, new and extended;
   - each open `DD-` decision with the recommendation and whether it has a board; every `SW-` and `SB-` flag the builder owns; the open critique findings left at the cap;
   - the `PRD-` questions with their owner, and which flows each blocks;
   - the critic's verdict;
   - for an amendment mid-run: only the changed part, and which stages it will re-open;
   - if the notebook holds a delegation `DEVIATION`, one line saying so and that the builder's own words are still owed at this gate;
   - then one question: "Review the storyboard on the page and reply with your changes and picks, or a yes when it is right. Is this the solution to build?"
   Ask nothing else in this turn. Rulings come in the builder's reply (contracts §7).
6. **Notebook.** Log `APPLIED solution-workflow-board (S4c) — out: SOLUTION_WORKFLOW.html <version>`, `STORYBOARD PUBLISHED v<m> STORYBOARD.html — workflow v<n>.r<k>; flows <n>; screen steps <n>; boards <n>; drawn without a capture <n>` and `PAUSED AT W`. Mark S4c and S4e DONE. **Run state:** `Stage: W`.

## Output and Next

- `SOLUTION_WORKFLOW.html`, `STORYBOARD.html` and `STORYBOARD.md` (rebuilt), `gate-w-turn-<n>.md`, the notebook, the run state, a handoff note.
- Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.
- `Next: gate-w`.

## Self-check

- [ ] The board skill's own self-check passes.
- [ ] Both pages show the versions the gate will confirm: the workflow's, and the storyboard drawn on it (`s2dcheck.py storyboard` passes).
- [ ] The turn says that marks on the page are not saved, and that the reply is the record.
- [ ] Every `DD-` item has its options and a recommendation; every builder-owned flag is listed.
- [ ] One question only, in the procedure's words.
