# Challenge: arguments against the proposal

Status: for the orchestrator, before the owner checkpoint · 2026-10-09 · Read: `DIAGNOSIS.md`, `PROPOSAL.md`, the
four analyst reports, and the skill at `skills/product/workflow-context/` (SKILL.md, TEMPLATE.md, WRITING-RULES.md,
RUBRIC.md, prompts/). Row ids (A1…G8) are the proposal's.

## Points, most important first

### 1. Surface readers rebuild the "separate evidence base" the skill already learned to avoid

- **Evidence.** SKILL.md's own lessons from netbox-recovery: "One author plus independent checking beats many small
  agents: a 353-agent run cost ten times more and drifted. A separate evidence base caused 47% of defects; the author
  reads code directly." A2 creates four or more agents that write `_maintainer/surfaces/<interface>.md` for the
  author to write from. That is a separate evidence base by design.
- **The folder evidence for the new role is thinner than the proposal says:**
  - **Booking.** The app facts were *found*. Helper `a145c9` reported the pre-selected sheet, the install detail and
    the missing resend; the author dropped them. The booking analyst tags these A, not E (H1 "Refined": "They were
    lost in authoring"). Handing the author four more files does not fix a compression failure; it adds input.
  - **Recharge.** The author *planned* a CSP app slice and a Wiom Hub slice, and the 20-agent limit refused both.
    F1 and F2 fix that cause directly.
  - **Service.** Its one E lead came from a helper that read the view model but not the failure screen. A closed
    list of files from A1 fixes that without a new role.
- **Alternative.** Keep A1 (the script) and A3 (the closed inventory). Make the **author** fill the inventory itself:
  it reads each candidate from the script's list and writes the row. This keeps "the author reads code directly". If
  the work is too large for one author, the scope is too large (see point 5). If readers are kept, have them return
  `path:line` pointers only, never row prose (booking analyst change 3: "pointers, not conclusions").

### 2. The diagnosis overstates exploration and understates loss of facts already read

- **Two counts disagree.** `DIAGNOSIS.md` says discovery happens in testing because "28 of the 29 round leads came
  from code no earlier round had touched". That means new *to the rounds*, not unread *by the authoring agents*. The
  harness analyst's own tags for the same 29 leads, built from whether any agent opened the code before the round,
  are: **R 12, U 5, E 7**, S 2, F 1, T 2.
- **What that means.** More than half the round leads were in code someone had already read; the fact was lost or
  misread on the way into the folder. The synthesis adopts the folder analysts' split (A 13, R 6) and never squares
  it with the harness view.
- **The cost of the skew.** It shifts weight onto section A (exploration) and off C2 and C3 (authoring discipline).
  That is the cheaper, more proven lever: service's whole-file reading and service's fix habits held.
- **Alternative.** Reconcile the two tag sets in `DIAGNOSIS.md` before the owner sees it. Then rank C2 and C3 at
  least level with A2.

### 3. M1 and M2 count the same recharge leads twice

- **The overlap.** "8 of 10 recharge round leads" is given as evidence for the surface layer (M1). The same leads
  are "11 of 19 in refused slices" (M2).
- **The open question.** It is unknown whether the planned CSP app and Wiom Hub helpers, had they run, would have
  found the dialog handler and the Hub panel. The recharge analyst notes those helper prompts did not ask for
  handlers. Its one helper that read whole files, though, produced facts that held in every round.
- **Alternative.** Say in the diagnosis that recharge's surface misses are confounded with the refused spawns. Let
  recharge's rerun be the test of F1 and F2 alone, and booking's the test of the inventory. That gives the one rerun
  a cleaner reading (see point 9).

### 4. D2, the fix reviewer, is a fourth verifier of the kind that already failed three times

- **Evidence.** The C-7 / R4-P2-1 error was passed by the checker, the round 1 grader and the round 2 grader. The
  checker had read the refuting code (`InboundEventProcessingServiceImpl` 640–840). Another fresh Opus agent reading
  "the code each changed sentence cites" would read the same one-sided lines.
- **What would have caught it.** B2's handler × state table, and D1's "both sides of the boundary". The round 4
  grader caught it by reading the receiving handler's state gating.
- **What already works.** The orchestrator's own confirmation of each critical before relaying it has a perfect
  record: "None of those fixes failed later."
- **Alternative.** Drop D2. Extend the orchestrator's check 6 (SKILL.md "Your checks") from "one transition or
  claim" to "every changed claim behind a critical or major lead, re-read in code on both sides". Lighter: let the
  lint require a `sources.md` line for each changed claim (booking analyst change 1).
- **Cost.** This saves about 1M tokens and one role.

### 5. Narrower folders were rejected too quickly

- **The proposal's reason.** It defers splitting because "the owner ruled the folder boundaries".
- **Evidence for narrowing:**
  - Service passed, and its own analyst attributes much of that to "luck of the workflow". Its first-draft actions
    file names Wiom Hub twice; booking's names it 22 times, recharge's 25.
  - The harness analyst's convergence argument: each round draws three problems from a surface set that grows with
    scope.
  - The owner's 2026-10-09 rulings *already narrowed* booking (install payout verification goes to earnings;
    post-install questions go to service or recharge). That is evidence the owner is open to it.
