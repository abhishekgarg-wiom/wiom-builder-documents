# 01 · Customer Conceptual Design Agent

**Status:** v1.0 DRAFT — awaiting Ashish Agrawal's lock (written 2026-10-14). Paths are relative to the V1.0 folder root.

**What it is.** The first of V1.0's two agents. It takes a customer-app problem from the owner's request to a solution concept the decider has confirmed — the solution in words, flows and diagrams, built within Wiom's rules — and then starts the Implementation Design Agent. It is a **procedure skill**: the session that loads `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md` *is* the agent, because it has to interview the owner and hold gates mid-run.

**When it runs.** First, on every run — a problem, a metric that moved, a complaint, a CC-call pattern or a ready-made fix. Again whenever the Implementation Design Agent returns a run because the diagnosis or concept turned out wrong (the amendment entry, SKILL §4).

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

**Produces:** `DIAGNOSIS.md`, `PERSONA_BRIEF.md`, `SOLUTION_CONCEPT.md` (incl. **§L**), `CONCEPT_VALUES_CHECK.md`, `CONCEPT_BOARD.html`, `STAGE0_CRITIQUE.md`, `STAGE0_EVIDENCE.md`, and notebook §7 hand-off.

**Checks:** §L's objective, belief and boundary columns · the critic in CONCEPT mode · the decider at Gate C.

## Stages and gates at a glance

```mermaid
flowchart LR
  C0(["C0 Intake"]) --> C1["C1 Diagnose<br/>problem-diagnosis Phase A"]
  C1 --> GD{{"Gate D<br/>DIAGNOSIS CONFIRMED"}}
  C1 -. MUST refused .-> X(["DIAGNOSIS INCOMPLETE"])
  GD -- corrections --> C1
  GD --> C2["C2 Persona<br/>customer-persona-brief"]
  C2 --> C3["C3 System design<br/>Phase B + §L + checks + values"]
  C3 --> C4["C4 Concept board<br/>incl. 5b belief"]
  C4 --> GC{{"Gate C<br/>CONCEPT CONFIRMED"}}
  GC -- changes --> C3
  GC --> C5(["C5 Hand-off"])
  C5 --> I0(["Implementation Design Agent, I0"])
```

Both gates are confirmed only by the decider named at D0.2 — **Rukmum by default** (`_build/DECISIONS.md` decision 10) — in their own words; their conditions live in problem-diagnosis §4.

## Files in this section

| File | What it is for |
|---|---|
| `skills/customer-conceptual-design-agent/SKILL.md` | the agent's procedure, C0–C5 — **load this to start** |
| `skills/problem-diagnosis/` | C1 interview and C3 concept: `SKILL.md`, `question-bank.md` (the only home of the questions), `diagnosis-format.md`, `concept-format.md`, `CHANGELOG.md`, `bankcheck.py`, `source/` template. **Vendored byte-identical** — never edited here (`_build/VENDORED.md`) |
| `skills/customer-persona-brief/` | C2 — who the customer is, their moment, fears and limits; `references/customer-personas.md` is vendored canon |
| `skills/customer-system-design-lens/SKILL.md` | C3 — concept §L: mechanism, leverage point, persona fit, objective effect, **belief effect**, the Customer OS boundary gate, reuse |
| `skills/customer-concept-board/` | C4 — `SKILL.md` + `template.html`; renders `CONCEPT_BOARD.html`, including **5b: what the customer would come to believe** |
| `agents/customer-diagnosis-critic-agent.md` | independent cold read before Gates D and C; in CONCEPT mode it also checks §L |
| `agents/customer-insight-agent.md` | evidence from VoC, tickets, chat reports and funnels at C1 and C3 |
| `agents/customer-copy-audit-agent.md` | evidence from the **shipped** app's copy corpus at C1 and C3; also a standalone sweep |

## Shared items it uses (`00-shared/`)

- `skills/mission-notebook/SKILL.md` — format of the run's single `MISSION_NOTEBOOK.md`.
- `rulebook/` — the Customer Boundary Map (`README.md`), the `org-context/` snapshot (company context, governing objective, hard limits, the Customer OS specs, the workflow models — governed external canon, never edited), and this builder's four DRAFT doctrines.
- `skills/wiom-customer-ux/` — the adoption doctrine, UX philosophy, glossary, chat copy guidelines, recharge belief model, workflow inventory and funnel doctrine.
- `agents/customer-code-truth-agent.md` — what the code does (C1, C3).
- `agents/customer-wioms-way.md` — the concept values verdict (C3).

## What it hands to the Implementation Design Agent

At C5, notebook §7, quoted from the confirmed files: the chosen direction, concept elements, non-goals, boundary values, success measures, target app and scope rule, the I-stages to run or skip, persona check points, the **Surfaces touched** line (screens / chat states / money ask / model teaching / out-of-app) and the **Belief intent** line. Plus the frozen files and the open flags in notebook §6. A condition the concept declared true in Surfaces touched **cannot be recorded N/A at I0** — that is what stops a money or model-teaching checkpoint from being silently skipped.

Then it loads `02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md` in the same session with the same run dir, unless the decider asked to pause.

## What it never does

No screens, chat states, slots, components, tokens, strings, motion, Figma or code. No implementation lane before Gate C — **including payment-flows, recharge-understanding and belief-stabilization**: it reads their doctrines, never the lanes. No CSP or technician surface (`O-CSP-SURFACE` and a hand-off). No answering for the owner or confirming for the decider. No designing around a doctrine or a Customer OS rule. No locks. The full list is SKILL §6–§7.

## How to start it

Give Claude this folder and the problem, and have it read `skills/customer-conceptual-design-agent/SKILL.md` in full and follow it as the operator — the root `RUN_PROMPT.md` holds the ready prompt. Launch its agent lanes from their V1.0 files, never from same-named V.0 agents installed on the machine (SKILL §2).
