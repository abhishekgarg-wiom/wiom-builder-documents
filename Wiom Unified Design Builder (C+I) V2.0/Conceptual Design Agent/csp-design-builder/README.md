# Wiom Builder (Concept+Implementation) V1.0

**Status:** v1.0 DRAFT, awaiting Ashish Agrawal's lock · **Built:** 2026-09-28 from `Wiom Design Builder V.0`. V.0 is left untouched and was verified byte-identical before and after.
**To run it:** paste [`RUN_PROMPT.md`](RUN_PROMPT.md) to Claude with this folder's path and a problem statement.

V.0 was one pipeline. V1.0 splits it into **two agents** that work in sequence, over **one shared layer**:

1. **Conceptual Design Agent.** It decides how the solution should work, using Wiom's rules, principles, guardrails and operating doctrines. It shows the result as words, flows and diagrams (the concept board) and aligns it with the owner. It ends at `CONCEPT CONFIRMED`, then starts the next agent.
2. **Implementation Design Agent.** It turns the confirmed concept into a design with the V.0 design lanes (journey, hierarchy, components, motion, specs, copy, values, QA). It shows the design as **visuals**. Once the decider accepts them, it has the design built as a mock-flavour APK from the CSP app repo, `wiom-tech/wiom-csp-app-apr09` at `master` (I11), and publishes the engineering handoff page made from that APK, with a Markdown review file of the same content (I12, `apk-handoff`), so the page shows exactly what the build does. The page opens with an interactive prototype: the APK's own screens, as captured, tapped through the way the app works.

Figma files come in **V2**, once visual designs are consistently satisfactory. Production app code comes in **V3**, when technology teams add their build agents. Figma is parked in `90-later-versions/`; the mock build moved out of it into I11 on 2026-11-03.

## The flow

```mermaid
flowchart LR
  P([Owner brings a problem]) --> C0
  subgraph CDA["01 · Conceptual Design Agent"]
    C0[C0 Intake] --> C1[C1 Diagnose] --> GD{{Gate D<br/>diagnosis confirmed}}
    GD --> C2[C2 Persona] --> C3[C3 System design<br/>directions · lens · checks · values]
    C3 --> C4[C4 Concept board<br/>words · flows · diagrams] --> GC{{Gate C<br/>concept confirmed}}
    GC --> C5[C5 Hand-off]
  end
  subgraph IDA["02 · Implementation Design Agent"]
    I0[I0 Entry check] --> I1[I1 Journey] --> I2[I2 Hierarchy] --> I3[I3 UI elements] --> I4[I4 Motion] --> I5[I5 Spec drafts]
    I5 --> I6[I6 Visuals — structure] --> GL{{Gate L<br/>specs locked}}
    GL --> I7[I7 Copy] --> I8[I8 Visuals — final] --> I9[I9 Values] --> I10[I10 QA] --> GV{{Gate V<br/>visual sign-off}}
    GV --> I11[I11 Build — mock APK] --> I12[I12 APK handoff page]
  end
  C5 --> I0
  I1 -. concept found wrong .-> C3
  GV --> V2([V2: Figma — parked])
  I12 --> V3([V3: production code — tech teams])
```

Both agents write one **mission notebook** per run: `MISSION_NOTEBOOK.md` in `design-runs/<problem-slug>/`. Both check their work against the same **rulebook** (`00-shared/rulebook/README.md`).

## How V1.0 maps to the V1 guide

The guide ("Wiom · One problem, one mission") describes a seven-step problem-solving arc.

| Guide step | V1.0 |
|---|---|
| 1 Observe · 2 Prioritise · 3 Define the problem | **People own these in V1.** The Conceptual Design Agent's C1 is where the owner states the accepted problem and confirms it (Gate D). The agent asks, challenges and records; the answers are the owner's. Evidence lanes help: insight-agent and code-truth-agent. |
| 4 Conceptual / system design | **Conceptual Design Agent** (C2–C5). The persona shapes the mechanism. The system-design lens adds first principles, leverage points, the objective check and the boundary check. The concept board is shown for alignment. |
| 5 Implementation design + code | **Implementation Design Agent** (I0–I12): the design to Gate V, then a mock-flavour APK (I11) and its handoff page made from the APK (I12). Production code is V3. |
| 6 Release safely · 7 Measure and learn | Outside V1. measurement-agent still specs *what proves it* before ship (I-stages). |
| "One rulebook, a guide for each step" | **Layer 1**, the shared Wiom context (belief, governing objective, hard limits, settled positions, terminology), is in `../../../context/organisation/` and `00-global-context/`. **Layer 2**, system knowledge, holds the OS rules (the Customer and CSP OS principles in `org-context/01-solution-context/`), the personas, attention, escalation and workflow context, and `00-shared/skills/wiom-design-ux/`. **Layer 3**, the stage guides, is the two agents' procedures. |
| "One mission notebook" | `00-shared/skills/mission-notebook/`: one notebook per run, written by both agents. |
| "A separate reviewer checks" | diagnosis-critic-agent checks the concept; design-qa-agent checks the design. |

