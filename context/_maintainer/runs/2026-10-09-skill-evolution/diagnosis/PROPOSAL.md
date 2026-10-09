# Proposal: how the workflow-context skill should change

Status: for the owner's approval · 2026-10-09 · Revised after the challenge (`CHALLENGE.md`); what changed is listed at
the end. Built on `DIAGNOSIS.md` (M1–M7 refer to its mechanisms). Each change names its axis: an assumption
revised, a rule made clearer, an instruction removed, an instruction added, a role or agent changed, or the test
changed.

## The idea, in order of weight

1. **Stop losing facts that were already read.** 65% of leads were in code an agent had read. So: no pasted helper
   replies; the author resolves its own doubts in code; every claim names its live sender and reader; fixes
   re-derive from code on both sides of a boundary.
2. **Make exploration checkable.** Use a closed inventory of every surface an actor meets, seeded by a script, so
   coverage is a list someone can audit, not luck.
3. **Make orchestration safe.** Use an agent budget, and treat a refused helper as a stop.
4. **Make the test measure the folder, not the sample.** Critical means a hazard, major needs a counterfactual, the
   solver may read sibling folders, and the mix line can't steer.

## A. Exploration: a closed surface inventory (M1)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| A1 | **New script `scripts/surfaces.py`.** It lists candidate surfaces that mention the workflow's seed terms or call its endpoints. In each app: screens, sheets, dialogs, navigation routes and label files. In Wiom Hub: menu entries and pages. The snapshot has about 150 CSP app screens and 70 sheets or dialogs, 127 customer app screens and 300 Wiom Hub files. | Role (mechanical) | E leads in all three folders | new script; `SKILL.md` step 3 |
| A2 | **Inventory rows filled by Sonnet surface readers, as pointers.** One reader per interface. Each row records where the surface is reached and which buttons and handlers it has (`path:line`). It also records defaults, label keys and their text, failure and status screens, where polling stops, and which server field or presenter decides what it shows. No verdicts and no "design-level" judgement. Rows go to `_maintainer/surfaces/<interface>.md`. **The Opus author opens the lines behind every row it turns into a folder claim**, and decides design-level or not. *Alternative for the owner: the author fills the rows itself, which keeps "the author reads code directly" but adds to its load.* | Role (new, cheap model); clearer | Booking: nobody owned presenters, label files or experiment assignment. Service: the failure screen was never opened. Netbox lesson: a separate evidence base of *conclusions* caused defects, so these rows are pointers, not conclusions. | new `prompts/surface-reader.md`; `SKILL.md`; `TEMPLATE.md` |
| A3 | **The inventory is closed.** Every row ends as an action row in `01-actions.md`, or as "not design-level: <reason>". The lint checks this. This replaces `author.md`'s "put the interface list in your reply". The netbox-era lesson "list every interface first" wasn't followed because it lived in a reply; this is a file the lint and the checker read. | Added; removed (the reply-only list) | Booking: Refund Requests was named, described, then given one line | `scripts/lint-folder.sh`, `TEMPLATE.md`, `prompts/author.md` |
| A4 | **The scout hands over leads, not coverage.** The script replaces the scout's interface list. The scout's conclusions (reachability, "X causes Y", arithmetic) are marked unverified, and the author re-derives them. | Assumption revised | Booking's legacy main path; service's "hand-off exhaustion → platform" | `SKILL.md` step 2 |

## B. Understanding: trace the wiring (M3)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| B1 | **Wiring rule.** Every trigger, guard, transition and field the folder relies on names its live sender or caller, and the reader that acts on it. A guard counts only on a live path, and a field only if its reader uses it. A dormant path gets one line on what switching it on would really do. | Added | 4 of service's 5 U leads; booking's date split; recharge's `netAmount` | `prompts/author.md`, `prompts/checker.md`, `WRITING-RULES.md` |
| B2 | **The full state space for strong claims.** Any "always", "never", "only" or "no screen" claim is checked in every state of the receiving record (a handler × state table in `sources.md`), and for outcomes, every sub-status with what it pays. A negative about what an actor sees lists the inventory rows searched, or is written as UNKNOWN. *(Absorbs the old B3, sub-statuses.)* | Added | Booking R4 critical; recharge's portal-run SUCCESS; one absolute that came back three times; five refuted negatives | `prompts/author.md`, `prompts/author-fix.md`, `WRITING-RULES.md` |