- **Counter-evidence.** Netbox-recovery is narrow and still alternated between pass and fail.
- **Alternative.** Before rerunning booking, ask the owner one question. Booking spans three apps, Wiom Hub, booking
  service, TAS, allocation, Quality OS and payments. Should it run as two folders, (a) booking to a confirmed date and
  (b) technician assignment to install complete, sharing the core? Ask it now, not after a failed rerun.

### 6. Conflicts with rules the proposal leaves in place

- **C1 misses RUBRIC.md.** The rubric's attribution rule still lists "failure handling" as out of scope for graders
  (RUBRIC.md, "What the grader does" 2). C1 relaxes the exclusion in TEMPLATE, WRITING-RULES, author and checker,
  but not in the rubric. A grader would then exempt the very failure-screen promise C1 brings into the folder. Add
  RUBRIC.md and `prompts/grader.md` to C1's file list.
- **"Races" are still excluded** in TEMPLATE.md:39 ("Exceptions, abuse, half-done states, failure handling,
  races"). B2's handler × state rule exists to catch those cases. C-4 / C-6 (the first plan's confirmation is
  dropped) is a race, and it was graded major in both folders. Carve races that drop or corrupt a record out of the
  exclusion.
- **A2 and A3 contradict `author.md`.** Its "Find every interface first" says "Put the list in your reply, not in
  the folder". Remove or rewrite that line, or the author will get two orders.
- **G1's wording grades the solver.** "…or the solver's design would create one" judges the solver's design, but
  RUBRIC.md says the grader judges only the folder. Keep G1's hazard list and drop that clause.
- **G6 reads moving targets.** It lets solvers read sibling folders, but in the rerun recharge is being revised
  while booking's solver reads it. Freeze sibling folders at a named commit for each round, and record it.

### 7. Cost and growth: too many one-lead rules

- **What the proposal adds.** Two roles (A2, D2), one script (A1), three lint checks (A3, C4, C5) and about ten
  prompt rules (B1–B4, C1, C3, D1, F2, G5, G7). It removes two items (E2, G8).
- **Rows that each rest on a single lead:** B3 (R2-P2-1), B4 (CK-1), C4 (C-7), C5 (XF S4).
- **Merge** B3 into B2: an outcome's sub-statuses are part of its state space.
- **Merge** B4 into `checker.md` item 7, which already asks whether a Critical is missing. Add "follow it to the
  records it touches".
- **Fold** C5 into the terminology file's existing check, as a checklist line rather than a new lint pass.
- **Keep** C4. It is cheap and mechanical.
- **Budget.** The rerun budget gives surface readers 3–4M tokens, as much as both revise authors. Point 1's
  alternative recovers most of that.
