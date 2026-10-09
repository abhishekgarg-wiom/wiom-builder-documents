# Proposal: how the workflow-context skill should change

Status: for the owner's approval · 2026-10-09 · Built on `DIAGNOSIS.md` (mechanism numbers M1–M7 refer to it).
Each change names the axis it uses: an assumption revised, made clearer, an instruction removed, an instruction
added, a role or agent changed, or the test changed.

## The idea in one paragraph

Move discovery out of testing and into a step that can be checked. Before the author writes, list every surface an
actor meets (a closed inventory, seeded by a script and filled by surface readers who write files, not chat
replies). Then make understanding checkable: every claim names its live sender and live reader. Make fixes
re-derive from code, with a cheap independent review of each fix pass, so tests stop putting errors in. Finally,
fix the test so it measures what it should:
- regression problems as well as new ones;
- a critical that means a hazard;
- solvers that may read sibling folders;
- a mix line that can't steer.

## A. Exploration: a closed surface inventory (M1, M2)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| A1 | **New script `scripts/surfaces.py`** lists candidate surfaces in each app and in Wiom Hub that mention the workflow's seed terms or call its endpoints. In the apps: screens, sheets, dialogs, navigation routes and label files. In Wiom Hub: menu entries and pages. Machine output, no judgement. | Role (mechanical) | E leads in all three folders. Recharge's author found Wiom Hub's ISP Recharge History panel only through a grep that showed an import. | new script, `SKILL.md` step 3 |
| A2 | **New role: surface reader** (Opus, general-purpose, one per interface: customer app; CSP app; Technician app; Wiom Hub plus the server presenters behind screens). The orchestrator launches them, not the author, and they write `_maintainer/surfaces/<interface>.md`. Each candidate gets a row: how it is reached; what it shows and which server field or presenter decides it (colour, badge, chat answer); every button with its handler and the call it makes; defaults and pre-selections; date or amount ranges; every message (label key and text) and whether the server does what it says; failure and status screens; when polling stops; `path:line`. Rows outside the workflow say why. Whole methods are read, never grep-filtered excerpts. | Role (new); clearer | Booking: the app helpers saw the screens, but nobody owned presenters, label files or experiment assignment. Recharge: refused helpers; grep-filtered reads hid a dialog's handler. Service: the failure screen was never opened. | new `prompts/surface-reader.md`; `SKILL.md`; `TEMPLATE.md` (_maintainer) |
| A3 | **The inventory is closed.** Every row ends as an action row in `01-actions.md`, or as "not design-level: <reason>" in the inventory. The lint checks that every inventory row is referenced or marked. | Added | Booking: Refund Requests was named by the scout, described by a helper, given one line by the author, and raised as a major in round 4. | `scripts/lint-folder.sh`, `TEMPLATE.md` |
| A4 | **The scout hands over leads, not coverage.** The scout's interface list is replaced by the script's output. Any conclusion in the scout note (reachability, "X causes Y", arithmetic) is marked unverified, and the author re-derives it. The experiment and remote-config check (S8) stays. | Assumption revised; clearer | Booking's legacy main path (anchored on the server enum); service's "hand-off exhaustion → platform" repeated by the author. | `SKILL.md` step 2 |

## B. Understanding: trace the wiring (M3)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| B1 | **Wiring rule.** Every trigger, guard, transition and field the folder relies on names its **live sender or caller** and the **reader that acts on it**. A guard counts only on a live path. A field counts only if its reader uses it. A dormant path gets one line on what switching it on would really do. | Added | 4 of service's 5 understanding leads; booking's TAS date split; recharge's correction balance (`netAmount` never written). | `prompts/author.md`, `prompts/checker.md`, `WRITING-RULES.md` |
| B2 | **"Always", "never", "only" and "no screen" claims need the full state space.** A handler is checked in every state of the record it receives (a handler × state table in `sources.md`). A negative about what an actor sees lists the surfaces searched (from the inventory), or is written as UNKNOWN. | Added | Booking R4 critical; recharge's absolute that came back three times; five refuted negatives across rounds. | `prompts/author.md`, `prompts/author-fix.md`, `WRITING-RULES.md` |
| B3 | **Outcome sub-statuses.** For every outcome a payout or claim reads (SUCCESS, FAILED…), list each sub-status and what it pays. | Added | The portal run marked SUCCESS that pays for nothing (a server Critical everyone missed). | `prompts/author.md`, `prompts/checker.md` |
| B4 | **Follow each defect to the records it changes.** For each register issue, name the other records it touches. A corrupted record makes it Critical. | Added | Service checker critical: a failed swap corrupts custody. | `prompts/author.md` |

