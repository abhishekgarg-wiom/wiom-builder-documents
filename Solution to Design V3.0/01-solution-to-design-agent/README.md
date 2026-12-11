# 01 · Solution to Design Agent: agent card

Status: **v2.0 DRAFT, awaiting Ashish Agrawal's lock** (written 2026-11-23; lanes copied in the same day; base-commit rule the same day; pass-E and happy-flow speed-ups 2026-11-25; the storyboard at Gate W·V 2026-11-26; the agent owns the solution within its mandate 2026-11-30; shipped screens from the screenshot repos 2026-12-01). Paths are relative to the root of `Solution to Design V3.0/`.

## What it is

A procedure skill, `skills/solution-to-design-agent/SKILL.md`: the session that loads it **is** the agent. From a PRD whose solution is decided, it runs S0 to X1: it reads the PRD into a trace, maps what the app does today, has the solution workflow written and its happy flows drawn as a storyboard, reviewed and locked together on one page (Gate W·V), then runs the copied Implementation Design Agent's lanes twice, once for the happy flows (pass F, Gate F, held on a drawn screen canvas with no build) and once for every corner case (pass E, Gate E), where it builds the app once and makes the prototype from the APK, and ends with the engineering handoff. It owns the solution within its mandate (the PRD, the locked workflow and storyboard, the rulings): it chooses how the lanes run and reconciles and repairs their outputs on the record, and asks the gate holders for anything that would change the mandate. It never writes a Hindi string, an independent lane's verdict or a gate answer.

## When it starts, and when it does not

It starts from a PRD with app-facing stories. A problem without a decided solution goes to the problem-first builder (Wiom Unified Design Builder (C+I) V2.0) instead; a PRD with no app surface stops at S0. Its procedure's §1 has the table.

## Stages and gates at a glance

In plain words, with what each code means: `HOW_IT_WORKS.md` at the folder's root. People only ever see those names.

S0 intake · S1 PRD trace · S1b PRD critique · S2 today in the app (code truth, and the shipped screens from the screenshot repos, nothing built) · S3 who · S4 solution workflow · S4b critique · S4c page · S4d storyboard, beside the critique · S4e storyboard page · S4f Review 1 working prototype · **Gate W·V** · F1–F5 happy-flow design, from the locked storyboard · **Gate L·F** · F7 copy · F9 review canvas (no build, the 2026-12-10 update) · F10 values on the canvas · **Gate F** · E0 corner-case scan · E1–E5 whole-solution design · E6 frames · **Gate L·E** · E7 copy · E8 the one build, happy flows and corner cases with scenarios · E9 prototype, the first capture, while E11 QA and E12 coverage pre-check the build · E10 values · E11, E12 confirm on the prototype · **Gate E** · X1 handoff.

## Files in this section

| Path | Role |
|---|---|
| `skills/solution-to-design-agent/SKILL.md` | The procedure: the agent itself (the core: lanes, launching, files, stages, hard rules) |
| `READING_MAP.json` | What each role (the operator, each stretch, each helper) reads at the start, with a size budget; `checks/s2dcheck.py budget` checks it |
| `agents/stretch-runner.md` | Runs the work between two human stops, so the operator's own reading stays small |
| `skills/solution-to-design-agent/reference/` | Rarely needed parts of the procedure (lane map, run files, two apps, PRD changes, the base commit, small changes after a gate, the HOLD path), read only when needed |
| `formats/talking-card.md` | The short card of how to talk to people; the full rulebook is opened at reviews |
| `skills/solution-to-design-agent/phases/` | One file per phase (1 understand and Review 1, 2 main journeys, 3 what can go wrong, 4 hand over and learn), plus `reused-lanes.md` (aliases and overrides); a session loads only the phase it is in |
| `skills/solution-notebook/SKILL.md` | The notebook format: sections, gate-log lines, flag prefixes (the starter is `starter-template.md` beside it) |
| `skills/solution-workflow-board/` | S4c: the workflow page (`SKILL.md`, `template.html`) |
| `skills/solution-storyboard/` | S4e, Gate W·V: the storyboard page (`SKILL.md`; `kit/` with `storyboard.html`, `build_storyboard.py`, `PARTS.md`) |
| `skills/review-canvas/` | F9, Review 2: every screen redrawn from the screenshot repo on a Design canvas, one case per board, labelled arrows, new or changed parts framed orange (`SKILL.md`; `kit/` with `parts.py`, `board.py`, `build.py`, `flatten.py`, `render_png.sh`; `example/`) |
| `skills/flow-prototype/SKILL.md` | E9: the prototype made from the APK, with the copied apk-handoff kit |
| `skills/working-prototype/` | The one prototype format (S1c, S4f, Review 3, X1's page for everyone): the kit, `build.py`, an example data set |
| `agents/prd-reader-agent.md` | S1: `PRD_TRACE.md` |
| `agents/solution-critic-agent.md` | S1b, S4b, E12: PRD, WORKFLOW and COVERAGE modes |
| `agents/solution-workflow-agent.md` | S4: `SOLUTION_WORKFLOW.md` |
| `agents/storyboard-agent.md` | S1c: `first_idea.json`; S4d: `storyboard.json`, and each change round at Gate W·V |
| `agents/review-prototype-agent.md` | S4f: `REVIEW1_PROTOTYPE.html` + `.md`, the Review 1 working prototype (every flow and known corner case, every channel) |
| `agents/corner-case-agent.md` | E0: `CORNER_CASES.md`, cold |
| `agents/learning-agent.md` | X2: `LEARNINGS.md`, the ledger, proposals; cold |
| `learning/LEDGER.md`, `learning/proposals/` | The learning book across runs, and the proposals waiting for the procedure owner |
| `formats/` | The five file formats: trace, workflow, storyboard, corner cases, coverage |
| `checks/s2dcheck.py` | `ids`, `trace`, `workflow`, `storyboard`, `corners`, `coverage`, `paths`, `context`, `amends`, `baseline`; tests in `checks/test_s2dcheck.py` on the synthetic fixture in `checks/fixtures/` |
| `checks/ds_index.py` | Writes a run's `DS_INDEX.md` (the copied design system's table of contents, for F3/E3); tests in `checks/test_ds_index.py` |
| `checks/sync_lanes.py` | Copies the lanes and the org context in (`--build`) or verifies them; writes `VENDORED.md` |

## What it runs from the copied builders

The reused lanes are copies inside this folder: `csp-design-builder/` and `customer-design-builder/` (procedure §3, `MANIFEST.md` §2–§3, `VENDORED.md`). It reads their two Implementation Design Agent procedures (the I-procedures) as reference for the rules it points to (the copy gate, the customer checkpoints, the build and handoff contracts), and never runs them as the operator. The org context they read is the copy in `context/`.

## What it returns, and to whom

- To the **builder**: at each gate, one question; at the end, three linked pages (the prototype for everyone, the review canvas, the built app page), `handoff.md` on the ticket, the APK and the open flags.
- To the **PRD owner**: `PRD-` questions, never designs.
- To this folder's maintainer: notebook §10, what the run taught, as proposals.
