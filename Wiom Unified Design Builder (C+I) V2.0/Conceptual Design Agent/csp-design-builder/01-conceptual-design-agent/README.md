# 01 · Conceptual Design Agent

Status: **v1.0 DRAFT — awaiting Ashish Agrawal's lock** (written 2026-09-28). Paths are relative to the V1.0 folder root.

**What it is.** The first of V1.0's two agents. It takes a problem from the owner's request to a solution concept the decider has confirmed — the solution in words, flows and diagrams, built within Wiom's rules — and then starts the Implementation Design Agent. It is a procedure skill: the session that loads `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md` *is* the agent, because it has to interview the owner and hold gates mid-run.

**When it runs.** First, on every run — a problem, a metric that moved, a complaint or a ready-made fix. Again whenever the Implementation Design Agent returns a run because the diagnosis or concept turned out wrong (the amendment entry, SKILL §4).

**Two concepts, proven and scanned (2026-10-26, DRAFT).** C3 now writes **two genuinely different concepts**, A and B, instead of one. Each gets a **JTBD proof** (`jtbd-proof`: does it do each job, link by link, and through which systems-thinking paradigm — where the failure lives, where the concept enters, which loop it closes) and a **cold gap scan** (`concept-gap-finder`: what it leaves uncovered, highlighted by severity). A comparison sets them side by side; the decider confirms one at Gate C, and only that one is promoted to `SOLUTION_CONCEPT.md` for implementation.

## The guide's stage 4, in V1.0

| Guide | In V1.0 |
|---|---|
| **Needs** — the accepted problem and objective, personas, OS principles, first principles, Meadows leverage points, existing capabilities | confirmed `DIAGNOSIS.md`; `PERSONA_BRIEF.md`; the rulebook via `00-shared/rulebook/README.md`, with the org-context layer loaded by `../../../context/context-index.md`; system-design-lens (its leverage method is `../../../context/01-solution-context/10-Wiom-Systems-Thinking.md`); workflow inventory and code-truth-agent |
| **How to work** — choose the system mechanism; compare concepts through persona needs before screens or final wording | C2 persona before C3; §L compares every direction; two concepts developed in full and compared in `CONCEPT_COMPARISON.md` |
| **Produces** — the chosen concept, its rationale, trade-offs and required behaviour | `SOLUTION_CONCEPT_A.md` and `_B.md` (incl. §L), per concept `JTBD_PROOF_<X>.md`, `LEADING_METRICS_<X>.md`, `CONCEPT_GAPS_<X>.md`, `CONCEPT_VALUES_CHECK_<X>.md`; `CONCEPT_COMPARISON.md`; `CONCEPT_BOARD.html`; after Gate C the promoted `SOLUTION_CONCEPT.md` + `CONCEPT_VALUES_CHECK.md`; notebook §7 hand-off |
| **Checks** — "Does the outcome serve the objective? Does the concept respect all relevant boundaries?" | §L objective and boundary columns; the JTBD proof (does it do the job), the leading metrics (what moves first, and proof it will) and the gap scan (what it misses); critic in CONCEPT mode; the decider at Gate C |

## Stages and gates at a glance

```mermaid
flowchart LR
  C0(["C0 Intake"]) --> C1["C1 Diagnose<br/>problem-diagnosis Phase A"]
  C1 --> GD{{"Gate D<br/>DIAGNOSIS CONFIRMED"}}
  C1 -. MUST refused .-> X(["DIAGNOSIS INCOMPLETE"])
  GD -- corrections --> C1
  GD --> C2["C2 Persona<br/>persona-brief"]
  C2 --> C3["C3 System design<br/>Phase B + §L → Concepts A and B<br/>checks + values, per concept"]
  C3 --> JP["jtbd-proof, per concept<br/>systems paradigm + proof chain"]
  JP --> LM["leading-metric-proof, per concept<br/>what moves first, and why"]
  LM --> GF["concept-gap-finder, per concept, cold<br/>coverage map + ranked gaps"]
  GF -- "gaps close in a new revision<br/>(two rounds at most)" --> C3
  GF --> CMP["CONCEPT_COMPARISON.md"]
  CMP --> CR["diagnosis-critic-agent<br/>CONCEPT mode, on the pair"]
  CR --> C4["C4 Concept board<br/>both concepts side by side"]
  C4 --> GC{{"Gate C<br/>the decider confirms A or B"}}
  GC -- "changes · a merge · neither" --> C3
  GC --> PR["Promote the chosen concept<br/>→ SOLUTION_CONCEPT.md"]
  PR --> C5(["C5 Hand-off"])
  C5 --> I0(["Implementation Design Agent, I0"])
```

Both gates are confirmed only by the decider named at D0.2, in their own words; their conditions live in problem-diagnosis §4.

