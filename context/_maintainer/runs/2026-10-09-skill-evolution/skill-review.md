# Skill consistency review: workflow-context after ccef98d (S12–S35)

Reviewer: one read-only agent, 2026-10-09. Scope: every file in `skills/product/workflow-context/` (SPEC.md where
SKILL.md points at it), `prompts/*`, the headers of `scripts/lint-folder.sh` and `scripts/interfaces.py` (plus the
INVENTORY and ONEHOME blocks and interfaces.py's main, where a lead needed them), and
`context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`. Checked against `skill-improvements.md` and
`diagnosis/PROPOSAL.md`. These are **leads, not fixes**. Paths are relative to `skills/product/workflow-context/`
unless they say otherwise. Line numbers are at ccef98d.

## Leads, most important first

1. **The orchestrator's own check would revert the interface readers' output.**
   `SKILL.md:206-208` (check 2) says every new path must be inside the agent's write scope, with "nothing in the repo
   for the other roles, whose output goes to scratch". Check 3 then says to revert it. But `prompts/interface-reader.md:51`
   and `SKILL.md:129` have interface readers write `{{FOLDER}}/_maintainer/interfaces/<interface>.md`, which is inside
   the repo. **Why it matters:** an orchestrator that follows check 2 literally deletes the inventory before the author
   runs. The step 3b work is lost, and the author is told (`author.md:99-104`) to end rows that no longer exist.

2. **A fix pass can't touch the interface inventory, yet the checker and graders now send inventory leads.**
   `prompts/author-fix.md:19-21` restates the write scope without `_maintainer/interfaces/*.md` (the Ends as column
   and added rows) or `_maintainer/notes/*.md`. Both are in `author.md:127-128`. The same file says "Same rules and
   write scope as before", which contradicts the list it gives. `checker.md:36-39` (E1) and `RUBRIC.md:69-71` (G4)
   produce leads that mean "add or re-end an inventory row". **Why it matters:** the fixer must either break its scope
   or leave the inventory open while the leads it was sent are about the inventory. The lint `INVENTORY:` check and the
   checker's audit then disagree with what the folder says.

3. **Regression problems: three files give three different procedures.**
   - `SKILL.md:155-157` says the **problem author** writes three problems, one or two of them re-asked word for word.
   - `SKILL.md:197` (`{{MIX}}`) passes the regression problems to the problem author "to repeat word for word".
   - `prompts/problem-author.md:27-29` says the **orchestrator** copies them into the problems file, not the
     problem author. Yet `problem-author.md:5` and `:33` still say "Write three", "three paragraphs P1–P3".
   - `problem-author.md:30` forbids repeating any earlier problem, which is exactly what a regression problem is.
   - `RUBRIC.md:12` says the problem author writes "the round's new problem statements".

   **Why it matters:** the problems file can end up with four or five problems, or with regression problems
   paraphrased (no longer the same test), or with none at all. G4 depends on re-asking the same words.

4. **Placeholders used but not defined: `{{OLD_LEADS}}`, `{{NEW_FOLDERS}}`, `{{SPLIT_POINT}}`.**
   They appear in `prompts/author.md:26-27` (the revise mode line). The Placeholders table `SKILL.md:185-201` has none
   of them. `SKILL.md:193` also says `{{EXTRA_SCOPE}}` "is empty except in restructure", but `author.md:28-29` sets it
   for a revise split too. **Why it matters:** revise is the mode the planned rerun uses. The orchestrator gets no
   guidance on these values, and the table tells it to leave `{{EXTRA_SCOPE}}` empty for a split, so a split author
   could not write the new folders. Every other `{{…}}` is defined and used. One more mismatch: `{{SIBLINGS}}` is
   described as "for the solver" (`SKILL.md:199`), but `grader.md:12` uses it too, and "none" reads oddly there
   ("frozen at none").

5. **A split revise has no defined write scope, inventory location or lint target.**
   `author.md:26-29` and `SKILL.md:253-254` allow splitting a folder. But:
   - the write scope (`author.md:125`) is "ONLY these, inside `{{FOLDER}}`";
   - interface readers wrote into the *old* folder's `_maintainer/interfaces/` (`SKILL.md:129`);
   - the lint runs on one folder;
   - `INVENTORY:` resolves `action:` references only against that folder's `01-actions.md` (`lint-folder.sh:297, 317`).

   **Why it matters:** the owner has already approved splitting booking (commit ca70319). As written, the author either
   writes outside `{{FOLDER}}` or the inventory points at actions in a sibling folder, and the lint fails.

6. **Restructure skips the interface inventory, but the author is told it exists. Refresh never updates it.**
   `SKILL.md:256` says restructure runs "steps 0–3" (3b is left out). `SKILL.md:261-269` gives refresh no inventory
   step. `author.md:99-104` asserts "Interface readers have written pointer rows" and tells the author to rebuild from
   them. The lint's `INVENTORY:` check is silent when the directory is missing (`lint-folder.sh:296`). **Why it
   matters:** the closed inventory (A3) quietly isn't closed in two of the five modes. A refresh whose diff adds a
   screen never gets a row, which is the failure the inventory was built to stop.

7. **`interfaces.py` silently misses an app whose snapshot name differs from its hard-coded name.**
   `scripts/interfaces.py:20-25` hard-codes `CustomerApp-KOTLIN`, `wiom-csp-app`, `Technician-App` and `wiom-hub`. If
   the snapshot folder has another name, `:103-105` prints "not in the snapshot" and carries on. The same happens with
   a wrong `--server` path, which just gives "No candidates". `SKILL.md:117` (repos.txt `name|…`) and step 3b never
   say the names must match. The real local checkout is `wiom-csp-app-apr09`; the 2026-10-08 repos.txt happens to
   name it `wiom-csp-app`. **Why it matters:** A1 exists to make coverage auditable. A mis-named snapshot gives an
   empty CSP-app section with exit 0, unlike `snapshot.sh`, which "fails loudly". SKILL 3b.3 checks rows against
   candidates, so an empty section passes that check too.

8. **The author's write order guarantees `INVENTORY:` errors, and the lint is not partial-aware there.**
   `author.md:117-118` puts "the **Ends as** column of the interface inventory" first and `01-actions.md` fifth. Each
   Ends as value must match a row in `01-actions.md` exactly (`author.md:102`). `lint-folder.sh:314-317` reports
   `"<ref>" is not in 01-actions.md` even under `--partial` (only the empty-cell check is gated by `partial`, `:311`).
   **Why it matters:** every partial lint run during the first write reports one error per action row. The author
   either learns to ignore errors or reorders on its own. Either way, the order and the tool contradict each other.

9. **The solving agent's guide still sends failure handling to the next stage.**
   `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md:4-5` says the next stage reads code for "exceptions,
   failure handling, field-level behaviour". Q8 (`:81`) says "Exceptions, abuse, partial completion, failure… the
   implementation stage settles them in code". After C1, folders *do* carry what each actor is told on failure, who
   holds the case after, and record-dropping races (`TEMPLATE.md:39`, `WRITING-RULES.md:151`, `RUBRIC.md:27-29`).
   **Why it matters:** the solver is the reader those facts were added for. The guide tells it not to expect them,
   and `RUBRIC.md` grades the folder on exactly those facts.

10. **`SPEC.md` is listed as "The approved design" but contradicts the changed skill.**
    `SKILL.md:25` lists it first. `SPEC.md:97-101` says "five roles" and "one agent kept across passes", with no
    interface reader. `:103` lists three modes (no revise). `:48` and `:149` say failure handling and races are out
    of scope. `:45` says "copy" is out. `:111` says "until a pass or a stop" (no PASSED-after-two). `:117-118` says
    "other roles write only their output file". **Why it matters:** an agent that opens the file the skill calls
    "approved" gets the old rules on every point S12–S35 changed. Either mark it superseded in the Files table or
    update the sections that changed.

11. **"Frozen at a commit" is something no agent can do as written.**
    `SKILL.md:160` and `:199`, `solver.md:12` and `grader.md:12` say the sibling folders are "frozen at" a commit. The
    solver has no git and reads working-tree paths. The grader is not told how either. When folders are pipelined
    (`SKILL.md:240`), siblings change under them. **Why it matters:** the solver and grader may read different versions
    of a sibling, and the round is not reproducible. The orchestrator needs a concrete step: extract the commit's
    sibling folders to scratch and pass those paths, or check out a worktree.

12. **G4's "inventory pass" is not defined anywhere.**
    `RUBRIC.md:69-71` says to "send the folder back for an inventory pass". No mode in `SKILL.md:225-269`, no step and
    no prompt says what that is: re-run `interfaces.py` with more seeds, new readers, a fresh author in revise mode?
    **Why it matters:** this is the new stop rule's only action. An orchestrator that reaches it has to improvise.

13. **Refresh and restructure still end on "one test round", which can no longer pass a folder.**
    `SKILL.md:258-259` says "at least one test round" and `:269` says "One test round". `RUBRIC.md:57` says a folder
    is PASSED only after two passing rounds in a row. **Why it matters:** these modes either leave a once-PASSED folder
    in an undefined status or quietly use the old one-round pass. Say what status a refreshed folder carries.

14. **The cost paragraph predates the new roles and the two-round pass.**
    `SKILL.md:60-64` says "a new folder takes 5 launches with one test round, up to 14 at the four-round cap; about
    6–9M tokens". The minimum now includes about 4 interface readers and two rounds (PASSED needs two), plus the
    cross-folder check. PROPOSAL's own estimate for two revise folders is 10–12M. **Why it matters:** the skill tells
    the orchestrator to quote this cost to the user before starting (`:64`). The number given is too low.

15. **The checker grades leads critical/major/minor but is never pointed at the definitions G1/G2 changed.**
    `checker.md:12-13` sends the checker to `WRITING-RULES.md` for "severity definitions". Those are issue severities
    (Critical/High/Medium/Low, `WRITING-RULES.md:180-185`). The lead severities, including "critical means a design
    hazard" and "major needs a counterfactual", live only in `RUBRIC.md:32-38`, which the checker never reads.
    `checker.md:60` adds its own rule ("Don't rate an absolute about what an actor can see as minor"), which can
    conflict with G2's counterfactual test. **Why it matters:** checker severities drive the fix summary
    (`author-fix.md:40-41`) and the orchestrator's re-read of every critical or major claim (`SKILL.md:216`). They now
    use a different scale from the rounds.

16. **The checker is told to report interfaces it "added to the inventory", but it can't write there.**
    `checker.md:72` says "any interface you added to the inventory's gaps". Its write scope is `{{OUT_FILE}}` only
    (`:63`). **Why it matters:** a literal checker edits `_maintainer/interfaces/`. Check 2 then reverts it, and the
    finding is lost unless it was also written as a lead. Reword this as "interfaces the inventory lacks (as leads)".

17. **C4 was applied differently from PROPOSAL.**
    PROPOSAL C4 (`diagnosis/PROPOSAL.md:42`) asks the lint to flag "a figure stated as fact in one file when another
    file marks it UNKNOWN or code default" (recharge's ₹300). S21 (`lint-folder.sh:321-331`) checks something else:
    whether a ₹ figure in the core, outside §8, also appears in a step, actions, lifecycles *or terminology* file. The
    message says "no step, actions or lifecycles file", but `files` includes the terminology file. **Why it matters:**
    the defect C4 was evidenced by is a value stated as fact in one place and marked UNKNOWN in another. A step can
    still state ₹300 as fact while another step marks it UNKNOWN, and ONEHOME passes.

18. **Fresh or resumed author: three statements that disagree.**
    - `SKILL.md:48` says fresh "for a sweep or a revise".
    - `author-fix.md:7-9` adds "or any pass after the author has run several", and S25 includes it.
    - `author.md:8-10` opens "you will be resumed… Keep your understanding", which is wrong for a revise author and a
      fresh fix author.
    - The fresh fix author's mode line ("The folder exists and is current; you are fixing leads on it",
      `author-fix.md:9`) isn't among the modes in `author.md:15-29`, though `SKILL.md:193` says mode lines come from
      that comment.

    **Why it matters:** this is small, but the "several passes" trigger is the one D3 was about, and only one of three
    places has it.

