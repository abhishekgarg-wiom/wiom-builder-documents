---
name: csp-os-review
description: Judge a proposed solution, PRD or solution note against the Wiom CSP OS principles and OS files, and write a readable CSP OS review with a verdict per part. Use when CSP OS Review is started with os-review (workflow steps 6 and 7), or when a person or agent asks for an OS check of a solution. Trigger on: csp-os-review, os-review, OS review, OS check, governance check, CSP OS compliance.
---

# CSP OS review

Follow `AGENTS.md` for sources, unsettled text, workflow rules and the finish line. This file adds how to run the review.

## 1. Understand the solution

Read it all. Write down in a few lines what it changes, for whom, and why. Note whether it is new, an addition, a change, a removal or a fix.

For a fix, note which way it moves:
- It makes the system follow the OS. Usually fine.
- It makes current behaviour official, or works around an OS rule. Treat it as a change to the rules and review it fully.

## 2. Break it into parts

List each distinct thing the solution does, one line each, small enough for one verdict. Look beyond the headline. Problems often hide in:

- a new status, flag, field, list or spreadsheet;
- a manual action: "mark as", override, exception, bulk edit, approval step;
- fallbacks, retries, repairs and edge cases;
- what a CSP or customer is shown or told;
- who decides something, and when.

If the solution is a short note, the parts may be few. That is fine. If it is too vague to judge, say what is missing.

## 3. Find the owners

For each part, name the entities and states it touches, the facts it reads, holds or decides, and the OS that owns each. Use each OS's Objective and Scope & Boundary. Then look one step further: which other OSes rely on what this part changes.

## 4. Run the five checks

Run every check on every part. Read the clauses you rely on; do not judge from headings.

**C1. Objectives and principles**
- Does the part serve, or at least not work against, the objective of each OS it touches?
- Run the four gate tests from the principles file in order: the customer as volume grows, the customer across CSPs, taking part, and standing. All four must pass. A failed test means redesign, not a trade-off.
- Does the part break any of the eleven primitives or ten constraints? Watch for: CSPs selling or steering demand, CSPs choosing connections, CSPs quoting or defending a price, moving risk onto a CSP for something they do not control, ranking or grading CSPs, consequences from a single event, discretion or exceptions at run time, appeals or bargaining, showing a CSP what they should not see.
- Does it reopen a settled question? If so, say which.
- Does it add banned friction: confusion, unclear rules, extra steps, anything that leaves a CSP feeling small or blamed?
- If the part needs someone's judgement at run time to come out fair, report the rule as wrong. That is the finding.

**C2. Entity meaning**
- Does the part change what an entity is, what a state means, or when a state is entered or left?
- Does it treat two distinct things as one? (For example: task done, connection active and access enabled are not the same.)
- Does it show a state to a user when the conditions for that state are not met?
- Showing a state with a different label on a screen is fine. Changing what it means is not.

**C3. One source of truth**
- Does the part create a new place where a fact owned by an OS is decided, stored for decisions, corrected by hand, or worked out a second time?
- Allowed: reading the owner's truth and showing it.
- Not allowed: a separate status that other logic relies on, a manual "correct status" edit, an ops sheet used instead of the system, a second calculation of a governed number, a repair that writes state directly.

**C4. Right domain**
- Does the part sit in the OS whose objective and scope cover that job?
- Warn when one OS starts doing what another's scope says it owns, or what its own "does not" list rules out. (For example: custody logic that decides routing, or quality logic that applies money consequences.)
- Warn when the part fits no OS at all. That is new scope and needs a decision.

**C5. Rules that must not break**
- Does the part break an invariant in any OS it touches? Read the invariant's text.
- Does it add, skip or reverse a state change the OS defines, or add a manual gate where the OS decides automatically?
- Parameter values may change. A new limit or threshold is fine to propose, but name it and say which OS should own it; do not state values yourself.

**The "how vs what" test.** If you swapped the solution's flow for any other flow, would the same states be reached under the same conditions, decided by the same owner, with every invariant and principle still holding? If yes, the part is "how" and is free. If no, it is "what" and needs care.

## 5. Decide verdicts

Give a verdict for each part, then an overall verdict (the most severe one).

| Verdict | Use when | Next step to state |
| --- | --- | --- |
| `PASS` | All five checks hold | None, or a note to keep in mind |
| `PASS WITH CONDITIONS` | Holds if specific changes are made to the solution | Each change, concrete enough to check |
| `NEEDS AMENDMENT` | The solution is sound but changes what an OS means, owns or forbids. It can only go ahead by amending the OS | What would need to change in which OS, and who should decide |
| `CONFLICT` | Breaks a principle, primitive or invariant, and no change to the flow fixes it | What it breaks, and a design that would comply if the sources suggest one |
| `CANNOT DETERMINE` | The sources are silent, unsettled or contradict each other, or the solution is too vague | The exact question a person must answer |

Give each finding a confidence:
- **High**: a clause says it plainly.
- **Medium**: you combined clauses to reach it, or it rests only on reasoning sections of the principles file.
- **Low**: you had to interpret, or the sources are silent or unsettled.

Set `**Needs a person:** yes` if any part is `NEEDS AMENDMENT`, `CONFLICT` or `CANNOT DETERMINE`, if any finding is low confidence, if the sources disagree, or if a fix makes current behaviour official. Name the person by role: the owner of the OS involved, the owners of both OSes for a domain question, or the founder for a primitive or principle.

## 6. Write the review

Write it in the format `formats/csp-os-review.md`, then run the finish line in `AGENTS.md` section 9.
