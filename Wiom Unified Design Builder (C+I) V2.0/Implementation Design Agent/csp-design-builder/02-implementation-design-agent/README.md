# 02 · Implementation Design Agent — agent card

Status: **v1.0 DRAFT — awaiting Ashish Agrawal's lock** (written 2026-09-28; I11 and I12 added 2026-11-03; app repo and review file 2026-11-13). Paths are relative to the V1.0 folder root.

## What it is

The guide's stage 5, "Implementation design + code" — in V1, the design through Gate V, then **one mock-flavour APK of the accepted design, built from `wiom-tech/wiom-csp-app-apr09` at `master` (I11), and the engineering handoff page made from that APK, with its interactive prototype of the APK's captured screens and its Markdown review file (I12)**. Production build lanes stay with the technology teams (V3). It is a procedure skill, `02-implementation-design-agent/skills/implementation-design-agent/SKILL.md`: the session that loads it **is** the agent. It sequences the design lanes, keeps the mission notebook, holds Gates L and V, and assembles the Design Package with its review visuals. It makes no design decisions of its own. Successor of V.0 `design-run` stages 1–9.

## When it starts

Only from a **CONCEPT CONFIRMED** hand-off: the notebook's gate log holds `CONCEPT CONFIRMED …` and `HANDED OFF to implementation-design-agent …`, and notebook §7 holds the hand-off. Normally the Conceptual Design Agent loads it in the same session at C5; a paused run resumes later from the notebook. The only other entries are the two recorded exemptions (pure copy, and reuse) — defined in the SKILL. An "Is this Wiom?" question is not a run: it takes the Conceptual Design Agent's §5 shortcut.

## Guide stage 5, adapted to V1

| Guide | In V1 |
|---|---|
| **Needs** — chosen concept, current IA and code, backend/OS contracts, UI components, language rules, accessibility and regression requirements | Concept: notebook §7 + the frozen `DIAGNOSIS.md`, `SOLUTION_CONCEPT.md`, `PERSONA_BRIEF.md`, `STAGE0_EVIDENCE.md`. IA and code: `00-shared/skills/wiom-design-ux/workflow-inventory.md`; code-truth-agent. Contracts and OS rules: `00-shared/rulebook/` (Boundary Map in its `README.md`). Components: `02-implementation-design-agent/skills/wiom-design-system/`, `02-implementation-design-agent/skills/wiom-design-ui/`, `02-implementation-design-agent/skills/wiom-motion/`. Language: `00-shared/skills/wiom-design-ux/` (glossary, writing playbook). Accessibility: `wiom-design-ux` and each DS component skill — there is no separate source. Regression: the workflow inventory and code-truth-agent. |
| **How to work** — UI, interactions, copy, error/recovery states; build contracts and code; reuse what works | The lanes I1–I10, each in its own lane. Contracts exist only as I5 drafts for human lock. No code. Reuse means existing workflows by slug and DS components; a missing component is a GAP flag, never an invention. |
| **Produces** — implementation design and working code, with verification against the concept | `DESIGN_PACKAGE.md`, the stage files, review visuals in `visuals/`, and `QA_REPORT.md`. No working code. |
| **Checks** — right roles? neighbouring flows unbroken? a separate reviewer | design-qa-agent is the independent reviewer (I10); without a subagent tool its report is marked "IN-SESSION — not independent" and the decider is told. wioms-way gives the values verdict (I9). The decider signs off the visuals (Gate V). Lanes check their work against `PERSONA_BRIEF.md`. "Right roles" (guide stage-5 check) has no dedicated lane or QA check in V1. It rests on concept §4 per-actor steps, the persona brief, and journey states. It is a V1.x candidate. |

## Stages and gates at a glance

I0 entry check · I1 journey · I2 hierarchy · I3 UI elements · I4 motion · I5 spec drafts · I6 structure visuals · **Gate L** SoT lock · I7 copy · I8 final visuals · I9 values · I10 QA · **Gate V** visual sign-off · I11 build (mock-flavour APK) · I12 APK handoff page. On demand: attention (before I2), comms (before I5), language (before I7; before I5 when `O-EARLY-WORDING` is carried), measurement (before I10), code-truth (any stage).

