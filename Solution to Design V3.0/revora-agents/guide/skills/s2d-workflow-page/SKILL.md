---
name: s2d-workflow-page
description: Builds Review 1 (Gate W·V), the workflow and storyboard pages as records, the working prototype the solution is reviewed on, and the draft Review 1 ticket for the app's design owner, then writes the Review 1 turn. Use when the workflow critique has passed, or reached its cap, and the run is started with guide:gate-w.
---

# Review 1 (Gate W·V): pages, the working prototype, the ticket draft, the turn

Procedure: §7 "S4, S4b, S4c", "S4d, S4e", "S4f" and "Gate W·V"; `phases/phase-1-understand.md` (S4f, Gate W·V, the Review 1 ticket, standing rulings); `reference/sign-offs.md` §3. Skill lanes: `01-solution-to-design-agent/skills/solution-workflow-board/SKILL.md` with its `template.html`, `01-solution-to-design-agent/skills/solution-storyboard/SKILL.md` with its kit, and `01-solution-to-design-agent/agents/review-prototype-agent.md` with the working-prototype kit (`skills/working-prototype/`) (paths relative to `<docs>/Solution to Design V3.0/`). Talking: `formats/talking-card.md`, and `formats/talking-to-people.md` §6 example 1. Contracts §7, RV-3, RV-16 and RV-18 to RV-21. The Next value is still `gate-w`: it names Gate W·V.

## Input

`run-state.md`, `MISSION_NOTEBOOK.md`, `SOLUTION_WORKFLOW.md`, `WORKFLOW_CRITIQUE.md`, `PRD_TRACE.md`, `storyboard.json` and `STORYBOARD.md`, the handoff notes since your last run.

## Steps

