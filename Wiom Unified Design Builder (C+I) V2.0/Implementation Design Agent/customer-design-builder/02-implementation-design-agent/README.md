# 02 · Customer Implementation Design Agent — agent card

**Status:** v1.0 DRAFT — awaiting Ashish Agrawal's lock (written 2026-10-14; I11 and I12 added 2026-11-03; app repo branch and review file 2026-11-13). Paths are relative to the V1.0 folder root.

## What it is

Implementation design — in V1, the design through Gate V, then **one `qaDebug` APK of the accepted design, built from `wiom-tech/customer-app-kotlin` at `main` (I11), and the engineering handoff page made from that APK, with its interactive prototype of the APK's captured screens and its Markdown review file (I12)**. Production build lanes stay with the technology teams (V3). It is a **procedure skill**, `02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md`: the session that loads it **is** the agent. It sequences the design lanes, enforces the two money/model checkpoints and the chat-key belief gate, keeps the mission notebook, holds Gates L and V, and assembles the Design Package with its review visuals. It makes no design decisions of its own. Successor of V.0 `customer-design-run` stages 1–9.

## When it starts

Only from a **CONCEPT CONFIRMED** hand-off: the notebook's gate log holds `CONCEPT CONFIRMED …` and `HANDED OFF to customer-implementation-design-agent …`, and notebook §7 holds the hand-off. Normally the Conceptual Design Agent loads it in the same session at C5; a paused run resumes later from the notebook. The only other entries are the two recorded exemptions — **(a)** pure copy on a locked module and **(b)** reuse of a confirmed concept — defined in the SKILL. An "Is this Wiom?" question, a term ruling, an existing-flow lookup or a live-copy sweep is not a run: those take the conceptual agent's §5 shortcuts.

**Reuse of a V.0 concept always returns to C3 first.** A concept confirmed under V.0 has no §L and no values check by construction, so exemption (b)'s gap test sends it back for an amendment before any I-stage runs.

## What this stage needs, and where it lives

| Needs | In V1 |
|---|---|
| **the chosen concept** | notebook §7 + the frozen `DIAGNOSIS.md`, `SOLUTION_CONCEPT.md`, `PERSONA_BRIEF.md`, `STAGE0_EVIDENCE.md` |
| **what exists today** | `00-shared/skills/wiom-customer-ux/workflow-inventory.md` (↻ code-verified vs DESIGN-STAGE — not interchangeable); `00-shared/rulebook/org-context/04-workflow-context/` (code-read, with per-app interface readings); customer-code-truth-agent |
| **governance and OS contracts** | `00-shared/rulebook/` — the Customer Boundary Map in its `README.md`; the Customer OS specs in `org-context/02-os-context/02-customer-os/` |
| **components and tokens** | the Design System through `skills/wiom-ds-design-lens/README.md` — a **pointer**, never a copy (owner Abhishek Garg) |
| **motion** | `skills/wiom-motion/SKILL.md` — v1.0 LOCKED, vendored. It binds "the Wiom Android apps"; **customer-app shipped motion has not been audited against it**, so a divergence found in a run is a new defect-backlog candidate for its §7, proposed through the CSP home |
| **language and copy** | `00-shared/skills/wiom-customer-ux/` (glossary incl. Usage Rule 7, writing playbook, chat copy guidelines) |
| **accessibility** | `wiom-customer-ux` and each DS component skill — there is no separate source |
| **the build (I11–I12)** | a standalone clone of `wiom-tech/customer-app-kotlin` with the build branch cut from `origin/main`, the Android SDK with an emulator, and jadx. The app has no mock flavour, so the build is `qaDebug` against the QA backend (`skills/customer-apk-handoff/SKILL.md`, "The customer app, as the kit meets it") |
| **regression** | the workflow inventory, the `04-workflow-context` folders' own hand-offs tables, and customer-code-truth-agent. `org-context/03-interdependence-context/` says "NOT BUILT" — cross-workflow effects are declared **unchecked**, never assumed clean |

**Produces:** `DESIGN_PACKAGE.md`, the stage files, review visuals in `visuals/`, and `QA_REPORT.md`; after Gate V, the build branch, the APK and `BUILD_REPORT.md` (I11), and the handoff page made from the APK with its review file `handoff/handoff.md` (I12). **No production code.**

**Checks:** customer-design-qa-agent is the independent reviewer (I10) — without a subagent tool its report is marked "IN-SESSION — not independent" and the decider is told. customer-wioms-way gives the values verdict (I9), and because every value here is customer-read, its **W-10 pass gates ship**. The decider signs off the visuals (Gate V). Lanes check their work against `PERSONA_BRIEF.md`.

## Stages and gates at a glance

I0 entry check · I1 journey · I2 hierarchy · I3 UI elements · **PF / RU checkpoints** · I4 motion · I5 spec drafts · I6 structure visuals · **Gate L** SoT lock · I7 copy (**belief gate first on chat keys**) · I8 final visuals · I9 values · I10 QA · **Gate V** visual sign-off · I11 build (`qaDebug` APK) · I12 APK handoff page. On demand: attention (before I2), comms (before I5), language (before I7; before I5 when `O-EARLY-WORDING` or `O-MODEL-TEACHING` is carried), belief-stabilization (may also run after I1 on chat-heavy journeys), measurement (before I10), code-truth (any stage).