## C. Authoring (M4)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| C1 | **Reconcile the exclusions with the promise check.** Wording stays out, except a message that says what the system did or will do ("escalated", "refunded", "renewed"). Failure handling stays out, except what each actor is told on failure and who holds the case after. | Assumption revised; **relaxed** | Service's round 2 critical was parked by these two rules, and the checker pushed more failure rows out. | `TEMPLATE.md`, `WRITING-RULES.md` rule 9, `prompts/author.md`, `prompts/checker.md` item 8 |
| C2 | **Helpers: pointers and facts into files, sliced by flow, no nesting.** If the author uses helpers at all, they write to `_maintainer/notes/` with `path:line` for every fact and no verdicts beyond what the lines show. They are sliced by end-to-end flow, not by repo, and launch no helpers of their own. The author opens the lines behind any claim it writes. At most three helpers. | Clearer; role changed | Booking: replies of about 185k characters pasted into context, then compressed. Service: facts split across replies never joined; five nested helpers. | `prompts/author.md` |
| C3 | **Resolve the "least sure" list in code before replying.** Each doubt is closed with a cited read, or left UNKNOWN naming the file to read. | Added | Booking: the author's doubts predicted 4 of the checker's 8 majors. | `prompts/author.md` |
| C4 | **One home for values.** The lint flags a figure stated as fact in one file when another file marks it UNKNOWN or code default. The core is written from the steps, and states no fact first. | Added (lint) | Recharge's ₹300 install payout stated in the core. | `scripts/lint-folder.sh` |
| C5 | **Ruled terms are checked.** The folder's terminology file lists each owner-ruled term with its one meaning. The lint flags a ruled term next to a banned context. | Added (small) | Service used "extra internet days" for compensation, against the ruling. | `TERMINOLOGY-TEMPLATE.md`, `scripts/lint-folder.sh` |

## D. Fixing (M5)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| D1 | **A lead is a lead.** Fix prompts never say "settle: X is true". The fixer re-derives each lead's claim from code, reading both sides of any message boundary. It then greps the folder for every sentence carrying that claim and fixes them all. | Clearer | Booking: "settle the UNKNOWN" became the round 4 critical. Recharge: one absolute came back three times; a contradiction was left in step 1. | `prompts/author-fix.md`, `SKILL.md` |
| D2 | **New role: fix reviewer** (Opus, fresh, cheap, about 0.2M tokens) after every author pass. It reads only the pass's diff and, for each changed sentence, the code it cites (both sides of any boundary). It reports wrong or unsupported changes as leads before the next round. | Role (new) | It would have caught booking fix 1's TAS claim and fix 2's Quality OS claim before rounds 1 and 3. | new `prompts/fix-reviewer.md`, `SKILL.md` |
| D3 | **Fresh or resumed author by rule.** Resume the author for narrow fix passes while its context is under about 600k tokens. Start a fresh author from the files for a sweep, for a revise, or past that size. Replace the sweeps appended to fix prompts with the inventory (A2), done before authoring. | Assumption revised | Booking degraded at 790k–910k tokens; service, at 733k, did not. Sweeps took the resumed authors 2–4 minutes. | `SKILL.md`, `prompts/author-fix.md` |

## E. Checking (M6)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| E1 | **The checker audits the inventory against the code tree,** not just the folder's claims. It looks for surfaces missing from the inventory, and for rows marked "not design-level" that are design-level. It lists in its output the app and Wiom Hub files it opened. | Added | All three checkers missed every app lead the rounds found. | `prompts/checker.md` |
| E2 | **Remove the checker's claim-list app helpers.** The Opus checker reads the apps itself, with the inventory. | **Removed** | They verified 25 recharge claims and found no omitted surface. One dropped fact (wallet gating) never reached the leads. | `prompts/checker.md` |
| E3 | **The checker applies B1–B3** (wiring, state space, sub-statuses). | Added | M3 | `prompts/checker.md` |

## F. Orchestration (M2)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| F1 | **Agent budget.** The orchestrator counts every running agent, including helpers (the session limit is 20). It keeps about 12 or fewer running, and launches surface readers itself instead of letting authors fan out. | Added | Recharge: 5 helpers refused. | `SKILL.md` |
| F2 | **A refused or failed spawn stops the slice.** The author reports it, names the slice, and either reads it fully itself or asks the orchestrator to relaunch it. The orchestrator greps each author pass's reply for spawn failures. | Added | Recharge: the failure was absorbed silently. | `prompts/author.md`, `SKILL.md` checks |
| F3 | **Cross-folder check before round 1** when folders are built together. | Changed order | Booking: the seam leads were found only after round 4. | `SKILL.md` |
| F4 | **Correct the lesson** "server behaviour held up" to "state lists held; wiring and surfaces did not". | Clearer | DIAGNOSIS, last section | `SKILL.md` |