19. **Interface-reader "Not read" candidates have no owner.**
    `interface-reader.md:47` lets a reader list candidates under "Not read". `SKILL.md:131` (3b.3) only checks for a
    row or a "not this workflow" line. The lint ignores those sections, and no step relaunches them. **Why it
    matters:** this is the same failure as F2, a slice that silently never ran, moved one level down. A Wiom Hub section
    can hold hundreds of candidates (PROPOSAL A1: about 300 files), so "Not read" is likely.

20. **The solver's sibling-folder reading list is narrower than the guide's.**
    `solver.md:12-13` allows a sibling's `00-core.md` and "the steps its router names". `USING-WORKFLOW-CONTEXT.md:56-58`
    says to open "only the part the hand-off names". It adds that shared lifecycle references "resolve in the other"
    folder, which means reading the sibling's `02-lifecycles.md`. `RUBRIC.md:14` (the grader's "Sees") doesn't list
    sibling folders, though `grader.md:12` does. **Why it matters:** the solver may be unable to follow a reference the
    guide promises resolves. The grader's role row and prompt also disagree on its inputs.

21. **Booking split not yet reflected; examples still name the old folder.**
    The owner approved splitting booking into booking-fee-to-address and address-to-install (commit ca70319). These
    still name `booking-to-install` as a live folder or example:
    - `USING-WORKFLOW-CONTEXT.md:46`, the folder table and its hand-offs;
    - `SKILL.md:78` ("covers ten");
    - `author.md:110` (`ISS-BOOKING-09`).

    **Why it matters:** this is low until the rerun lands, but the guide's folder table routes solvers and must change
    with the split. Log it in `updates-for-other-context.md` if it isn't already there.