- **Missing rows.** The proposal has no "remove" rows for the netbox-era lesson it supersedes ("The author lists
  every interface before writing the actions file", SKILL.md Lessons). That lesson already existed and was not
  followed; say why the new form will be.

### 8. Cheaper models for the mechanical parts were never considered

- **The evidence.** Every new role is Opus. The harness analyst found Sonnet problem authors "followed their brief
  well"; the defects came from the brief.
- **Candidates:**
  - **The inventory rows.** Each row is filling in where a candidate is reached, its buttons, handlers, label keys
    and polling end. It needs whole-file reading, not design judgement. Use Sonnet `general-purpose` with a strict
    row format. Leave "design-level or not" to the Opus author.
  - **The fix reviewer**, if it is kept despite point 4: it compares a diff against cited lines.
- **The risk.** A cheaper reader may miss a presenter's meaning, as the scouts' framing did. Mitigate with A3's
  closure and E1's audit by the Opus checker.

### 9. The rerun will not show whether the changes worked

- **The design.** One revise plus one round, with three problems per folder.
- **One round is noise.** Netbox alternated fail, pass, fail, pass under one rule. One round on two folders cannot
  separate the new skill from a lucky draw. G4 itself requires two passing rounds.
- **The regression problem tests the old process.** Recharge r3 P3 and booking r4 P2 had their leads fixed by the
  2026-10-08 fix passes, which the revise starts from. Re-asking them tests those old fixes, not D1, D2 or B2.
- **Too many variables change at once.** The inventory, the wiring rules, fresh authors, the owner's scope rulings,
  G1 and G2 (fewer criticals and majors), G3 and G6 (more exemptions) all change together. A pass would not say which
  change earned it, or whether the rubric relaxation alone did.
- **Fairer, within the owner's one-round ruling:**
  1. **Grade the round under both rubrics**, old and new, and report both verdicts. Then the rubric's share of any
     change is visible.
  2. **Tag every new lead** by whether its file was in the inventory and how it was marked: absent, "not
     design-level", or an action row. That directly tests A1–A3. A lead from an absent file means the script is
     incomplete. A lead from a covered row means authoring or understanding failed.
  3. **Score the revise against a known answer key before the round.** Use the 57 known leads plus a held-out set
     drawn from the old rounds' problems. Re-ask 3 to 6 of the 30 old problems whose leads were *not* fixed in the
     revise's input, if any remain, or the cross-folder leads. This is cheap and needs no sampling luck.
  4. **Name a control.** Run A1 (script only, no readers) on service, the folder that passed. Count the design-level
     rows its folder lacks. Many rows means the earlier pass was luck or the inventory is over-inclusive; either is
     worth knowing before booking and recharge spend 12–15M.
  5. **Add F3 to the rerun.** The proposal moves the cross-folder check before round 1, but the rerun steps 1–5 omit
     it. Its seam leads (booking had 3 cross-folder majors, recharge 2) will otherwise surface in the round again.

## Verdict

| Row | Keep / change / drop | Why |
|---|---|---|
| A1 script | **Keep** | Cheap, mechanical, directly answers "nobody listed the surfaces" |
| A2 surface readers | **Change** | The author fills rows from A1's list, or readers return pointers only, on Sonnet (points 1, 8) |
| A3 closed inventory + lint | **Keep** | Fix the clash with `author.md`'s "list in your reply" |
| A4 scout hands leads | Keep | |
| B1 wiring | Keep | Best-evidenced understanding rule (4 of service's 5 U leads) |
| B2 state space | Keep | Absorbs B3; also the real fix for the C-7 chain |
| B3 sub-statuses | **Merge into B2** | One lead |
| B4 follow defects | **Merge into checker item 7** | One lead |
| C1 exclusions | **Change** | Add RUBRIC.md, grader.md, and carve record-dropping races out of TEMPLATE:39 |
| C2 helpers | Keep, **rank higher** | R and A leads are the largest share once the harness tags are reconciled (point 2) |
| C3 least-sure list | Keep | 4 of 8 booking majors predicted |
| C4 one home for values | Keep | Cheap |
| C5 ruled-term lint | **Change** to a checklist line | One lead |
| D1 a lead is a lead | Keep | |
| D2 fix reviewer | **Drop** | Replace with the orchestrator re-reading both sides of each critical or major change (point 4) |
| D3 fresh vs resumed | **Change** | Drop the 600k threshold. Booking's first unread fix came at about 500k, and service was clean at 733k. Key on the pass's kind (sweep or revise means fresh), not on size |
| E1, E3 | Keep | |
| E2 drop claim-list helpers | Keep | Or point them at A1's rows instead of the folder's claims, if the checker's budget is tight |
| F1, F2, F4 | Keep | |
| F3 cross-folder before round 1 | Keep, **and add it to the rerun** | |
| G1 critical = hazard | **Change** | Drop "or the solver's design would create one" |
| G2, G3, G5, G7, G8 | Keep | |
| G4 regression + two passes | Keep the rule | Don't use it as the rerun's measure (point 9) |
| G6 sibling folders | Keep | Freeze siblings at a named commit per round |
| "Considered and not proposed": splitting booking | **Reopen** | Ask the owner now (point 5) |