## G. The test (M7)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| G1 | **Critical means a hazard:** the folder hides or misstates a trust or permission gap, money paid wrongly or twice, or a corrupted record, or the solver's design would create one. A wrong fact the solver built on is major. | Clearer; relaxed | The graders split six such leads three and three. | `RUBRIC.md`, `prompts/grader.md` |
| G2 | **Major needs a counterfactual.** The grader writes what the recommendation would be with the fact. If the option stays the same (only cheaper, or partly built already), the lead is minor, marked "precedent missed". | Clearer | 4 majors re-grade to minor. | `RUBRIC.md`, `prompts/grader.md` |
| G3 | **Honour UNKNOWN** unless code proves the contrary. An inference is not a lead. | Clearer | Service R3. | `RUBRIC.md` |
| G4 | **Regression problems.** Each round re-asks the previous round's failing problem(s) and adds new ones, so a fix is tested. A folder is PASSED after two consecutive passing rounds. The old "no fall in majors" stop rule is replaced: if failing leads come only from new surfaces for two rounds, the folder goes back for an inventory pass. | Changed | No fix was ever re-tested. Netbox alternated pass and fail. Recharge stopped on rounds that each found four new, real surfaces. | `RUBRIC.md`, `SKILL.md` |
| G5 | **The mix names actor and situation only,** never a screen, tool or symptom. The orchestrator does not use what it knows of the folder's issues. One worry per problem. A tool a problem names must appear in the global files or the profile. | Clearer; **removed** (orchestrator-written symptoms) | Two false premises were seeded by the mix. Drift towards app detail. | `RUBRIC.md`, `prompts/problem-author.md`, `SKILL.md` |
| G6 | **Solvers may read sibling folders** through the hand-off table: the sibling's core and the steps its router names. Solvers read only the global files the guide names for each question. | Changed; **relaxed** | 2 leads (1 critical) were answered in a forbidden sibling folder. Solvers read every global file. | `prompts/solver.md`, `USING-WORKFLOW-CONTEXT.md` |
| G7 | **Graders read both sides of any cross-service claim**, and re-open any helper's claim in code before using it. A fact confirmed in an earlier round carries the condition it was checked under. A false premise is named and not chased. | Added | A one-sided grader claim became booking's round 4 critical; a helper's half-right "30 days" claim was copied. | `prompts/grader.md` |
| G8 | **Remove the Q1/Q2/Q4/Q10 score table** from the grade. Keep the facts-checked table, which worked. | **Removed** | The scores decide nothing and cost each grader a section. | `prompts/grader.md`, `RUBRIC.md` |

## Considered and not proposed

- **Splitting booking-to-install into smaller folders.** The harness analyst notes that a folder this broad converges slowly. The owner ruled the folder boundaries, and the inventory addresses the cause. Raise it again if the rerun still fails on new surfaces.
- **Banning helpers outright.** Service's helpers carried most of its facts. The losses were judgement and joining, which C2 addresses.
- **A fresh author for every fix pass.** Service's evidence contradicts it; D3 makes it a rule by size and kind of pass.
- **A different model for problem authors.** Sonnet followed its brief well; the brief was the problem (G5).
- **A fixed question bank alone.** It would converge but overfit the fixes. G4 mixes regression and new problems.
- **Switching to the Workflow tool.** It remains unsuitable for this skill (it relays the user's message to every agent as outranking the task). The budget rule F1 handles concurrency.

## The rerun under these changes (one run per folder, then stop for review)

Per folder (booking and recharge), using the 2026-10-08 snapshot and the owner's scope rulings:
1. `surfaces.py`, then **surface readers**, about 4 per folder, run 3 or 4 at a time across both folders.
2. **A fresh author in a new "revise" mode.** It rebuilds `01-actions.md` from the inventory. It applies B1–B4 and C1–C5 across the folder: wiring, absolutes, sub-statuses and the exclusions. It applies the scope rulings (install payout hand-off at the trigger, refunds by what is refunded, Wiom Hub teams, zero-deposit split). State lists stay unless the code says otherwise.
3. **Fix reviewer** on the revise diff.
4. **Checker** (E1–E3), then a fix pass by the same author, then the fix reviewer again.
5. **One round:** one regression problem (the previous round's critical problem: recharge r3 P3, booking r4 P2) and two new problems, with the new rubric.

Stop after grading. Under G4 a single round can't make the folder PASSED; it can show whether the round passes and
whether the failure mechanisms are gone.

| | Tokens (estimate) |
|---|---|
| Surface readers (about 8) | 3–4M |
| Two revise authors | 3–4M |
| Fix reviewers (4) | about 1M |
| Two checkers and two fix passes | 2–3M |
| Two rounds | about 2.5M |
| Challenge agent and skill consistency review | about 0.6M |
| **Total** | **about 12–15M**, within the plan's estimate |