1. **Append** the notebook lines of every handoff note written after your own last note. If the critique was not PASS and `workflow-loops` is 2/2, every open PUSHBACK or BLOCK finding becomes an item the builder rules on at Gate W·V, one per line (contracts §8).
2. **Workflow page.** Apply the solution-workflow-board skill in full: its sections in its order, its rules, its self-check. Save `SOLUTION_WORKFLOW.html` in the run folder. It is a view; the files stay the source.
3. **Storyboard page** (a record, not the review link). Check that `storyboard.json` draws the workflow version the gate will confirm (`s2dcheck.py storyboard`; a stale storyboard is `SP-STALE`: redraw with `skills/s2d-storyboard/SKILL.md` first). Then apply the solution-storyboard skill's §3, steps 1–3: put the workflow page's file name in `links`, and build `STORYBOARD.html` with `build_storyboard.py`. Its §3 step 4 (publish with a review store) does not apply in Revora (RV-16).
4. **The working prototype (S4f, contracts RV-20).** Apply `agents/review-prototype-agent.md` in full, its rules' one home: the working-prototype kit in `review1` mode, data in `<run>/prototype-data/` (the kit's SKILL.md §3), every happy flow and known corner case working, every channel the solution uses side by side, an A/B/C switch per open `DD-` decision with its four objective rows (goal, customer effort, risk, team effort; "Not measured." where unknown, never invented) and its "Why <letter>", the flow chart tab and the solution notes inside. Build `REVIEW1_PROTOTYPE.html` and `.md` with `build.py build … --mode review1`; `selftest` must PASS at 1440 and at 500; look at the `shots`. `s2dcheck.py reviewproto <run>/SOLUTION_WORKFLOW.md <run>/REVIEW1_PROTOTYPE.md` must PASS. No Chrome for the selftest: a blocked note, `Next: blocked: no Chrome for the working prototype's selftest`. On a round (a change note, an amendment), rebuild from the changed data only (kit §6).
5. **Publish (RV-3).** Attach `REVIEW1_PROTOTYPE.html`, `STORYBOARD.html` and `SOLUTION_WORKFLOW.html` to the Linear issue (or keep them in the run folder when there is no issue). Keep the same file names for every version; say the version in each page's header and in the attachment's title. The prototype is the only review link; the other two are records.
6. **The Review 1 ticket, drafted** (`reference/sign-offs.md` §3, contracts RV-19). Write `<run>/_operator/scratch/MSG_review1_ticket.md` for the app's owners: title `Review 1: <feature> (<app>): please approve the solution`; the plain brief from the workflow's §0 "Review brief" (the problem, the objective, who the customer is, the jobs to be done, today's journey and the new one, how it helps, the decisions in the question shape with their suggestion and "Why"); the links (the prototype file, the workflow page, the draft screens, as attachments on the PRD issue); how to answer ("Comment **Approve**, or what to change, on this ticket"); when the builder is not an owner, the standing-lock offer as a second question. Plain words, no codes, no customer personal data, no secrets. `s2dcheck.py asks` must PASS on it. Nothing goes to Linear yet. When the builder is an owner of the app (the `Owners` line), skip this step and say in the turn that their own yes signs.
7. **Review 1 turn.** Write `gate-w-turn-<n>.md` in the shape of `talking-to-people.md` §6 example 1, attach it to Linear tagged to the builder, and put its text in your last message before the `Next:` line (contracts §7). `s2dcheck.py asks` must PASS on it.
   - **The status header first** (RV-21): `📍 Review 1 of 3 · Agree the solution` · `Running now: nothing, waiting for you` · `You need to: <tap through and reply Lock it, with picks or changes>` · `Next: <the detailed design of the main journeys>`.
   - **The working prototype**, the only link: how to use it (tap through every journey and unusual situation, switch each decision's options beside the phones and compare them on the four rows, not the look, every channel on, the flow chart and the solution notes). Marks made on the page are not saved in Revora (RV-16): the reply is the record, so say how to bring them: tap **Your reply** on the page (top bar, or Reply on a phone), then **Copy my reply**, and paste it in the reply (RV-23). A pick, "Something new" with their own idea, and a note under any step all travel that way.
   - **Short** (about 15 lines before the choices): the happy flows, one line each with their screen count; one line on how the solution helps the PRD's goal and one on the user; at most five decisions in the question shape (the ones that change the most screens; the rest are switches with the suggestion marked, and the message says so); a **Good to know** block of at most four lines (corner cases by class, the screens new and extended with any drawn without a capture, the `PRD-` questions with their owner, the critic's verdict). The workflow page has the full text. Every builder-owned `SW-` or `SB-` flag and every critique finding left at the cap is a `DD-` decision on the page, never only in chat.
   - **The ticket** (when step 6 ran): show the draft and ask one numbered question: which owner to assign (the app's owners, the one you suggest first with why), and "Reply **create it**".
   - **Standing rulings**, each as a message of its own after the turn (`phase-1-understand.md`, "Standing rulings"): the delegation, from the builder; the standing lock, from an owner (the builder when they are one; otherwise it rides on the ticket).
   - for an amendment mid-run: only the changed part, and which stages it will re-open;
   - if the notebook holds a delegation `DEVIATION`, one line saying so and that the holder's own words are still owed at this gate;
   - then one question: "Is this the solution to build? Reply **Lock it**, with any picks or changes, or paste what **Copy my reply** gives you." "Accept all suggestions" is always a valid reply.
   Ask nothing else in this turn. Rulings come in the reply (contracts §7).
8. **Notebook.** Log `APPLIED solution-workflow-board (S4c) — out: SOLUTION_WORKFLOW.html <version>`, `STORYBOARD PUBLISHED v<m> STORYBOARD.html — workflow v<n>.r<k>; flows <n>; screen steps <n>; boards <n>; drawn without a capture <n>`, `REVIEW PROTOTYPE BUILT v<p> — REVIEW1_PROTOTYPE.html — selftest PASS — …` and `REVIEW PROTOTYPE PUBLISHED v<p> REVIEW1_PROTOTYPE.html …`, `REVIEW TICKET DRAFTED <ts> — MSG_review1_ticket.md — <app>` (when drafted), `REVIEW ASKED …` and `PAUSED AT W`. Mark S4c, S4e and S4f DONE. **Run state:** `Stage: W`; `Latest versions: … prototype REVIEW1_PROTOTYPE.html v<p>`.

## Output and Next

- `SOLUTION_WORKFLOW.html`, `STORYBOARD.html` and `STORYBOARD.md` (rebuilt), `REVIEW1_PROTOTYPE.html` and `.md` with `prototype-data/`, `_operator/scratch/MSG_review1_ticket.md`, `gate-w-turn-<n>.md`, the notebook, the run state, a handoff note.
- Packet: the whole run folder (contracts §6). In `## Packet for the next step`, name the files the next step reads first.
- `Next: gate-w`.

## Self-check

- [ ] The board skill's own self-check passes.
- [ ] Both pages show the versions the gate will confirm: the workflow's, and the storyboard drawn on it (`s2dcheck.py storyboard` passes).
- [ ] The working prototype's selftest PASS at 1440 and 500, and `s2dcheck.py reviewproto` PASS; it is the turn's only review link.
- [ ] Every `DD-` decision has its four rows and a "Why"; every builder-owned flag is a decision on the page.
- [ ] The ticket draft (unless the builder is an owner) passes `s2dcheck.py asks`, and nothing went to Linear without "create it".
- [ ] The turn opens with the status header, says marks on the page are not saved, passes `s2dcheck.py asks`, and asks one gate question in the procedure's words.
