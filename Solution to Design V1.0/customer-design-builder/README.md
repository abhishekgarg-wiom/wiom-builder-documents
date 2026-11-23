# Wiom Customer Design Builder V1.0 (C+I)

**Status:** v1.0 DRAFT, awaiting Ashish Agrawal's lock · **Built:** 2026-10-14 from `Wiom Customer Design Builder V.0`, which it has since **superseded and absorbed** — this is now the only builder folder in the repo. V.0 was verified byte-identical through the build; it was merged in afterwards (2026-10-14, `CHANGELOG.md`) and its complete tree remains in git history at `c5a3975` and tag `merge-ready-1`.
**Owner/maintainer:** Rukmum (Design) · **Lock authority for doctrines:** Ashish Agrawal · **DS owner:** Abhishek Garg · **Customer OS owners:** Satyam, Adit Goel
**To run it:** paste [`RUN_PROMPT.md`](RUN_PROMPT.md) to Claude with this folder's path and a problem statement.

V.0 was one pipeline (`customer-design-run`, stage 0 + 9 stages). V1.0 splits it into **two agents** that work in sequence, over **one shared layer** — the architecture the CSP team's `Wiom Design Builder V1.0 (C+I)` set:

1. **Conceptual Design Agent.** It decides how the solution should work, using Wiom's rules, principles, guardrails and operating doctrines — and, in this builder, **what the customer would come to believe**. It shows the result as words, flows and diagrams (the concept board) and aligns it with the decider. It ends at `CONCEPT CONFIRMED`, then starts the next agent.
2. **Implementation Design Agent.** It turns the confirmed concept into a design with the V.0 design lanes (journey, hierarchy, components, the money and model-teaching checkpoints, motion, specs, chat belief, copy, values, QA). It shows the design as **visuals** — a chat-thread board per chat state plus phone frames. Once the decider accepts them, it has the design built as a `qaDebug` APK of the customer app (I11) and publishes the engineering handoff page made from that APK (I12, `customer-apk-handoff`), so the page shows exactly what the build does. The page opens with an interactive prototype: the APK's own screens and chat states, as captured, tapped through the way the app works.

Figma comes in **V2**, once visual designs are consistently satisfactory. Production app code comes in **V3**, when technology teams add their build agents. Figma is parked in `90-later-versions/`; the build moved out of it into I11 on 2026-11-03.

## The flow

```mermaid
flowchart LR
  P([Owner brings a customer problem]) --> C0
  subgraph CDA["01 · Conceptual Design Agent"]
    C0[C0 Intake] --> C1[C1 Diagnose] --> GD{{Gate D<br/>diagnosis confirmed}}
    GD --> C2[C2 Persona] --> C3[C3 System design<br/>two concepts · lens · belief · checks · values<br/>JTBD proof · leading metrics · cold gap scan, per concept]
    C3 --> C4[C4 Concept board<br/>both concepts side by side · belief] --> GC{{Gate C<br/>one concept confirmed}}
    GC --> C5[C5 Hand-off]
  end
  subgraph IDA["02 · Implementation Design Agent"]
    I0[I0 Entry check] --> I1[I1 Journey<br/>screens + chat states] --> I2[I2 Hierarchy] --> I3[I3 UI elements]
    I3 --> CK{{PF money · RU model teaching<br/>checkpoints}} --> I4[I4 Motion] --> I5[I5 Spec drafts]
    I5 --> I6[I6 Visuals — structure] --> GL{{Gate L<br/>specs locked}}
    GL --> BS[Belief gate<br/>chat keys] --> I7[I7 Copy] --> I8[I8 Visuals — final] --> I9[I9 Values] --> I10[I10 QA] --> GV{{Gate V<br/>visual sign-off}}
    GV --> I11[I11 Build — qaDebug APK] --> I12[I12 APK handoff page]
  end
  C5 --> I0
  I1 -. concept found wrong .-> C3
  GV --> V2([V2: Figma — parked])
  I12 --> V3([V3: production code — tech teams])
```

Both agents write one **mission notebook** per run: `MISSION_NOTEBOOK.md` in `design-runs/<problem-slug>/`. Both check their work against the same **rulebook** (`00-shared/rulebook/README.md`, the Customer Boundary Map).