## Folder map

```
README.md · MANIFEST.md · RUN_PROMPT.md · CHANGELOG.md
00-shared/                         used by BOTH agents — one home each
  agents/        code-truth-agent · wioms-way
  skills/        mission-notebook (new) · wiom-design-ux (UX doctrine, glossary, customer adoption doctrine, workflow inventory + doctrine)
  rulebook/      README = Boundary Map (new) · ORG-CONTEXT.md (where the org-context layer lives: ../../../context/, live) · wiom-context/personas/ · attention/ · escalation/
01-conceptual-design-agent/
  skills/        conceptual-design-agent (new — the agent) · problem-diagnosis · persona-brief · system-design-lens (new) · jtbd-proof (new, Oct 26) · leading-metric-proof (new, Oct 26) · concept-gap-finder (new, Oct 26) · concept-board (new)
  agents/        diagnosis-critic-agent · insight-agent
02-implementation-design-agent/
  skills/        implementation-design-agent (new — the agent) · visual-render (new) · wiom-motion · wiom-design-system (vendored) · wiom-design-ui
  agents/        journey · hierarchy · ui-elements · spec-author · copy (Hindi and its English sibling) · copy-critic · language · attention · comms · measurement · ds-steward · design-qa
90-later-versions/   v2-figma (wiom-figma, figma-analyst) · on-hold (wiom-ds-design-lens)
99-reference/        evidence/renewal-success-share · documents (briefs, insight report, the V.0 lanes page)
```

**The partition rule.** An item is shared only when the procedures of *both* agents call it. Being named in the Lane Map does not count. Otherwise it lives with the one agent that calls it. The first two lines below are shared for that reason; the last three are not:
- code-truth-agent: the concept uses it for existing capabilities, the design for feasibility.
- wioms-way: it gives the concept a values verdict, and the design a values scorecard.
- attention-agent, comms-agent, language-agent and measurement-agent sit in 02. They are barred before `CONCEPT CONFIRMED`; the concept reads their doctrines, which are shared, not the lanes.
- insight-agent sits in 01. It is an evidence lane for the diagnosis.
- persona-brief sits in 01. It now runs before the concept. The persona canon it reads is shared.

`MANIFEST.md` lists every file and its reason.

## The two agents are skills, and you are their operator

V.0 locked this architecture rule: *doctrine = skill · judgment = agent · verification = independent agent · procedure = skill*. V.0 had already folded its orchestrator agent into the `design-run` skill. The reason was that an orchestrator has to talk to the human mid-run, for interviews, gates and locks, and a subagent cannot. V1.0 keeps the rule. So the **Conceptual Design Agent** and the **Implementation Design Agent** are each a procedure skill. The session that loads one *is* that agent, and it launches the judgment lanes as subagents.

⚠️ **Runtime isolation.** This folder is not installed. The machine's `~/.claude/agents/` and `~/.claude/skills/` still hold the **V.0** lanes under the same names. When you run V1.0, launch each lane as a general-purpose subagent with the V1.0 file as its instructions. Never use the installed subagent type of the same name. `RUN_PROMPT.md` says this too.

## What changed from V.0

`CHANGELOG.md` lists every edit.

**The split**
- `design-run` is split in two: stage 0 goes to `conceptual-design-agent`, and stages 1–9 go to `implementation-design-agent`. Meaning is unchanged; names are adapted.
- **Persona moved before the concept** (V.0 stage 1 is now C2). The guide says to "use the persona to choose the right mechanism". Implementation lanes check their work against the persona brief.

