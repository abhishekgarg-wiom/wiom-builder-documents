# Conceptual Design Agent — Wiom Unified Design Builder (C+I) V2.0

**Status:** DRAFT, awaiting Ashish Agrawal's lock · **To run it:** paste [`RUN_PROMPT.md`](RUN_PROMPT.md) to Claude with this folder's path and a problem statement.

This is the **conceptual half** of the Wiom Unified Design Builder, packaged on its own for the people who work out solution concepts. It covers both apps:

- the CSP side (CSP, Admin, Technician; the CSP app and the Technician App);
- the Customer side (the customer app).

It takes a problem statement and ends with one confirmed solution concept, ready to hand to the people running the **Implementation Design Agent** package.

## The flow

```mermaid
flowchart LR
  P([Owner brings a problem]) --> R[Router Agent<br/>diagnosis · side · Gate R]
  R --> C1[C1 Diagnosis<br/>question bank · Gate D]
  C1 --> C2[C2 Persona]
  C2 --> C3[C3 Two concepts, A and B]
  C3 --> PR[Per concept: values check · JTBD proof ·<br/>leading metrics · cold gap scan]
  PR --> CMP[Comparison + critic]
  CMP --> C4[C4 Concept board]
  C4 --> GC{{Gate C<br/>decider confirms one}}
  GC --> C5[C5 Hand-off<br/>SOLUTION_CONCEPT.md + notebook §7]
  C5 --> H([Hand-over to the<br/>Implementation package])
```

**What each concept gets** before the decider sees it:

- **A values check** (wioms-way).
- **A JTBD proof** (`jtbd-proof`): how it does each job, link by link, and the systems-thinking paradigm it works through.
- **Leading metrics** (`leading-metric-proof`): the one number that should move first, and the proof it will move before the impact metric does.
- **A cold gap scan** (`concept-gap-finder`): run by a separate agent, it lists what the concept leaves uncovered, rated critical, major or minor.

The customer builder runs the same steps with its own `customer-` lanes. Its two-concept rules live in `customer-design-builder/01-conceptual-design-agent/skills/customer-conceptual-design-agent/two-concepts.md`.

## What is in this folder

| Folder | What it is |
|---|---|
| `00-router/` | The Router Agent, Dhruv's `wiom-problem-diagnosis` skill and the routing critic |
| `csp-design-builder/` | The CSP builder's shared layer (`00-shared/`) and its Conceptual Design Agent (`01-conceptual-design-agent/`) |
| `customer-design-builder/` | The customer builder's shared layer, its Conceptual Design Agent, and its build records (`_build/`) |
| `MANIFEST.md` | Every file, with its role, and the reference copies with the reason for each |

Each builder's top-level `README.md`, `MANIFEST.md`, `RUN_PROMPT.md` and `CHANGELOG.md` are included unchanged. They describe the whole builder, including the implementation half, which is not in this folder.

**Reference copies.** A few files of the implementation half are copied in, because a conceptual lane reads or cites them. Examples are the language lane for term rulings and the copy contract the copy-audit agent checks against. `MANIFEST.md` lists each one and why. They are never run as a stage here.

**Org context.** The CSP builder reads Wiom's org context from the repo's `context/` folder (`../../../../context/` from `csp-design-builder/`). Use this package from a clone of `wiom-tech/wiom-builder-documents`, where that folder exists. The customer builder carries its own snapshot in `00-shared/rulebook/org-context/`.

## The hand-over

When the decider confirms a concept at Gate C, C5 writes the hand-off and stops. It does not start the Implementation Design Agent, which lives in the other package. Pass the **run directory** to the implementation team: `design-runs/<problem-slug>/` in your working repo. It holds what their entry check (I0) needs:

- `MISSION_NOTEBOOK.md`, with these gate-log lines:
  - `CONCEPT CONFIRMED v<n> by <name>`, with the decider's words;
  - `HANDED OFF to [customer-]implementation-design-agent … — PAUSED: hand-over to the Implementation Design Agent package`;
  - and §7 Concept hand-off, complete.
- The frozen files §7 lists:
  - `DIAGNOSIS.md`, `SOLUTION_CONCEPT.md`, `PERSONA_BRIEF.md`;
  - `STAGE0_CRITIQUE.md`, `CONCEPT_VALUES_CHECK.md`, `CONCEPT_BOARD.html`;
  - the pair it came from, with each concept's proof, leading metrics and gap report.
- `ROUTING.md`, which names the side.

**Coming back.** If a design lane later finds the concept wrong, the implementation team records `RETURNED to [customer-]conceptual-design-agent` and sends the run directory back. Resume it here with the builder's conceptual procedure at its amendment entry (§4 of `conceptual-design-agent/SKILL.md`, or of `customer-conceptual-design-agent/SKILL.md`). The decider re-confirms, and you hand over again.

## Keeping it current

This folder is **generated**. Do not edit it here. Its source is `Wiom Unified Design Builder (C+I) V2.0/` in `wiom-tech/wiom-builder-documents`: `00-router/`, `csp-design-builder/` and `customer-design-builder/`. Change the source, then run `python3 00-router/split-packages.py --build` there. Without `--build`, the script only checks that this package still matches its source.