## Folder map

```
README.md · MANIFEST.md · RUN_PROMPT.md · CHANGELOG.md
_build/          DECISIONS · LANE_MAP_CANON · VENDORED + check_vendored.sh · VERIFICATION · inv-part-A|B|C
00-shared/                         used by BOTH agents — one home each
  agents/        customer-code-truth-agent · customer-wioms-way
  skills/        mission-notebook (new) · wiom-customer-ux (adoption doctrine, UX philosophy, glossary,
                 chat copy guidelines, recharge belief model, workflow inventory + funnel doctrine)
  rulebook/      README = the Customer Boundary Map (new) · org-context/ (snapshot, new: company context,
                 the 8 Customer OS specs, the 5 code-read workflow models) · doctrines/ (the four v0.1 DRAFT)
01-conceptual-design-agent/
  skills/        customer-conceptual-design-agent (new — the agent) · problem-diagnosis (vendored) ·
                 customer-persona-brief · customer-system-design-lens (new) · customer-jtbd-proof (new, Oct 26) ·
                 customer-leading-metric-proof (new, Oct 26) · customer-concept-gap-finder (new, Oct 26) ·
                 customer-concept-board (new)
  agents/        customer-diagnosis-critic-agent · customer-insight-agent · customer-copy-audit-agent
02-implementation-design-agent/
  skills/        customer-implementation-design-agent (new — the agent) · customer-visual-render (new) ·
                 customer-apk-handoff (new, Nov 3) · wiom-motion (vendored) · wiom-ds-design-lens (pointer)
  agents/        journey · hierarchy · ui-elements · payment-flows · recharge-understanding ·
                 belief-stabilization · spec-author · copy · language · attention · comms · measurement ·
                 ds-steward · design-qa · ui-builder (Nov 3)   (all customer- prefixed)
90-later-versions/   v2-figma (wiom-figma pointer)
99-reference/        documents (the walkthrough page) · evidence (5 precedent folders + data-notes) · superseded
```

**The partition rule.** An item is shared only when the procedures of *both* agents call it. Being named in the Lane Map does not count. Otherwise it lives with the one agent that calls it.
- `customer-code-truth-agent`: the concept uses it for existing capabilities, the design for feasibility → shared.
- `customer-wioms-way`: it gives the concept a values verdict and the design a values scorecard → shared.
- `customer-attention-agent`, `comms`, `language`, `measurement` **and the three customer lanes** (`payment-flows`, `recharge-understanding`, `belief-stabilization`) sit in `02`. They are barred before `CONCEPT CONFIRMED`; the concept reads their **doctrines**, which are shared, not the lanes.
- `customer-insight-agent` and `customer-copy-audit-agent` sit in `01`. Both are evidence lanes for the diagnosis.
- `customer-persona-brief` sits in `01`. It now runs **before** the concept.

`MANIFEST.md` lists every file and its reason.

## The two agents are skills, and you are their operator

The architecture rule is unchanged: *doctrine = skill · judgment = agent · verification = independent agent · procedure = skill*. V.0 had already folded its orchestrator into the `customer-design-run` skill, because an orchestrator has to talk to the human mid-run — interviews, gates, locks — and a subagent cannot. V1.0 keeps that. So the **Conceptual Design Agent** and the **Implementation Design Agent** are each a procedure skill. The session that loads one *is* that agent, and it launches the judgment lanes as subagents.

⚠️ **Runtime isolation.** This folder is not installed. The machine's `~/.claude/agents/` and `~/.claude/skills/` still hold **V.0** lanes under some of these names. When you run V1.0, launch each lane as a general-purpose subagent with the V1.0 file as its instructions. Never use the installed subagent type of the same name. `RUN_PROMPT.md` says this too.

## What changed from V.0

`CHANGELOG.md` lists every edit. `_build/DECISIONS.md` records every decision and who it is waiting on.