```mermaid
flowchart TD
  H(["CONCEPT CONFIRMED hand-off (notebook §7)"]) --> I0["I0 Entry check"]
  I0 --> I1["I1 Journey"] --> I2["I2 Hierarchy"] --> I3["I3 UI elements"] --> I4["I4 Motion"] --> I5["I5 Spec drafts"] --> I6["I6 Visuals: structure"]
  I6 --> GL{{"Gate L: SoT lock"}}
  GL -->|locked| I7["I7 Copy"] --> I8["I8 Visuals: final"] --> D["Draft package"]
  GL -.->|copy pending or out of scope| D
  D --> I9["I9 Values"] --> I10["I10 QA"]
  I10 -->|SHIP| GV{{"Gate V: visual sign-off"}}
  I10 -.->|HOLD| R["Owning lanes re-run"]
  GV -->|DESIGN ACCEPTED V1| P(["DESIGN_PACKAGE.md + visuals"])
  P --> I11["I11 Build: mock-flavour APK"] --> I12["I12 APK handoff page, made from the APK"]
  I12 -.->|build differs from the package| I11
  I1 -.->|J-CONCEPT-CONFLICT| C(["Return to Conceptual Design Agent"])
```

## Files in this section

| Path | Role |
|---|---|
| `02-implementation-design-agent/skills/implementation-design-agent/SKILL.md` | The procedure — the agent itself (I0–I12, Gates L and V) |
| `02-implementation-design-agent/skills/visual-render/` | I6 and I8 — renders screens and states as review visuals |
| `02-implementation-design-agent/skills/apk-handoff/` | I12 — the handoff page made from the APK, and its review file (`handoff.md`, the same content as Markdown): kit (`capture.py`, `apk_truth.py`, `build_handoff.py`, `template.html`), format reference, worked example. Also runs on its own on any handed-over APK |
| `02-implementation-design-agent/agents/ui-builder.md` | I11 — builds the accepted package as a mock-flavour APK in a standalone clone of `wiom-tech/wiom-csp-app-apr09`, on a branch cut from `origin/master` (activated from `90-later-versions/v3-code/`, 2026-11-03) |
| `02-implementation-design-agent/skills/wiom-motion/SKILL.md` | I4 — LOCKED motion doctrine plus its §9 procedure (unchanged from V.0) |
| `02-implementation-design-agent/skills/wiom-design-system/` | Vendored DS canon, owner Abhishek Garg (unchanged) |
| `02-implementation-design-agent/skills/wiom-design-ui/` | Component catalog for the Vyom Figma plugin; no tokens since PR #62 (tokens come from `wiom-design-system`) |
| `02-implementation-design-agent/agents/` | journey (I1), hierarchy (I2), ui-elements (I3), spec-author (I5), copy (I7), design-qa (I10); attention, comms, language, measurement on demand; ds-steward mostly out of run |

## Shared items it uses (`00-shared/`)

- `00-shared/agents/wioms-way.md` — I9 values scorecard.
- `00-shared/agents/code-truth-agent.md` — feasibility, real states, event truth.
- `00-shared/skills/wiom-design-ux/` — read by every lane.
- `00-shared/skills/mission-notebook/SKILL.md` — the notebook format; this agent writes the I-rows, gate log and flag ledger.
- `00-shared/rulebook/` — its `README.md` (Boundary Map) goes with every lane launch; the org-context terminology files go to language-agent and copy-agent (flag-only), and `00-Wiom-Company-Context.md` to wioms-way at I9; attention and escalation doctrines and the persona canon through the lanes that cite them.

## What it returns to the Conceptual Design Agent, and when

It returns the **run**, not a file. When a lane raises `J-CONCEPT-CONFLICT`, or finds the confirmed diagnosis or concept wrong, the agent logs `RETURNED to conceptual-design-agent … — proposed entry <C1|C2|C3|C5>`, marks its stages STALE, and loads the conceptual procedure at its amendment entry; the conceptual agent's `AMENDMENT ENTRY` line is the actual entry. A Gate V change request that goes against the concept takes the same path, and so does a hand-off that I0 finds incomplete (proposed entry C5). After re-confirmation, C5 hands off again and I0 re-runs. It never edits a conceptual file or a conceptual section of the notebook. At the end of a run it adds what the run taught to notebook §10, as proposals.

## Parked for later versions

- **V2 — Figma:** `90-later-versions/v2-figma/` (figma-analyst, wiom-figma). Starts only from a `DESIGN ACCEPTED (V1)` package, never a COPY PENDING one.
- **V3 — production code:** the technology teams' own build lanes. ui-builder left this list on 2026-11-03 to become I11.
- **On hold:** `90-later-versions/on-hold/skills/wiom-ds-design-lens/`.
