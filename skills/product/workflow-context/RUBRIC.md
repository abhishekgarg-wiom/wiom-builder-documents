# Test rubric: can a solving agent design a solution from this folder?

We test a folder the way an agent will use it: to choose the **conceptual design** of a solution to a problem. The
folder must carry **Q1, Q2, Q4 and Q10** (worded in `context/04-workflow-context/USING-WORKFLOW-CONTEXT.md`, their
one home); the agent answers its other questions from other sources. Each round has three problems. This file is
the one home of the lead severities and the pass and stop rules.

## Roles

| Role | Model | Sees | Does |
|---|---|---|---|
| **Problem author** | Sonnet | The workflow's inventory profile, the global and solution context. **Never the folder.** | Writes the round's new problem statements in the voice of whoever would raise them: what they see and one worry, never how the system works inside, and no solution. The profile may describe specs rather than code, so it is a lead for topics, not a source of facts. Rotates the mix across rounds. |
| **Solver** | Opus | `USING-WORKFLOW-CONTEXT.md`, the folder (not `_maintainer/`), sibling folders across the core's hand-offs (frozen at a commit for the round), the global files the guide names per question (for Q3, also the one OS file that owns the record), the interdependence context if it exists. **No code, no data.** | For each problem: answers all ten questions (Q1, Q2, Q4, Q10 from the folder; the rest from their named sources), proposes options and a recommendation, and lists every fact about current behaviour it relied on, with file and section. |
| **Grader** | Opus | The code snapshots, the folder, the sibling folders the solver could read, the solver's answers | Judges only what the **folder** contributed to Q1, Q2, Q4 and Q10. Reports leads, never fixes. |

## What the grader does

1. **Check** every fact the solver took from the folder (text, tables, diagrams, action and lifecycle rows) against code.
2. **Attribute** each fault:
   - **folder fault:** the folder stated it wrongly, or left out a fact that code shows and that changes the
     design;
   - **solver fault:** the folder was right and the solver misread it (doesn't count);
   - **not a gap:** the folder correctly marks it `UNKNOWN`. An inference ("most likely") against an UNKNOWN is not a
     lead; only code that proves the contrary is;
   - **sibling folder:** the fact belongs to another workflow named in the core's hand-offs table and that folder
     holds it (doesn't count; if this folder's hand-off row is missing or wrong, that is a minor lead);
   - **out of scope:** what `TEMPLATE.md`'s "What goes in" leaves out (mind its three exceptions, which are in
     scope), including production configuration (rule (4)): what an environment sets, or whether a timer runs in
     production, is never a lead.

   Before calling something missing, search the folder for it and say what you searched.
3. **Severity** for each folder fault:

   | Severity | Meaning |
   |---|---|
   | critical | The folder hides or misstates a **design hazard**: a trust or permission gap, money paid wrongly or twice, or a corrupted record |
   | major | A fact that changes the design was missing or wrong, including a wrong fact the solver built on. **State the counterfactual:** "with the fact, the recommendation would be …". If it would be the same option (only cheaper, or partly built already), the lead is minor, marked "precedent missed". |
   | minor | Detail that changes no design, or a slip the design survives |

## What the grader reports

Per problem, a **facts-checked table**: each fact the solver relied on, marked Right, Partly or False, with the code
location and the folder line that led to it. Then, for each folder fault, a **lead**:

`question | file | section (or diagram) | what the folder says or lacks | what the code shows | code location (both
sides of a boundary) | what you searched | severity | the counterfactual: what the recommendation would be with the
fact`

No replacement text. The author works out every fix from the code.

## Pass

A **round** passes when:
- there are **no critical leads and at most one major lead across the three problems**, and
- `scripts/lint-folder.sh` reported 0 errors on the folder the round tested.

A **folder** is PASSED after **two passing rounds in a row**. A single round is a sample.

**After a refresh** (or a sweep whose rulings changed a design fact): one round. A PASSED folder that passes it
stays PASSED. One that fails it is no longer PASSED and needs two passing rounds in a row again.

Fix every lead after the round, pass or not; the fix pass must also leave the lint at 0 errors.

## Regression

From round 2, one or two of the three problems are the previous round's failing problems, re-asked word for word,
so each fix is tested. The rest are new.

## Stop

Stop when the folder is PASSED, or after 4 rounds. If two rounds in a row fail only on interfaces missing from the
interface inventory, stop testing and send the folder back for an inventory pass: the test is finding what
exploration should have. Never claim a pass the last round didn't show. Record in `provenance.md` which rounds were
tested after their fixes.

## Problem mix

Three per round, regression problems included. Across rounds, cover: customer; CSP owner or Admin; Technician;
Wiom Ops; money; reliability ("X keeps happening"); and a problem that crosses into another workflow. The
orchestrator's mix names **actor and situation only**, never a screen, tool or symptom, and nothing it knows of the
folder's weak points: a mix line that names a screen seeds false premises and steers the round into detail. Keep the
list of earlier problems in `<run>/prior-problems.txt` (`SKILL.md` step 7) and give it to the problem author so none
repeats.
