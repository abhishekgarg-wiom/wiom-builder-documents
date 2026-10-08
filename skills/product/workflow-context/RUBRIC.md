# Test rubric: can a solving agent design a solution from this folder?

We test a folder the way an agent will use it: to choose the **conceptual design** of a solution to a problem. The
folder must carry **Q1, Q2, Q4 and Q10** (worded in `context/02-workflow-context/USING-WORKFLOW-CONTEXT.md`, their
one home); the agent answers its other questions from other sources. Each round has three problems. This file is
the one home of the lead severities and the pass and stop rules.

## Roles

| Role | Model | Sees | Does |
|---|---|---|---|
| **Problem author** | Sonnet | The workflow's inventory profile, the global and solution context. **Never the folder.** | Writes three problem statements in the voice of whoever would raise them: what they see and fear, never how the system works inside, and no solution. The profile may describe specs rather than code, so it is a lead for topics, not a source of facts. Rotates the mix across rounds. |
| **Solver** | Opus | `USING-WORKFLOW-CONTEXT.md`, the folder (not `_maintainer/`), the global files the guide maps, the interdependence context if it exists. **No code, no data.** | For each problem: answers all ten questions (Q1, Q2, Q4, Q10 from the folder; the rest from their named sources), proposes options and a recommendation, and lists every fact about current behaviour it relied on, with file and section. |
| **Grader** | Opus | The code snapshots, the folder, the solver's answers | Judges only what the **folder** contributed to Q1, Q2, Q4 and Q10. Reports leads, never fixes. |

## What the grader does

1. **Check** every fact the solver took from the folder (text, tables, diagrams, action and lifecycle rows) against code.
2. **Attribute** each fault:
   - **folder fault:** the folder stated it wrongly, or left out a fact that code shows and that changes the
     design;
   - **solver fault:** the folder was right and the solver misread it (doesn't count);
   - **not a gap:** the folder correctly marks it `UNKNOWN`;
   - **out of scope:** the fact belongs to implementation (exceptions, failure handling, effort, field-level
     detail) or to another workflow named in the core's hand-offs table (doesn't count).

   Before calling something missing, search the folder for it and say what you searched.
3. **Severity** for each folder fault:

   | Severity | Meaning |
   |---|---|
   | critical | The folder misled the design on a fact that matters, or left out a design hazard (a trust or permission gap, money paid wrongly or twice, a corrupted record) |
   | major | A fact that changes the design was missing or wrong |
   | minor | Detail that changes no design, or a slip the design survives |

4. **Score** Q1, Q2, Q4 and Q10 from 0–3 for what the folder enabled. This is diagnostic and doesn't decide the
   pass:

   | Score | Meaning |
   |---|---|
   | 3 | Everything needed, right |
   | 2 | Small gaps |
   | 1 | A design fact missing or wrong |
   | 0 | Misled |

## What the grader reports

For each folder fault, a **lead**:

`question | file | section (or diagram) | what the folder says or lacks | what the code shows | code location | what
you searched | severity | why it does or doesn't change the design`

No replacement text. The author works out every fix from the code.

## Pass

A round passes when:
- there are **no critical leads and at most one major lead across the three problems**, and
- `scripts/lint-folder.sh` reported 0 errors on the folder the round tested.

Fix every lead after the round, pass or not; the fix pass must also leave the lint at 0 errors.

## Stop

Stop after a pass, after 4 rounds, or when two rounds in a row each have no fewer major leads than the round
before them. Never claim a pass the last round
didn't show. Record in `provenance.md` which rounds were tested after their fixes.

## Problem mix

Three per round. Across rounds, cover: customer; CSP owner or Admin; Technician; Wiom Ops; money; reliability ("X
keeps happening"); and a problem that crosses into another workflow. Keep the list of earlier problems in scratch and
give it to the problem author so none repeats.