## C. Authoring (M4), the largest lever

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| C2 | **Helpers write pointers into files, sliced by flow, with no nesting.** If the author uses helpers, at most two run at a time. They write `_maintainer/notes/` with `path:line` per fact and no verdicts beyond what the lines show. They are sliced by end-to-end flow, not by repo, and never launch helpers. No reply is pasted whole into the author's context. The author opens the lines behind any claim it writes. | Clearer; role changed | Booking: replies of about 185k characters were compressed and dropped right facts. Service: facts split across replies were never joined; there were five nested helpers. | `prompts/author.md` |
| C3 | **Resolve the "least sure" list in code before replying.** Each doubt is closed with a cited read, or left UNKNOWN naming the file to read. | Added | Booking: the author's doubts predicted 4 of the checker's 8 majors | `prompts/author.md` |
| C1 | **Reconcile the exclusions with the promise check, everywhere.** Wording stays out, except a message saying what the system did or will do. Failure handling stays out, except what each actor is told on failure and who holds the case after. Races stay out, except a race that drops or corrupts a record. | Assumption revised; relaxed | Service's round 2 critical was parked by these rules. The dropped first-plan confirmation (a race) was major in two folders. | `TEMPLATE.md`, `WRITING-RULES.md` rule 9, `RUBRIC.md`, `prompts/author.md`, `prompts/checker.md`, `prompts/grader.md` |
| C4 | **One home for values.** The lint flags a figure stated as fact in one file when another file marks it UNKNOWN or code default. | Added (lint) | Recharge's ₹300 | `scripts/lint-folder.sh` |
| C5 | **Ruled terms.** A checklist line in the terminology file: each owner-ruled term, its one meaning, and the contexts it must not appear in. | Added (small) | Service: "extra internet days" used for compensation | `TERMINOLOGY-TEMPLATE.md` |