**New files**
- `system-design-lens`: first principles, Wiom's own "twelve places to intervene" (`10-Wiom-Systems-Thinking.md`), persona fit, the governing-objective check and the boundary check against the rulebook. The boundary check includes the CSP OS four-test gate for CSP-facing directions and the Customer OS binding rules for customer-facing ones. It writes concept §L.
- `concept-board`: the two concepts as one page of words, flows and diagrams for alignment, side by side.
- **Two concepts (2026-10-26, DRAFT).** C3 writes two genuinely different concepts, A and B, each complete; the decider confirms one at Gate C and only that one is promoted to `SOLUTION_CONCEPT.md`, so implementation is unchanged (`problem-diagnosis/concept-format.md`, "Two concepts"; `comparison-format.md`; `paircheck.py`).
- `jtbd-proof` (2026-10-26): per concept, the proof that it does each JTBD — and which systems-thinking paradigm it works through: the failure signature (`10-Wiom-Systems-Thinking.md` §2), the leverage point it enters at, the loop it closes. Every link has evidence or a labelled assumption, a falsifier and a sensor; `proofcheck.py` enforces the format.
- `leading-metric-proof` (2026-10-26): per concept, one primary leading metric on the functional JTBD's chain (at most two secondary), each defined exactly and proved — from the JTBD proof's links — to move the good way before the impact metric does, with a counter-metric, a falsifier and eight stress tests drawn from Wiom's evidence principles; Gate C condition C-7; `metriccheck.py` enforces the format. It defines what to read; measurement-agent still designs the instrument.
- `concept-gap-finder` (2026-10-26): per concept, a cold, adversarial scan run as an independent subagent — a coverage map of everything the concept owes, and ranked gaps from a closed list of classes, highlighted on the board; `gapcheck.py` enforces the format. It finds; it never fixes.
- `visual-render`: review visuals of every screen and state. There are two passes: structure with intent labels before the specs lock, and final with the resolved Hindi strings.
- `mission-notebook`: the notebook replaces V.0's `DESIGN_RUN_PLAN.md`. It adds the guide's objective, boundary-value, hand-off and learning sections.
- `rulebook/README.md`: the Boundary Map, an index of every rule source by layer and topic. It never restates a rule.
- `../../../context/` (the org-context layer): **the "OS of Wiom"**. It is the `context/` folder of this repo, read live at the commit the run records (ruled 2026-10-21; `00-shared/rulebook/ORG-CONTEXT.md`). Archives (`_archive/`) are never read. It holds:
  - `WIOM_ORG_CONTEXT.md` (belief, governing objective, boundaries for Agentic Wiom V1–V3);
  - the source-conflict register;
  - the company context, strategic tradeoffs and terminology;
  - the Customer and CSP OS principles;
  - `10-Wiom-Systems-Thinking.md`, Wiom's own "twelve places to intervene", which the system-design lens now uses.

  V.0 did not have this layer; the team added it to the repo after V.0 was cut. `00-shared/rulebook/ORG-CONTEXT.md` says where it lives and what a run records.

