# 01 · Customer Conceptual Design Agent

**Status:** v1.0 DRAFT — awaiting Ashish Agrawal's lock (written 2026-10-14). Paths are relative to the V1.0 folder root.

**What it is.** The first of V1.0's two agents. It takes a customer-app problem from the owner's request to a solution concept the decider has confirmed — the solution in words, flows and diagrams, built within Wiom's rules — and then starts the Implementation Design Agent. It is a **procedure skill**: the session that loads `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md` *is* the agent, because it has to interview the owner and hold gates mid-run.

**When it runs.** First, on every run — a problem, a metric that moved, a complaint, a CC-call pattern or a ready-made fix. Again whenever the Implementation Design Agent returns a run because the diagnosis or concept turned out wrong (the amendment entry, SKILL §4).

**Two concepts, proven and scanned (2026-10-26, DRAFT).** C3 now writes **two genuinely different concepts**, A and B, instead of one — the same architecture as the CSP builder. Each gets a **JTBD proof** (`customer-jtbd-proof`: does it do each job, link by link, and through which systems-thinking paradigm — where the failure lives, where the concept enters, which loop it closes), **leading metrics** (`customer-leading-metric-proof`: the one number that should move first on the functional job's chain, anchored to the milestone spine, and the proof it will move before the impact metric does) and a **cold gap scan** (`customer-concept-gap-finder`: what it leaves uncovered, highlighted by severity). A comparison sets them side by side; the decider confirms one at Gate C, and only that one is promoted to `SOLUTION_CONCEPT.md` for implementation. Because problem-diagnosis is vendored here, the two-concept rules live in `skills/customer-conceptual-design-agent/two-concepts.md`.

## What this stage owns

| Needs | Where it lives |
|---|---|
| the accepted problem and objective | confirmed `DIAGNOSIS.md`; notebook §1 **Governing objective** (cites `org-context/organisation/WIOM_ORG_CONTEXT.md` §3, §9) |
| who it is for | `PERSONA_BRIEF.md` (C2) |
| the governing doctrine | `00-shared/skills/wiom-customer-ux/customer-adoption-doctrine.md` — on **every** run |
| the governance rules | the **Customer OS specifications**, `00-shared/rulebook/org-context/02-os-context/02-customer-os/`, found through the ownership map in `Wiom-System-Terminology.md`; plus `11-Wiom-Customer-OS-Principles-WIP.md` §9 |
| the doctrines this builder owns | `00-shared/rulebook/doctrines/` — payment flows, recharge belief, belief stabilization, customer attention. **The doctrines, never the lanes** |
| how the flow runs today | `org-context/04-workflow-context/USING-WORKFLOW-CONTEXT.md` → the folder its router names; `wiom-customer-ux/workflow-inventory.md`; customer-code-truth-agent |
| what the app already says | customer-copy-audit-agent (`LC-`) |
| first principles, leverage points | `customer-system-design-lens` (its method: `org-context/01-solution-context/10-Wiom-Systems-Thinking.md`, only §7 binds) |

**Produces:** `DIAGNOSIS.md`, `PERSONA_BRIEF.md`, `SOLUTION_CONCEPT_A.md` and `_B.md` (incl. **§L**), per concept `JTBD_PROOF_<X>.md`, `LEADING_METRICS_<X>.md`, `CONCEPT_GAPS_<X>.md`, `CONCEPT_VALUES_CHECK_<X>.md`; `CONCEPT_COMPARISON.md`; `CONCEPT_BOARD.html`; `STAGE0_CRITIQUE.md`, `STAGE0_EVIDENCE.md`; after Gate C the promoted `SOLUTION_CONCEPT.md` + `CONCEPT_VALUES_CHECK.md`; and notebook §7 hand-off.

**Checks:** §L's objective, belief and boundary columns · the JTBD proof (does it do the job), the leading metrics (what moves first, and proof it will) and the gap scan (what it misses) · the critic in CONCEPT mode · the decider at Gate C.

## Stages and gates at a glance

```mermaid
flowchart LR
  C0(["C0 Intake"]) --> C1["C1 Diagnose<br/>problem-diagnosis Phase A"]
  C1 --> GD{{"Gate D<br/>DIAGNOSIS CONFIRMED"}}
  C1 -. MUST refused .-> X(["DIAGNOSIS INCOMPLETE"])
  GD -- corrections --> C1
  GD --> C2["C2 Persona<br/>customer-persona-brief"]
  C2 --> C3["C3 System design<br/>Phase B + §L → Concepts A and B<br/>checks + values, per concept"]
  C3 --> JP["customer-jtbd-proof, per concept<br/>systems paradigm + proof chain"]
  JP --> LM["customer-leading-metric-proof, per concept<br/>what moves first, and why"]
  LM --> GF["customer-concept-gap-finder, per concept, cold<br/>coverage map + ranked gaps"]
  GF -- "gaps close in a new revision<br/>(two rounds at most)" --> C3
  GF --> CMP["CONCEPT_COMPARISON.md"]
  CMP --> CR["customer-diagnosis-critic-agent<br/>CONCEPT mode, on the pair"]
  CR --> C4["C4 Concept board<br/>both concepts side by side, belief per concept"]
  C4 --> GC{{"Gate C<br/>the decider confirms A or B"}}
  GC -- "changes · a merge · neither" --> C3
  GC --> PR["Promote the chosen concept<br/>→ SOLUTION_CONCEPT.md"]
  PR --> C5(["C5 Hand-off"])
  C5 --> I0(["Implementation Design Agent, I0"])
```

Both gates are confirmed only by the decider named at D0.2 — **Rukmum by default** (`_build/DECISIONS.md` decision 10) — in their own words; their conditions live in problem-diagnosis §4.

## Files in this section

| File | What it is for |
|---|---|
| `skills/customer-conceptual-design-agent/SKILL.md` | the agent's procedure, C0–C5 — **load this to start** |
| `skills/customer-conceptual-design-agent/two-concepts.md` | **New.** The two-concept overlay on the vendored problem-diagnosis: the pair, format rules, Gate C (C-1 to C-7), rule R12, Phase B per pair, withdrawal, promotion. Beside it: `comparison-format.md` (`CONCEPT_COMPARISON.md`) and `paircheck.py` |
| `skills/problem-diagnosis/` | C1 interview and C3 concept: `SKILL.md`, `question-bank.md` (the only home of the questions), `diagnosis-format.md`, `concept-format.md`, `CHANGELOG.md`, `bankcheck.py`, `source/` template. **Vendored byte-identical** — never edited here (`_build/VENDORED.md`) |
| `skills/customer-persona-brief/` | C2 — who the customer is, their moment, fears and limits; `references/customer-personas.md` is vendored canon |
| `skills/customer-system-design-lens/SKILL.md` | C3 — concept §L: mechanism, leverage point, persona fit, objective effect, **belief effect**, the Customer OS boundary gate, reuse |
| `skills/customer-jtbd-proof/` | **New.** C3 — per concept, the proof that it does each JTBD and the systems-thinking paradigm it works through: `SKILL.md`, `proof-format.md`, `proofcheck.py` |
| `skills/customer-leading-metric-proof/` | **New (2026-10-26, second change).** C3 — per concept, one primary leading metric (at most two secondary) and the proof it moves the good way before the impact metric: `SKILL.md`, `metrics-format.md`, `metriccheck.py` |
| `skills/customer-concept-gap-finder/` | **New.** C3 — per concept, a cold, adversarial gap scan with a coverage map and ranked, highlighted gaps: `SKILL.md`, `gaps-format.md`, `gapcheck.py` |
| `skills/customer-concept-board/` | C4 — `SKILL.md` + `template.html`; renders `CONCEPT_BOARD.html` with both concepts side by side, each with its proof, leading metrics, gaps and **what the customer would come to believe** |
| `agents/customer-diagnosis-critic-agent.md` | independent cold read before Gates D and C; in CONCEPT mode it also checks §L, the pair, the proofs, the leading metrics and the gap reports (DC-C11–C15) |
| `agents/customer-insight-agent.md` | evidence from VoC, tickets, chat reports and funnels at C1 and C3 |
| `agents/customer-copy-audit-agent.md` | evidence from the **shipped** app's copy corpus at C1 and C3; also a standalone sweep |

## Shared items it uses (`00-shared/`)

- `skills/mission-notebook/SKILL.md` — format of the run's single `MISSION_NOTEBOOK.md`.
- `rulebook/` — the Customer Boundary Map (`README.md`), the `org-context/` snapshot (company context, governing objective, hard limits, the Customer OS specs, the workflow models — governed external canon, never edited), and this builder's four DRAFT doctrines.
- `skills/wiom-customer-ux/` — the adoption doctrine, UX philosophy, glossary, chat copy guidelines, recharge belief model, workflow inventory and funnel doctrine.
- `agents/customer-code-truth-agent.md` — what the code does (C1, C3).
- `agents/customer-wioms-way.md` — the concept values verdict (C3).

## What it hands to the Implementation Design Agent

At C5, notebook §7, quoted from the promoted `SOLUTION_CONCEPT.md` (the chosen concept, unchanged but for its `Chosen:` line; the pair it came from is frozen beside it as record): the chosen direction, concept elements, non-goals, boundary values, success measures, target app and scope rule, the I-stages to run or skip, persona check points, the **Surfaces touched** line (screens / chat states / money ask / model teaching / out-of-app) and the **Belief intent** line. Plus the frozen files and the open flags in notebook §6. A condition the concept declared true in Surfaces touched **cannot be recorded N/A at I0** — that is what stops a money or model-teaching checkpoint from being silently skipped.

Then it loads `02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md` in the same session with the same run dir, unless the decider asked to pause.

## What it never does

No screens, chat states, slots, components, tokens, strings, motion, Figma or code. No implementation lane before Gate C — **including payment-flows, recharge-understanding and belief-stabilization**: it reads their doctrines, never the lanes. No CSP or technician surface (`O-CSP-SURFACE` and a hand-off). No answering for the owner or confirming for the decider. No designing around a doctrine or a Customer OS rule. No locks. The full list is SKILL §6–§7.

## How to start it

Give Claude this folder and the problem, and have it read `skills/customer-conceptual-design-agent/SKILL.md` in full and follow it as the operator — the root `RUN_PROMPT.md` holds the ready prompt. Launch its agent lanes from their V1.0 files, never from same-named V.0 agents installed on the machine (SKILL §2).
