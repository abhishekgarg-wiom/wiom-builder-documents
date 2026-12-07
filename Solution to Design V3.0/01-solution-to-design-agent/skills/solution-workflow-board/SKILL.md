---
name: solution-workflow-board
description: S4c of the Solution to Design Agent - renders SOLUTION_WORKFLOW.md and its critique as one self-contained page (SOLUTION_WORKFLOW.html) for the builder, designers and PMs to read and rule on at Gate W·V. It opens with the plain-words Review brief (workflow §0: problem, objective, customer, jobs, today's and the new journey with screens, how it helps, decisions, risks, links) and folds the technical part away - the states the user meets, each happy flow as steps and a flowchart, the screens new and changed, the corner cases known so far, the design decisions with their options and recommendation, the questions for the PRD owner, the trace map and the critic's verdict. Applied in-flow by the operator; a view, never a source. Use at S4c, and again before any Gate W·V turn in which the workflow's version differs from the page's.
---

# Solution workflow board: S4c, show the workflow

Status: **v1.0 DRAFT, awaiting Ashish Agrawal's lock** (written 2026-11-23). Flags: `WB-`. Paths are relative to the root of `Solution to Design V3.0/`.

This skill puts you in the workflow-board lane: render the workflow so the builder, designers and PMs can read it on a laptop or a phone. The page opens with the Review brief, the decision-ready part; every technical section sits in one folded "Details for the team", closed by default. From v1.4 the builder decides on the storyboard page (solution-storyboard, Gate W·V), which links here for the workflow in full: the trace map, the critic's findings, out of scope and the build notes. The page is a **view**: the files stay the source, and the builder confirms the file's version, never the page.

## 1. When it runs

- **S4c**, once `SOLUTION_WORKFLOW.md` passes `s2dcheck.py workflow` and `WORKFLOW_CRITIQUE.md` exists for that version.
- **Before every Gate W·V turn** in which the workflow's `v<n>.r<k>` differs from the page's stamp. A page whose stamp does not match is stale (`WB-STALE`) and is never shown as current.
- **Once at WORKFLOW CONFIRMED**, to stamp it confirmed.

## 2. Inputs and output

| Input | Sections used |
|---|---|
| `SOLUTION_WORKFLOW.md` | header, §0 Review brief (and each image it links), §1–§10, §F |
| `WORKFLOW_CRITIQUE.md` | header, verdict, findings |
| `PRD_TRACE.md` | header line (counts) |
| `MISSION_NOTEBOOK.md` | the builder's name, any `RULING DD-` lines already recorded |
| `<app>/baseline/` | the capture of each shipped screen a flow extends (thumbnail beside its §5 row), on both sides: a screenshot from the app's screenshot repo; a row whose baseline section is `CODE ONLY` shows its code-truth finding instead |

Build the page with `python3 01-solution-to-design-agent/skills/solution-workflow-board/build_board.py design-runs/<slug>` (`--out <path>` for a trial copy); it fills `template.html` from the files above and runs the §5 self-check. Never write a one-off generator: if the builder fails or misses something, fix `build_board.py` and its test (`checks/test_build_board.py`), then rebuild. Template: `01-solution-to-design-agent/skills/solution-workflow-board/template.html`. Output: `design-runs/<slug>/SOLUTION_WORKFLOW.html`, the only file this lane writes, published as an Artifact. Load the Artifact tool's design guidance before the first publish, and keep the same URL for every later version.

## 3. Page sections, in this order

| # | Section | Source |
|---|---|---|
| 0 | Header stamp: slug, workflow status and version, PRD of record, apps, builder, generated-at | workflow header; the clock |
| B | Review brief: the Gate W·V question, the opening paragraph, then its ten parts in order; images as phone-sized screens (embedded); each "**n. …?**" decision as a card with the suggested option marked and its why; a missing part shows "Not written yet" | §0, verbatim |
| | **Details for the team** (folded, closed by default): sections 1 and 3–13 below | |
| 1 | At a glance: the number of happy flows, screens new and changed, open `DD-` items, open `PRD-` questions, the critic's verdict | derived: counts from §3, §5, §6, §7; verdict from the critique |
| 3 | Who acts | §1 table |
| 4 | What the user can be in | §2 mermaid, verbatim, and its table |
| 5 | Happy flows | each `HF-` block: its table, steps, and flowchart, verbatim |
| 6 | Screens and surfaces | §5 table, with the baseline thumbnail for each "extends" row |
| 7 | Decisions for you | each `DD-` block as a card: question, why open, options, recommendation, ruling state |
| 8 | Corner cases known now | §4 table, grouped by class; a line saying the full scan comes after Gate F |
| 9 | Questions for the PRD owner | §7 table |
| 9a | Flags for you | the §F flags whose owner is the builder (`SW-SHIPPED-CONFLICT`, `SW-NO-ENTRY`, `SW-CROSS-APP`), each with its line |
| 10 | Out of scope | §9 table |
| 11 | Trace map | §8 table, collapsed by default, with a filter for `OUT` rows |
| 12 | The critic's check | the critique's verdict and findings |
| 13 | Build notes | §10, for reference |

## 4. Rules

- **Plain labels.** The page's own fixed labels, headings and the section-1 question use the plain names and words of `HOW_IT_WORKS.md` and `talking-to-people.md` (e.g. "Review 1 · Agree the solution", "main journeys", "choices for you"). The quoted content is unchanged.
- **Quote, never restate.** Every block carries `data-src="<file> <§>"`. Your own words are limited to fixed labels, headings and the counts of section 1.
- **Mermaid verbatim.** Copy each mermaid block from the workflow unchanged, in a `pre.mermaid` with `data-from`. A block that does not render is shown as its source text, and raises `WB-MERMAID <HF id>` for the workflow agent.
- **A missing input** replaces its block's content with "Not written yet: `<file> <§>`" and raises `WB-MISSING-INPUT`. Never fill a gap from memory or the conversation.
- **No design beyond the file.** The page draws no screen. The baseline thumbnails are captures of what ships today, labelled as such.
- **One self-contained file.** Every image the md links (brief screens, baseline thumbnails) is embedded as a data URI; a missing image raises `WB-MISSING-IMAGE` and is a self-check miss. A brief decision that is not decision-ready raises `WB-ASK`.
- **Readable on a phone.** The template's layout holds at 360 px: tables scroll inside their own box, never the page.

## 5. Self-check before publishing

`build_board.py` runs these checks on the page it writes: it reads the page back with an HTML parser and compares every table row and cell, flow step, decision option, mermaid block and builder flag with the files, and every app-facing `PRD_TRACE.md` row with the trace map. Each miss is printed as `MISS:`, and it exits 1. Publish only on `self-check: PASS`.


1. No `{{` placeholder is left in the page.
2. The stamp's version equals the workflow's header.
3. Every `HF-`, `DD-`, `CC-` and `PRD-` ID in the workflow, and every builder-owned `SW-` flag, appears on the page; count them.
4. The page opens with the Review brief and its Gate W·V question; every brief part, decision card (options, suggested letter) and image in §0 is on the page; the technical sections sit inside the closed "Details for the team".