**New gates and checks**
- New gates: **Gate L** (the name V1.0 gives V.0's human lock of the specs) and **Gate V** (visual sign-off, only after QA says SHIP).
- New checks:
  - wioms-way gives a **concept values verdict** at C3;
  - diagnosis-critic-agent checks that concept §L cites its boundaries;
  - design-qa-agent gains **F-VR**, which checks the visuals against the specs.

**Parked, deduplicated and corrected**
- **Parked:** Figma (`wiom-figma`, `figma-analyst`) for V2; `wiom-ds-design-lens`, which was already on hold. Code (`ui-builder`) was parked for V3 until 2026-11-03, when it became the I11 mock build.
- **Deduplicated:** V.0 held three byte-identical duplicates. They are the customer persona, the escalation policy spec and the S0 measurement brief. Each now has one home. The empty `wiom-terminology.md` was not carried, because `glossary.md` is the terminology home.
- **Moved out of the active rulebook** into `99-reference/documents/superseded/`:
  - `wiom-company-context.md`: it was the customer adoption doctrine under another name, differing by one routing line. The doctrine in `wiom-design-ux` is its one home.
  - `design-philosophies-capture-aug31.txt`: it turned out to be a saved Google sign-in page with no document content, so the V.0 capture had failed.
- **Corrected:** the V.0 snapshot of `copy-agent.md` still pointed at the retired CSP persona v1.0. V1.0 applies the Sep 14 2026 LOCKED ruling, CSP persona v2.0, which was already in the runtime copy.
- **Governed files are byte-identical to V.0:** doctrines, the question bank, the workflow inventory and doctrine, the motion doctrine, the design system and the evidence.

## Alias table: reading governed files that keep V.0 names

| V.0 wording | V1.0 |
|---|---|
| `design-run` / "the orchestrator" / "the operator" | stage-0 matters → `conceptual-design-agent`; stages 1–9 → `implementation-design-agent` |
| stage 0 (diagnose, Phase A) · stage 0.5 (concept, Phase B) · stage 1 (persona) | C1 · C3 (+ C4 board) · C2 |
| stages 2 · 3 · 4 · 5 · 6 (journey · hierarchy · ui-elements · motion · spec drafts) | I1 · I2 · I3 · I4 · I5 |
| HUMAN LOCK of the specs, "PAUSED AT STAGE 7" | Gate L, "PAUSED AT I7" |
| stages 7 · 8 · 9 (copy · values · QA) | I7 · I9 · I10 |
| "stage ≥1" (anything after the concept) | any I-stage or implementation lane (C2 persona may run after Gate D) |
| `DESIGN_RUN_PLAN.md`, "the run plan", "the ledger" | `MISSION_NOTEBOOK.md` (§4 plan · §5 gate log · §6 flag ledger) |
| `~/.claude/agents/<x>.md`, `~/.claude/skills/<x>/`, `Wiom Design Builder V.0/…` | the V1.0 home in `MANIFEST.md`'s path map |
| "V1 / V2 / V3" **in org-context and the guide** | Agentic Wiom *agency levels*: how much of the arc an agent owns. **In this builder**, V1 = visual designs plus one mock build and its handoff page (I11–I12), V2 = Figma, V3 = production code. The builder's fences win: nothing in org-context grants this builder more authority. |

## Decisions awaiting your ruling

V1.0 made these choices so it could be built. Each is reversible. None is locked until you say so.

1. **Two agents as operator skills**, not installable subagents. The alternative is a subagent pair, but a subagent cannot run interviews or gates.
2. **Persona moves before the concept** (C2), and problem-diagnosis R2 is amended so persona may run after Gate D.
3. **wioms-way checks the concept at C3.** The check is advisory: a ❌ is shown to the decider before Gate C.
4. **insight-agent is conceptual only.** Its post-launch "is it landing?" use belongs to guide step 7, outside V1.
5. **attention-agent, comms-agent, language-agent and measurement-agent stay implementation lanes**, as V.0 R7 barred them before the concept. The concept reads their doctrines, not the lanes.
6. **V1's "visual" output is HTML review visuals.** They are phone frames drawn from the specs with DS tokens: not Figma and not app code. A structure pass comes before the specs lock, and a final pass with strings after. **What engineering receives is different:** the I12 handoff page, which opens with an interactive prototype whose screens are captures of the I11 APK (added 2026-11-03), and its review file `handoff/handoff.md` (added 2026-11-13).
7. **Gate V needs QA SHIP.** Visuals from a HOLD package cannot be accepted.
8. **The concept board and the visuals follow your V1 guide's visual language** (ink, purple and teal). The visuals themselves use the Wiom DS tokens.
9. **Leverage points are method, not doctrine.** The lens uses Wiom's own adaptation (`org-context/01-solution-context/10-Wiom-Systems-Thinking.md`), not a generic list. A rank never decides alone (guide: "A high leverage-point rank alone is not proof").
10. **Parked items stay byte-identical** and may carry V.0 paths until they are activated.
11. **The org/OS context is read live from the repo's `context/`** (ruled 2026-10-21, Ashish Agrawal; until then V1.0 carried a snapshot at `df0c678a`, which could fall behind). Every mission still records the commit it read (`00-shared/rulebook/ORG-CONTEXT.md`).
12. **Terminology precedence is unruled.** `org-context/.../Wiom-Operational-Terminology.md` says it "wins on any word", while the design lanes' Hindi UI-term home is `glossary.md` (language-agent). Until you rule, a clash is flagged, never resolved by an agent.
13. **The two files moved to `99-reference/documents/superseded/`**: confirm, or say if you want either restored.
14. **The two CSP persona sources disagree** (found while integrating; flagged, not resolved):
    - `org-context/.../13-CSP-Persona.md` §6 retires "the older house names", while the LOCKED `csp-personas.md` v2.0 uses "Annu Bhaiya" as the house name.
    - `csp-personas.md` has the CSP collecting recharge cash at doorsteps, while 13 §2/§6 put collection with Wiom.

    Until you rule, persona-brief records both as `P-CONFLICT`.
15. **Status versus precedence.** `org-context/context-index.md` gives precedence to "hard limits" and "settled positions" that sit in working-draft files. The Boundary Map treats DRAFT sources as context, not obligation. V1.0 follows context-index *inside* org-context and flags any clash. Rule whether those hard limits bind.
16. **Reused concepts must meet V1.0.** Reusing an earlier concept (exemption (b)) returns the run to C2/C3 when that concept lacks the persona brief, §L or the values check. This applies to any earlier run, V.0 or V1.0, and the decider re-confirms at Gate C.
17. **No wording at concept stage.** The guide says to "test early wording when understanding is central to the concept". V1.0 keeps problem-diagnosis R9, so the concept writes no strings. Instead, C3 raises `O-EARLY-WORDING`, naming what the user must understand. Implementation then runs language-agent before the specs are drafted (I5), and the structure visuals are reviewed with that in view at Gate L. If you want real wording probes at concept stage, that needs a rule change.
18. **Gate L stamping.** Once the lock authority says the specs are locked, the operator writes the `LOCKED v<n> by <name>, <time>` stamp on line 1 of each spec file. That records the lock; it does not decide it. This follows the renewal run's precedent (`99-reference/evidence/renewal-success-share/DESIGN_RUN_PLAN.md` §5f). Without it, copy-agent aborts on "unlocked" specs.
19. **Accepting a design with copy pending.** Gate V may accept a design whose copy is still pending. It is then recorded as `DESIGN ACCEPTED (V1, COPY PENDING)`, and V2 (Figma) may not start from it. The alternative is to make Gate V wait for Gate L and copy.
20. **"At least three directions" versus "don't manufacture options".** problem-diagnosis requires at least three genuinely different directions. `WIOM_ORG_CONTEXT.md` §9 says "Do not manufacture three options merely to fill a template". V1.0 keeps the bank's rule. The existing escape stands: a decider's recorded `DX-STANCE` on the critic's breadth finding. Rule if you want the OS wording to win.

## Known gaps, declared rather than hidden

- There is **no single "Wiom OS" document**. The OS is the rulebook set indexed in `00-shared/rulebook/README.md`, led by `org-context/`. The Customer and CSP OS principles there are **working drafts (WIP)**, and each says which of its sections binds. Constitution v2.2 lives in the CSP app repo (read origin/main); it is not copied here.
- The **customer design-philosophy Google Doc was never captured**: the V.0 capture file was a sign-in page. Its content survives as `customer-adoption-doctrine.md`. Re-capture it if the original wording matters.
- **"Does it work for the right roles?"**, the guide's other stage-5 check, also has no dedicated lane or QA check. Examples are CSP owner vs admin vs technician rights, and role-restricted states. It rests on the concept's per-actor steps, the persona brief and the journey states. This is a candidate for V1.x.
- **Neighbouring-flow regression**, the guide's stage-5 check "Did it break any affected neighbouring flow?", has no dedicated lane in V1. It rests on journey-agent inheriting real states from the workflow inventory, plus code-truth-agent. This is a candidate for V1.x.
- **Still DRAFT:**
  - the technician persona;
  - the workflow inventory and the workflow doctrine (both v0.1);
  - problem-diagnosis's proposed bank additions.

  Each binds only as its own status allows.
- The **visuals are review visuals**: approximate shapes, exact tokens. The DS component skills remain the authority.
- **Stale V.0 text found but not changed** (governed or out of V1.0's edit scope; each needs its owner). `CHANGELOG.md` has the full list. Examples:
  - language-agent's English whitelist still includes "Recharge", which the Aug 31 T1 ruling struck.
  - attention-agent points at CSP-repo and `~/Downloads` copies of the attention doctrines, not at the rulebook snapshots.
  - wiom-design-ux's SKILL.md says the workflow files have not been through a lock sitting, but both now carry the Sep 8 sitting record.
  - ~~The design system has two internal conflicts: dialog/sheet header `type.heading.lg` vs `.md`, and toast gutter 16 vs 8.~~ Resolved 2026-11-20 in the DS repo (PRs #16 and #17): toast 8 dp / 344 wide; dialog and sheet titles `type.heading.md`.
- **V1.0 is not installed** into `~/.claude`. The V.0 runtime is still the live one. Installing V1.0 would replace it, so it is a separate decision.