22. **The terminology template was renumbered, but existing folders and nothing in the lint follow.**
    `TERMINOLOGY-TEMPLATE.md:56-70` inserts "5. Owner-ruled terms" and moves "Proposed terms" to 6. All four existing
    terminology files still end at "## 5. Proposed terms". PROPOSAL C5 asked only for "a checklist line". **Why it
    matters:** low. Revise authors will meet a format mismatch with no instruction, and the template grew a section
    where the proposal asked for a line.

23. **Run-specific wording leaked into the skill.**
    `RUBRIC.md:72` says "which rubric each round was graded under". That is the rerun's double grading (PROPOSAL rerun
    step 6), not a standing rule. `author.md:136` still asks for "word counts", though there are no word budgets and
    `author-fix.md` dropped word counts. **Why it matters:** low. Each is an instruction with no purpose in the standing
    skill.

### One-home duplication (the skill's own principle)

24. **The three C1 exceptions are now stated in seven places.** The exceptions are: a message saying what the system
    did or will do; what an actor is told on failure and who holds the case; a race that drops or corrupts a record.
    They appear at:
    - `TEMPLATE.md:35`, `:39` and `:124`;
    - `WRITING-RULES.md:151`, `:154` and rule 9 (`:230-232`);
    - `RUBRIC.md:27-29`;
    - `author.md:80-84`;
    - `checker.md:52-54`;
    - `SKILL.md:295-297`, the lesson.

    Wording already differs between them: "wording that promises nothing" against "message that says what the system
    did". **Why it matters:** this is exactly the drift the skill's one-home rule exists to stop. The same failure (an
    exclusion missed in one file) is what produced the original critical. Pick one home, probably the TEMPLATE
    inclusion table, and point to it.