**The split**
- `customer-design-run` is split in two: stage 0 goes to `customer-conceptual-design-agent`, stages 1–9 to `customer-implementation-design-agent`. Meaning is unchanged; names are adapted.
- **Persona moved before the concept** (V.0 stage 1 is now C2), so the persona shapes the mechanism.
- The two money/model checkpoints keep their position (V.0's 4→5 is now I3→I4). The chat-key belief gate keeps its position (V.0's stage 7 is now I7).

**New files**
- `customer-system-design-lens`: concept §L — first principles, Wiom's own "twelve places to intervene", persona fit, the governing-objective check, **the belief-effect lens**, the boundary check (including the **Customer OS gate**) and reuse.
- `customer-concept-board`: the two concepts as one page of words, flows and diagrams, side by side — with **what the customer would come to believe** for each, shown before Gate C.
- **Two concepts (2026-10-26, DRAFT)** — the same architecture as the CSP builder. C3 writes two genuinely different concepts, A and B, each complete; the decider confirms one at Gate C and only that one is promoted to `SOLUTION_CONCEPT.md`, so implementation is unchanged. problem-diagnosis is vendored here, so the rules live in `01-conceptual-design-agent/skills/customer-conceptual-design-agent/two-concepts.md` (+ `comparison-format.md`, `paircheck.py`).
- `customer-jtbd-proof` (2026-10-26): per concept, the proof that it does each JTBD — and which systems-thinking paradigm it works through: the failure signature (`10-Wiom-Systems-Thinking.md` §2), the leverage point it enters at, the loop it closes; Response links are read against the concept's belief effect. `proofcheck.py` enforces the format.
- `customer-leading-metric-proof` (2026-10-26): per concept, one primary leading metric on the functional JTBD's chain (at most two secondary), anchored to the customer milestone spine, each defined exactly and proved — from the JTBD proof's links — to move the good way before the impact metric does, with a counter-metric, a falsifier and eight stress tests drawn from Wiom's evidence principles; Gate C condition C-7 (`two-concepts.md` §4); `metriccheck.py` (byte-identical to the CSP builder's) enforces the format. It defines what to read; customer-measurement-agent still designs the instrument.
- `customer-concept-gap-finder` (2026-10-26): per concept, a cold, adversarial scan run as an independent subagent — a coverage map of everything the concept owes, and ranked gaps from 13 closed classes, highlighted on the board; `gapcheck.py` enforces the format. It finds; it never fixes.
- `customer-visual-render`: review visuals of every screen and chat state. Two passes — structure with intent chips before the specs lock, final with the resolved Hindi strings. A **chat-thread board** renders pinned context above and visibly apart from the bubble ladder; basic native bubbles are a render law, checked by VR-C7.
- **The build and its handoff (2026-11-03, DRAFT)** — the same change as the CSP builder's. After Gate V, `customer-ui-builder` (the CSP builder's `ui-builder` with a customer call point) builds the accepted design as a `qaDebug` APK of the customer app (I11), and `customer-apk-handoff` makes the engineering handoff page from that APK: emulator captures as the prototype, chat states included, values from its decompile, spec-vs-APK differences, PRD gaps, a checklist (I12). Its kit is byte-identical to the CSP builder's. A screen the capture cannot reach is listed as blocked, never drawn. Hard rule R10.
- `mission-notebook`: replaces V.0's `DESIGN_RUN_PLAN.md`, and adds the objective, boundary-value, hand-off and learning sections. 24 flag prefixes.
- `00-shared/rulebook/README.md`: the Customer Boundary Map, an index of every rule source by layer and topic. It never restates a rule.
- `00-shared/rulebook/org-context/`: **the governance layer V.0 did not have.** A verified snapshot of the `context/` folder of `wiom-tech/wiom-builder-documents` @ `f619a9f` (2026-10-14) — 168 files, `_archive/` and the top-level `_maintainer/` excluded. It holds the company context and governing objective; the **tier table** (owner ruling, 2026-10-13) that says how far each tier binds; the **eight Customer OS specifications**; the **five code-read workflow models** with per-app interface readings; and terminology at v0.7. V.0 reached all of this by pointer only (`99-reference/superseded/context-pointers.md`). `org-context/SNAPSHOT.md` records provenance and how to re-sync.