## Files in this section

| File | What it is for |
|---|---|
| `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md` | the agent's procedure, C0–C5 — load this to start |
| `01-conceptual-design-agent/skills/problem-diagnosis/` | C1 interview and C3 concepts: `SKILL.md`, `question-bank.md` (the only home of the questions), `diagnosis-format.md`, `concept-format.md` (incl. "Two concepts"), `comparison-format.md`, `paircheck.py`, `CHANGELOG.md`, `bankcheck.py`, `source/` template |
| `01-conceptual-design-agent/skills/persona-brief/SKILL.md` | C2 — who the user is, their moment, fears and limits |
| `01-conceptual-design-agent/skills/system-design-lens/SKILL.md` | C3 — concept §L: mechanism, leverage point, persona fit, objective effect, boundary check, reuse |
| `01-conceptual-design-agent/skills/jtbd-proof/` | **New.** C3 — per concept, the proof that it does each JTBD and the systems-thinking paradigm it works through: `SKILL.md`, `proof-format.md`, `proofcheck.py` |
| `01-conceptual-design-agent/skills/leading-metric-proof/` | **New (2026-10-26, second change).** C3 — per concept, one primary leading metric (at most two secondary) and the proof it moves the good way before the impact metric: `SKILL.md`, `metrics-format.md`, `metriccheck.py` |
| `01-conceptual-design-agent/skills/concept-gap-finder/` | **New.** C3 — per concept, a cold, adversarial gap scan with a coverage map and ranked, highlighted gaps: `SKILL.md`, `gaps-format.md`, `gapcheck.py` |
| `01-conceptual-design-agent/skills/concept-board/` | C4 — `SKILL.md` + `template.html`; renders `CONCEPT_BOARD.html` from the concept files, both concepts side by side |
| `01-conceptual-design-agent/agents/diagnosis-critic-agent.md` | independent cold read before Gates D and C |
| `01-conceptual-design-agent/agents/insight-agent.md` | evidence from tickets, VoC and funnels at C1 and C3 |
| `01-conceptual-design-agent/skills/design-decision-architecture/` | **Separate run, not part of C0–C5.** Interviews the owner to a finished Document 2 (the Design Decision Architecture commissioned by locked Document 1): principles, rule classes, prioritisation, expectations, trade-offs, measurement, accountability, plus one worked customer journey. `SKILL.md`, `question-bank.md` (the only home of its questions), `output-format.md`, `references/sources.md`, `source/` (Document 1 and the brief, verbatim), `CHANGELOG.md` |
| `01-conceptual-design-agent/agents/decision-architecture-agent.md` | EVIDENCE (cited proposals from the Rules & Tradeoffs sheet and both builders) and CRITIC (cold read before each Document 2 gate) for design-decision-architecture |

## Shared items it uses (`00-shared/`)

- `00-shared/skills/mission-notebook/SKILL.md` — format of the run's single `MISSION_NOTEBOOK.md`.
- `00-shared/rulebook/` — the Boundary Map (`README.md`), the org-context layer (`org-context/`: company context, governing objective, hard limits, evidence and systems-thinking guides — governed external canon, never edited), personas canon, attention and escalation doctrines.
- `00-shared/skills/wiom-design-ux/` — UX rules, glossary, customer adoption doctrine, workflow inventory and doctrine.
- `00-shared/agents/code-truth-agent.md` — what the code does (C1, C3).
- `00-shared/agents/wioms-way.md` — the concept values verdict (C3).

## What it hands to the Implementation Design Agent

At C5, notebook §7 Concept hand-off, quoted from the confirmed files; frozen `DIAGNOSIS.md`, the promoted `SOLUTION_CONCEPT.md` (the chosen concept, unchanged but for its `Chosen:` line), `STAGE0_CRITIQUE.md`, `STAGE0_EVIDENCE.md` (if any), `PERSONA_BRIEF.md`, `CONCEPT_VALUES_CHECK.md` and `CONCEPT_BOARD.html`, with the pair it came from frozen beside them as record; open flags in notebook §6. Implementation reads exactly the files it read before — one concept — so nothing in `02-implementation-design-agent/` changes. Then it loads `02-implementation-design-agent/skills/implementation-design-agent/SKILL.md` in the same session with the same run dir, unless the decider asked to pause.

## What it never does

No screens, slots, components, tokens, strings, motion, Figma or code; no implementation lane before Gate C; no answering for the owner or confirming for the decider; no designing around a doctrine; no locks. The full list is SKILL §6–§7.

## How to start it

Give Claude the V1.0 folder and the problem, and have it read `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md` in full and follow it as the operator — the root `RUN_PROMPT.md` holds the ready prompt. Launch its agent lanes from their V1.0 files, never from same-named V.0 agents installed on the machine (SKILL §2).