25. **The wiring and state-space rules are stated five times.** They appear in `author.md:56-64`, `author-fix.md:30-33`,
    `checker.md:27-30`, `WRITING-RULES.md:225-227` and `:236-237`, and `TEMPLATE.md:206-207` and `:227-228`. Rule 6
    in WRITING-RULES leaves out the "every sub-status of an outcome a payout reads" clause that author.md and
    checker.md carry. **Why it matters:** the versions already differ. WRITING-RULES is the shared home every writer
    reads; the prompts could point to rules 6 and 12.

26. **The inventory row format has two homes.** `TEMPLATE.md:209-212` and `interface-reader.md:23` each spell out the
    eight columns. The lint keys only on "Ends as". **Why it matters:** if a column is added to one, the other drifts.
    The reader prompt could point to TEMPLATE.

27. **The pass, regression and mix rules live in RUBRIC, which calls itself their one home (`RUBRIC.md:5-6`), and are
    restated in SKILL.** The restatements are `SKILL.md:155-160` (regression, mix, siblings), `:165-166` (PASSED), the
    `{{MIX}}` row `:197`, the Lessons at `:302-304`, and `problem-author.md:26-29`. Lead 3 is a contradiction that
    came out of this duplication.

28. **The agent budget and the refused-spawn rule are in four places.** They appear in `SKILL.md:54-58`, check 7
    `:220-221`, `author.md:72-74` and `author-fix.md:36-37`. The prompts need the author-side half. SKILL states the
    rule and then repeats it as a check. **Why it matters:** low, but it adds bulk.

29. **The abbreviation allow-list is copied in short forms.** `interface-reader.md:48` gives "CSP, TAS, IVR, OS and
    ISP renewal". `problem-author.md:23-24` gives "CSP, TAS, IVR and canonical terms such as…". `WRITING-RULES.md:61-65`
    also allows PTL, RWGKN, NAS ID, PPPoE ID and UPI ID. **Why it matters:** low. A reader told the shorter list will
    spell out a term the rules keep, or the reverse.

## Proposal rows checked and applied as written

A1 is applied, with differences: the script is named `interfaces.py`, and it does not list navigation-route files
as PROPOSAL said. A2, A3 and A4 are applied. B1 is applied. B2 is applied in author.md and checker.md but is partial
in WRITING-RULES (lead 25). C1 is applied everywhere in the skill but not in USING (lead 9). C2 and C3 are applied.
C4 differs (lead 17). C5 is expanded (lead 22). D1, D2 and D3 are applied (lead 18 covers the D3 wording). E1 and E2
are applied. F1, F2, F3 and F4 are applied. G1, G2 and G3 are applied in RUBRIC but not reachable from the checker
(lead 15). G4 is applied, but the "inventory pass" is undefined (lead 12) and the regression mechanics contradict
each other (lead 3). G5 is applied. G6 is applied, but "frozen" is not actionable (lead 11). G7 and G8 are applied:
no stale score-table or "no fall in majors" references remain outside SPEC.md. No file still asks for the interface
list in a reply. "Five roles" survives only in SPEC.md (lead 10). Step cross-references (2.4, 3b, 6b, 5–7) resolve.
Every external path the skill names exists.