**New gates and checks**
- New gates: **Gate L** (the name V1.0 gives V.0's HUMAN LOCK of the specs) and **Gate V** (visual sign-off, only after QA says SHIP). All four gates are **Rukmum's** by default.
- New checks: `customer-wioms-way` gives a **concept values verdict** at C3; the critic checks that concept §L cites its boundaries and does not rest on a leverage rank; `customer-design-qa-agent`'s F-VR check cites the render conformance list, including **VR-C7** (pinned context and bubbles never confused).
- New flags: `SD-` (lens, incl. `SD-BELIEF`), `CB-` (board), `VR-` (render), and `OS-CONFLICT` for a Customer OS rule a design would need changed.

**Corrected**
- The lane count: V.0's README, DECISIONS and walkthrough page still say **18 lanes / 20 prefixes**. It is **19 agent lanes, 8 skill lanes, 24 prefixes**. The walkthrough page rebuild is owed (`99-reference/README.md`).
- `O-NO-COPY-LANE` is retired on customer runs: this builder has a copy owner.

**Unchanged and byte-identical to V.0 / the CSP home**
The vendored canon — problem-diagnosis and its bank, the customer personas, the adoption doctrine, the glossary, the design rules, the writing playbook, the motion doctrine. All 13 verified byte-identical on 2026-10-14 (`_build/check_vendored.sh`, exit 0). The four v0.1 DRAFT doctrines, the evidence folders and the lane contracts are carried unchanged except for the Lane Map block and moved-folder paths.

## Alias table: reading vendored and carried files that keep V.0 names

| V.0 / CSP wording | V1.0 |
|---|---|
| `customer-design-run` / "the orchestrator" / "the operator" | stage-0 matters → `customer-conceptual-design-agent`; stages 1–9 → `customer-implementation-design-agent` |
| stage 0 (diagnose) · stage 0.5 (concept) · stage 1 (persona) | C1 · C3 (+ C4 board) · C2 |
| stages 2 · 3 · 4 · 5 · 6 (journey · hierarchy · ui-elements · motion · spec drafts) | I1 · I2 · I3 · I4 · I5 |
| the 4→5 checkpoints (payment-flows, recharge-understanding) | the **I3→I4** checkpoints — same position, same conditions |
| HUMAN LOCK of the specs, "PAUSED AT STAGE 7" | **Gate L**, "PAUSED AT I7" |
| stages 7 · 8 · 9 (copy · values · QA) | I7 · I9 · I10 |
| the stage-7 chat-key check (`BELIEF_REVIEW.md`) | the **I7 belief gate** — unchanged in substance |
| "stage ≥1" (anything after the concept) | any I-stage or implementation lane (C2 persona may run after Gate D) |
| `DESIGN_RUN_PLAN.md`, "the run plan", "the ledger" | `MISSION_NOTEBOOK.md` (§4 plan · §5 gate log · §6 flag ledger) |
| `customer-design-run` R1–R8 | implementation-design-agent R1–R10 and conceptual-design-agent CR1–CR12; R7 (diagnose first) and R8 (doctrine status) keep their meaning |
| `wiom-design-ux` (in vendored problem-diagnosis §7) | `00-shared/skills/wiom-customer-ux/` |
| "the design-builder `doctrines/` folder" (same place) | `00-shared/rulebook/doctrines/` |
| "the Technician Positioning Principles" (same place) | **not a customer source** — hand off, `O-CSP-SURFACE` |
| `diagnosis-critic-agent` (in vendored problem-diagnosis) | `customer-diagnosis-critic-agent` |
| `skills/<x>/`, `doctrines/`, `evidence/`, `documents/` (V.0 roots) | the V1.0 homes in `MANIFEST.md`'s path map |
| "V1 / V2 / V3" **in org-context** | Agentic Wiom *agency levels*: how much of the arc an agent owns. **In this builder**, V1 = visual designs plus one QA build and its handoff page (I11–I12), V2 = Figma, V3 = production code. The builder's fences win: nothing in org-context grants this builder more authority |

## Decisions awaiting your ruling

`_build/DECISIONS.md` has all twenty with their reasoning. Three were settled with Rukmum on 2026-10-14 (snapshot the org context · she holds all four gates · chat-thread board plus screen frames). The ones still open for **Ashish**:

1. **Terminology precedence** — `Wiom-Operational-Terminology.md` v0.7 says it wins on any word; `glossary.md` Usage Rule 7 carries its own lock ruling. Until he rules, a clash is flagged and neither is picked.
2. **The customer-overlay glossary proposal** (नेट / नेट सेटअप / लगाना) is still DRAFT; strings it would change carry its PC.
3. **§L in `concept-format.md`** — the vendored format file does not list §L. Either the CSP home adds it, or this builder forks the format under a `customer-` name and loses the M5 name exemption for that file.
4. **The four v0.1 DRAFT doctrines** still have empty sitting records. Nothing in V1.0 hardens them.
5. ~~Should V1.0 supersede V.0 as the folder you run?~~ **Ruled by Rukmum, 2026-10-14: yes — merge them.** V.0 is absorbed and no longer a separate folder (`_build/DECISIONS.md` decision 21). Still open: neither is installed into `~/.claude`, so the machine's V.0 lanes remain the live runtime and the runtime-isolation rule still binds.

## Known gaps, declared rather than hidden

- There is **no single "Wiom OS" document.** `Wiom-System-Terminology.md` §6 is explicit: an OS is a governed domain system with a locked specification. In this builder the OS is the rulebook set indexed in `00-shared/rulebook/README.md`, led by `org-context/`.
- **Two Customer OS files contradict their own filenames:** `wiom-cust-closure-os-v3.0-locked-…` and `wiom-cust-recovery-os-v3.0-locked-…` both read **DRAFT** in the header. v2.0 of each is the locked predecessor. Read the header, never the filename (`customer-system-design-lens` SL7).
- **B2I is now v5.1** (1 Jul 2026, AMD-B2I-SI-MINT: the service instance is minted by CM OS at OTP verification and B2I *adopts* it). Earlier customer-side comparison work read v5.0; any reasoning from v5.0 is re-checked.
- **Cross-workflow effects are unchecked.** `org-context/03-interdependence-context/` says "NOT BUILT. Placeholder only."
- **The `02-` and `04-` context tiers were compiled by agents** and carry their own accuracy warning. Flag a divergence from code; never resolve it silently in either direction.
- **The customer workflow inventory is v0.1 DRAFT with two confidence classes.** ↻ entries inherit the CSP inventory's code-verified profiles; DESIGN-STAGE entries are hypotheses. Designing against a DESIGN-STAGE entry needs a code-truth run or `[ASSUMPTION]` marks on every inherited state.
- **The post-install persona does not exist.** Renewal, pause, closure, transfer and outage moments are U5 extrapolations with zero walkthrough coverage; every post-install brief carries that as `[ASSUMPTION]`.
- **The customer attention doctrine is deliberately a gap map.** Expect `AT-GAP` often; a gap is a finding for the lock authority, never a licence to freestyle.
- **Customer-app motion has never been audited** against the LOCKED motion doctrine, which binds "the Wiom Android apps".
- **The Design System is a pointer, not a copy.** The render template's token block and the four font files live at the DS home; a drift is `VR-TOKEN-STALE`, a missing font is `VR-FONT-FALLBACK` — logged, never silent.
- **The walkthrough page is stale twice over** and is owed a rebuild (`99-reference/README.md`).
- **The customer app has no mock flavour.** I11 builds `qaDebug`, which runs against the QA backend, so a screen or chat state that needs server-side state, a QA number or a payment is captured only through the app team's QA fixtures and with the decider's say-so; otherwise I12 lists it as blocked (`customer-apk-handoff`, "The customer app, as the kit meets it").
- **No shipped baseline.** The CSP builder's I1b (`SHIPPED_BASELINE.md`, 2026-10-30: designs start from the shipped screen) is not in this builder, so I11 checks its build against the accepted package and the branch's diff instead of a baseline capture.
- **The visuals are review visuals**: approximate shapes, exact tokens. The DS component skills remain the authority.
- **V1.0 is not installed** into `~/.claude`, and neither is V.0's successor state. Installing is a separate decision.