## D. Fixing (M5)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| D1 | **A lead is a lead.** Fix prompts never say "settle: X is true". The fixer re-derives each claim from code on both sides of any boundary, greps the folder for every sentence carrying it, and fixes them all. | Clearer | "Settle the UNKNOWN" became booking's round 4 critical; one absolute came back three times | `prompts/author-fix.md`, `SKILL.md` |
| D2 | **The orchestrator re-reads every changed claim behind a critical or major lead, on both sides,** before the next round. This widens check 6 from "one claim". *(Replaces the proposed fix-reviewer role: another fresh verifier would read the same one-sided lines; the orchestrator's confirmations never failed.)* | Clearer | C-7 passed three verifiers; the orchestrator-confirmed fixes all held | `SKILL.md` checks |
| D3 | **Fresh or resumed author, by the kind of pass.** Resume for narrow fix passes; start a fresh author from the files for a sweep or a revise. Sweeps are no longer appended to fix prompts; the inventory does that work before authoring. | Assumption revised | Booking degraded; service didn't. Sweeps took resumed authors 2–4 minutes | `SKILL.md`, `prompts/author-fix.md` |

## E. Checking (M6)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| E1 | **The checker audits the inventory against the code tree.** It looks for surfaces missing from the inventory and rows wrongly marked "not design-level", and lists the app and Wiom Hub files it opened. It applies B1 and B2. Its "is a Critical missing?" item adds: follow each defect to the other records it changes. | Added | All three checkers missed every app lead; service's checker critical (a failed swap corrupts custody) | `prompts/checker.md` |
| E2 | **Remove the checker's claim-list app helpers.** | Removed | They can't find omissions; one dropped a fact | `prompts/checker.md` |

## F. Orchestration (M2)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| F1 | **Agent budget.** Count every running agent, including helpers (the session limit is 20). Keep about 12 or fewer running. The orchestrator launches the surface readers itself. | Added | Recharge: 5 helpers refused | `SKILL.md` |
| F2 | **A refused or failed spawn stops the slice.** The author reports it and reads the slice fully or asks for a relaunch. The orchestrator checks each reply for it. | Added | Recharge: the failure was absorbed silently | `prompts/author.md`, `SKILL.md` |
| F3 | **Cross-folder check before round 1** when folders are built together. | Changed order | Booking's seam leads were found after round 4 | `SKILL.md` |
| F4 | **Correct the lesson** "server behaviour held up" to "state lists held; wiring and surfaces did not". | Clearer | DIAGNOSIS | `SKILL.md` |

## G. The test (M7)

| # | Change | Axis | Evidence | Files |
|---|---|---|---|---|
| G1 | **Critical means a hazard:** the folder hides or misstates a trust or permission gap, money paid wrongly or twice, or a corrupted record. A wrong fact the solver built on is major. | Clearer; relaxed | Graders split six such leads three and three | `RUBRIC.md`, `prompts/grader.md` |
| G2 | **Major needs a counterfactual:** the grader writes what the recommendation would be with the fact. If it's the same option, the lead is minor ("precedent missed"). | Clearer | 4 majors re-grade to minor | `RUBRIC.md`, `prompts/grader.md` |
| G3 | **Honour UNKNOWN** unless code proves the contrary. | Clearer | Service R3 | `RUBRIC.md` |
| G4 | **Regression problems, and PASSED after two passing rounds.** Each round re-asks the previous round's failing problem(s) plus new ones. If failing leads come only from new surfaces for two rounds, the folder goes back for an inventory pass; this replaces "no fall in majors". | Changed | No fix was ever re-tested. Netbox alternated. Recharge stopped on new, real surfaces. | `RUBRIC.md`, `SKILL.md` |
| G5 | **The mix names actor and situation only.** The orchestrator doesn't use its knowledge of the folder's issues. One worry per problem. Any tool named must appear in the global files or the profile. | Clearer; removed (orchestrator-written symptoms) | Two false premises seeded by the mix | `RUBRIC.md`, `prompts/problem-author.md`, `SKILL.md` |
| G6 | **Solvers may read sibling folders** through the hand-off table, frozen at a named commit for the round. They read only the global files the guide names per question. | Changed; relaxed | 2 leads (1 critical) answered in a forbidden sibling | `prompts/solver.md`, `USING-WORKFLOW-CONTEXT.md` |
| G7 | **Graders read both sides of a cross-service claim.** They re-open any helper's claim in code, carry the condition an earlier confirmation was checked under, and name a false premise rather than chase it. | Added | A one-sided grader claim became booking's round 4 critical | `prompts/grader.md` |
| G8 | **Remove the Q1/Q2/Q4/Q10 score table.** Keep the facts-checked table. | Removed | The scores decide nothing | `prompts/grader.md`, `RUBRIC.md` |

## Considered and not proposed

- **Banning helpers outright.** Service's helpers carried most of its facts; the losses were judgement and joining (C2).
- **A fresh author for every pass.** Service contradicts it; D3 decides by the kind of pass.
- **A fixed question bank alone.** It would overfit the fixes; G4 mixes regression and new problems.
- **The Workflow tool.** Still unsuitable for this skill; F1 handles concurrency.
- **A fix-reviewer role.** Replaced by D2 (see the challenge, point 4).
- **Splitting booking-to-install into two folders.** The owner decides (below).

## The rerun (one run per folder, then stop for review)

For booking and recharge, from the 2026-10-08 snapshot, with the owner's scope rulings:
1. `surfaces.py` for both folders. **Control:** the same script on `service-task-to-resolution`, with one Sonnet reader on its CSP app. This counts design-level rows its passing folder lacks, and shows whether service passed on luck or whether the inventory over-includes.
2. Sonnet surface readers, one per interface (about 4 per folder, at most 6 running at once).
3. **A fresh Opus author per folder in the new "revise" mode.** It rebuilds `01-actions.md` from the inventory. It applies B1, B2, C1–C5 across the folder. It applies the scope rulings (install payout handed off at the trigger, refunds by what is refunded, Wiom Hub teams, zero-deposit split). State lists stay unless the code differs.
4. **Checker** (E1, E2), then a fix pass by the same author. The orchestrator re-reads both sides of every changed critical or major claim (D2).
5. **Cross-folder check** (F3) across the four folders, with siblings frozen at a commit, then a short fix pass.
6. **One round of three new problems** (no regression problem: re-asking old problems would test the old fixes, not the new skill).
   - Graded under **both** the old and the new rubric, and both verdicts reported.
   - Every new lead tagged by inventory status: file absent from the inventory, marked "not design-level", or an action row.
   - That shows which change worked and how much of any gain is only the rubric.

Stop after grading. Under G4 one round can't make a folder PASSED; it shows whether the mechanisms are gone.

| | Tokens (estimate) |
|---|---|
| Sonnet surface readers (about 9, including the control) | about 1.5M |
| Two revise authors | 3–4M |
| Two checkers and two fix passes | 2–3M |
| Cross-folder check and fixes | about 1M |
| Two rounds (one grader each, grading twice) | about 2.5M |
| Skill consistency review | about 0.3M |
| **Total** | **about 10–12M** |

## What the challenge changed

- **Weight.** Authoring and understanding discipline now leads (C2, C3, B1, B2, D1): 65% of leads were in code already read.
- **A2** uses Sonnet readers returning pointer rows, not an Opus evidence base. The author verifies each row it uses, and the owner may choose author-filled rows instead.
- **Fix reviewer dropped.** The orchestrator re-reads both sides instead (D2).
- **Merges.** B3 is merged into B2, B4 into the checker (E1), and C5 is now a checklist line.
- **C1** now covers `RUBRIC.md`, `grader.md` and record-dropping races.
- **Other changes.**
  - D3 is keyed on the kind of pass, not on context size.
  - G1 no longer grades the solver.
  - G6 freezes siblings at a commit.
- **The rerun** gains a service control, the cross-folder check, double grading and inventory tagging, and drops the regression problem.
- **Booking split** is put to the owner now.

Rejected from the challenge: making the author fill every inventory row by default. Booking's author already
reached 910k tokens of context, and the loss mechanism was pasted conclusions, which pointer rows in files avoid.