```mermaid
flowchart TD
  H(["CONCEPT CONFIRMED hand-off (notebook §7)"]) --> I0["I0 Entry check"]
  I0 --> I1["I1 Journey<br/>screens + chat states"] --> I2["I2 Hierarchy"] --> I3["I3 UI elements"]
  I3 --> PF{{"PF money<br/>checkpoint"}} --> RU{{"RU model teaching<br/>checkpoint"}}
  RU --> I4["I4 Motion"] --> I5["I5 Spec drafts"] --> I6["I6 Visuals: structure<br/>chat boards + frames"]
  I6 --> GL{{"Gate L: SoT lock"}}
  GL -->|locked| BS["Belief gate<br/>BELIEF_REVIEW.md"] --> I7["I7 Copy"] --> I8["I8 Visuals: final"] --> D["Draft package"]
  GL -.->|copy pending or out of scope| D
  D --> I9["I9 Values (W-10)"] --> I10["I10 QA"]
  I10 -->|SHIP| GV{{"Gate V: visual sign-off"}}
  I10 -.->|HOLD| R["Owning lanes re-run"]
  GV -->|DESIGN ACCEPTED V1| P(["DESIGN_PACKAGE.md + visuals"])
  P --> I11["I11 Build: qaDebug APK"] --> I12["I12 APK handoff page, made from the APK"]
  I12 -.->|build differs from the package| I11
  I1 -.->|J-CONCEPT-CONFLICT| C(["Return to Conceptual Design Agent"])
```

Gate L is held by the **lock authority** and Gate V by the **decider** — Rukmum for both by default (`_build/DECISIONS.md` decision 10).

## Files in this section

| Path | Role |
|---|---|
| `skills/customer-implementation-design-agent/SKILL.md` | The procedure — the agent itself (I0–I12, the checkpoints, the belief gate, Gates L and V) |
| `skills/customer-visual-render/` | I6 and I8 — `SKILL.md` + `frame-template.html`: a chat-thread board per chat state plus 360×720 screen frames |
| `skills/customer-apk-handoff/` | I12 — the handoff page made from the APK, and its review file (`handoff.md`, the same content as Markdown): kit (`capture.py`, `apk_truth.py`, `build_handoff.py`, `template.html`, byte-identical to the CSP builder's), format reference, the CSP worked example and a customer starting flow. Also runs on its own on any handed-over customer-app APK |
| `skills/wiom-motion/SKILL.md` | I4 — LOCKED motion doctrine plus its §9 procedure (vendored, unchanged) |
| `skills/wiom-ds-design-lens/README.md` | Pointer to the Design System's home — deliberately not a copy |
| `agents/` | journey (I1), hierarchy (I2), ui-elements (I3), **payment-flows** and **recharge-understanding** (I3→I4 checkpoints), spec-author (I5), **belief-stabilization** (I7 chat-key gate; on demand after I1), copy (I7), design-qa (I10), ui-builder (I11, activated 2026-11-03); attention, comms, language, measurement on demand; ds-steward mostly out of run |

## Shared items it uses (`00-shared/`)

- `agents/customer-wioms-way.md` — I9 values scorecard; its W-10 pass is a ship condition.
- `agents/customer-code-truth-agent.md` — feasibility, real chat states, event truth.
- `skills/wiom-customer-ux/` — read by every lane.
- `skills/mission-notebook/SKILL.md` — the notebook format; this agent writes the I-rows, the checkpoint rows, the gate log and the flag ledger.
- `rulebook/` — its `README.md` (Boundary Map) goes with every lane launch; the terminology files go to language, copy and copy-audit (flag-only); `00-Wiom-Company-Context.md` to wioms-way at I9; this builder's four doctrines to the lanes that cite them.

## Scope, and the one thing this builder has that the CSP one does not

Customer-app-scoped end to end: the customer Android app (`wiom-tech/customer-app-kotlin`), its chat thread, its documents and customer-read artifacts, and out-of-app messages to customers. A CSP or technician surface records `O-CSP-SURFACE` and hands off. Customer-read surfaces rendered **inside the partner app** belong to the CSP builder's copy lane (its comms-copy class) — coordinate, don't duplicate.

**One register, and a copy owner that exists.** Every value resolved here is customer-read: CUSTOMER register, रिचार्ज never रिन्यूअल, W-10 on every batch. The CSP builder raises `O-NO-COPY-LANE` on standalone customer surfaces because it has no owner for them; **this builder does not carry that flag** — `customer-copy-agent` is that owner (`_build/DECISIONS.md` decision 18).

## What it returns to the Conceptual Design Agent, and when

It returns the **run**, not a file. When a lane raises `J-CONCEPT-CONFLICT`, finds the confirmed diagnosis or concept wrong, or finds that the design needs a **Customer OS rule** changed (`OS-CONFLICT`), the agent logs `RETURNED to customer-conceptual-design-agent … — proposed entry <C1|C2|C3|C5>`, marks its stages STALE, and loads the conceptual procedure at its amendment entry; that agent's `AMENDMENT ENTRY` line is the actual entry. A Gate V change request that goes against the concept takes the same path, and so does a hand-off that I0 finds incomplete (proposed entry C5). After re-confirmation, C5 hands off again and I0 re-runs. It never edits a conceptual file or a conceptual section of the notebook. At the end of a run it adds what the run taught to notebook §10, as proposals.

## Parked for later versions

- **V2 — Figma:** `90-later-versions/v2-figma/`. Starts only from a `DESIGN ACCEPTED (V1)` package, never a `COPY PENDING` one.
- **V3 — production code:** the technology teams' own build lanes. ui-builder left this list on 2026-11-03 to become I11 (`agents/customer-ui-builder.md`).
