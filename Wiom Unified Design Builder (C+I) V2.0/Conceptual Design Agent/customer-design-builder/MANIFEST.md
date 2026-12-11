# Wiom Customer Design Builder V1.0 (C+I) — manifest

**Assembled:** 2026-10-14 · **Owner/maintainer:** Rukmum (Design) · **Lock authority for doctrines:** Ashish Agrawal · **DS owner:** Abhishek Garg · **Customer OS owners:** Satyam (architecture authority), Adit Goel (consolidation)
**Status:** v1.0 DRAFT — nothing here is locked. **291 files** — the only builder folder in the repo.
**What this is:** the complete CUSTOMER design system, split into a **Conceptual** agent and an **Implementation** agent over one **shared** layer, in one self-contained folder — **the only builder folder in the repo.** Built from `Wiom Customer Design Builder V.0` following the architecture of the CSP team's `Wiom Design Builder V1.0 (C+I)`, then **absorbed V.0 entirely** (decision 21). V.0's complete tree remains in git history at `c5a3975` and tag `merge-ready-1`.
**To USE it:** hand Claude the prompt in [`RUN_PROMPT.md`](RUN_PROMPT.md) with this folder's path and a problem statement.

> **Single document home.** `github.com/rukmumvatsalya/wiom-customer-design-builder` is the working repo; the CSP repo receives tagged snapshots of this folder and never edits it. The CSP builder remains the single home for everything CSP/technician — nothing here duplicates it except deliberately vendored canon (`_build/VENDORED.md`) and the `org-context/` snapshot (`00-shared/rulebook/org-context/SNAPSHOT.md`).
> Architecture rule (locked, inherited): **doctrine = skill · judgment = agent · verification = independent agent · procedure = skill.**
> Partition rule: an item is **shared only when both agents' procedures call it** — see `00-shared/README.md`.

## Root — 4 files

| File | What it is for |
|---|---|
| `README.md` | What V1.0 is, the flow, the folder map, what changed from V.0, **the alias table**, the open rulings, the declared gaps |
| `MANIFEST.md` | This file: every item, its reason, and the **path map** from V.0 |
| `RUN_PROMPT.md` | The ready prompt — paste it with this folder's path and a problem |
| `CHANGELOG.md` | Every edit from V.0, with its reason |

## `_build/` — 8 files, the build record

| File | What it is for |
|---|---|
| `DECISIONS.md` | 20 decisions: V.0's eight amended, three settled with Rukmum 2026-10-14, nine reversible, plus the five open questions for Ashish |
| `LANE_MAP_CANON.md` | The canonical Lane Map — **edit here first**, mirror everywhere in the same change. 33 lane rows, a Home column, and a mirror-check script |
| `VENDORED.md` | The 13 byte-identical CSP files, their sources, the M5 name exemption, and the three accepted drifts of reference |
| `check_vendored.sh` | The drift gate. `sh _build/check_vendored.sh <path to CSP "Wiom Design Builder V.0">` — exit 0 = no drift |
| `VERIFICATION.md` | The consistency checks run on this assembly, and their results |
| `inv-part-A.md` · `inv-part-B.md` · `inv-part-C.md` | Carried unchanged from V.0: the build inventory of **that** assembly. They describe V.0's layout and were deliberately not re-pathed — history, not procedure |

## `00-shared/` — 190 files, what both agents call

`README.md` explains the partition rule and how to change a shared item.

### `00-shared/agents/` — 2 lanes

| Lane | Why shared |
|---|---|
| `customer-code-truth-agent.md` | the concept uses it for existing capabilities (C1, C3), the design for feasibility and real chat states (any I-stage) |
| `customer-wioms-way.md` | it gives the concept a values verdict (C3) and the design a values scorecard (I9); its W-10 pass gates ship of customer-read values |

### `00-shared/skills/` — 12 files

- **`mission-notebook/SKILL.md`** (new) — the one `MISSION_NOTEBOOK.md` per run: sections, writers, gate-log line formats, the flag ledger, **24 prefixes**, statuses, the starter template. Replaces V.0's `DESIGN_RUN_PLAN.md`.
- **`wiom-customer-ux/`** — the UX doctrine home, read by both agents (11 files):
  - **VENDORED canon** (owner Ashish; edits go through the CSP home): `customer-adoption-doctrine.md` — the LOCKED Product Doctrine v1.0, ten doctrines, four Access barriers, Journey Architecture v2.0, **First Recharge = acquisition event**; THE governing document of this builder, loaded on every run · `glossary.md` (140+ terms incl. **Usage Rule 7**: रिचार्ज on customer surfaces, रिन्यूअल never) · `design-rules.md` · `writing-playbook.md`.
  - `SKILL.md` — Wiom UX philosophy for the customer app.
  - `glossary-customer-overlay-PROPOSAL.md` — **DRAFT**, awaiting Ashish (नेट / नेट सेटअप / लगाना). Advisory until locked; strings it would change carry its PC.
  - `chat-copy-guidelines.md` — **v0.1 DRAFT**: chat = belief stabilization, never sales; the three permitted jobs; hard exclusions; pinned-context precedence; the 5-point checklist; the four chat states.
  - `recharge-belief-model.md` — **v0.1 DRAFT**: the day/week/month paradigm, anchor avoidance, total-for-duration framing, the teaching boundary.
  - `workflow-inventory.md` + `workflow-inventory-data.json` — **the customer map, v0.1 DRAFT**: ~22 workflows in two confidence classes (↻ code-verified, inherited from the CSP inventory @ `bbca195`; DESIGN-STAGE, not verified against code), each with its cross-app handoff edge.
  - `workflow-funnel-doctrine.md` — **the customer extract, v0.1 DRAFT**: rows carry their own sources' statuses; §9 and the sitting record are EMPTY (they belong to Ashish).

### `00-shared/rulebook/` — 175 files

- **`README.md`** (new) — **the Customer Boundary Map.** An index of every rule source by layer and topic, quoting each source's own status. Layer 1 shared Wiom context · Layer 2a **the Customer OS specifications** · 2b customer principles and personas · 2c this builder's doctrines · 2d workflows · 2e terms · 2f code · 2g the visual system · Layer 3 the stage guides. Plus "What the rulebook does NOT have" and four **unruled tensions**, flagged not resolved.
- **`org-context/`** (new — 169 files) — the governance layer V.0 reached only by pointer. A verified snapshot of the `context/` folder of `wiom-tech/wiom-builder-documents` @ **`f619a9f`** (2026-10-14), `_archive/` and the top-level `_maintainer/` excluded per that set's own instruction. **Never edited here.** `SNAPSHOT.md` holds provenance, scope, how it differs from the CSP snapshot, and how to re-sync.
  - `context-index.md` — the **tier table** (owner ruling 2026-10-13: how far each tier binds), load order, precedence.
  - `organisation/` (3) — `WIOM_ORG_CONTEXT.md` (belief, governing objective §3, boundaries §11), the source-conflict register, the start checklist.
  - `00-global-context/` (6) — company context (the **hard limits**, §5/§7), market, strategic tradeoffs (the **settled positions**), platform overview, and the two terminology files at **v0.7**.
  - `01-solution-context/` (6) — `10-Wiom-Systems-Thinking.md` (the leverage method; only §7 binds), Customer and CSP OS Principles (§9 / §11 bind), the two business personas (§6 binds), evidence principles (§4 binds).
  - `02-os-context/` (21) — **`02-customer-os/` (8): the Customer OS specifications** (Relationship-State v2.0, Continuity v2.0, Customer Management v2.1, B2I v5.1, ARR v2.0, SQ Driver v2.0 — LOCKED; Closure v3.0 and Recovery v3.0 — **headed DRAFT despite `locked` filenames**) · `01-csp-os/` (13), read only to understand a cross-app hand-off.
  - `03-interdependence-context/` (1) — a README that says **"NOT BUILT. Placeholder only."**
  - `04-workflow-context/` (130) — `USING-WORKFLOW-CONTEXT.md` (a reading procedure written for the conceptual-design stage) + five workflows **as the code runs them**: booking-fee-to-address, address-to-install, recharge-to-isp-renewal, service-task-to-resolution, netbox-recovery. Each: `00-core.md` with a **problem router**, `01-actions.md`, `02-lifecycles.md` (exact code values), a terminology file, `steps/`, and `_maintainer/` with the per-app **interface readings** citing the customer app's Kotlin `file:line`.
- **`doctrines/`** (5) — this builder's own, all **v0.1 DRAFT with empty sitting records**, carried unchanged from V.0: `Payment_Flows_Doctrine` · `Recharge_Belief_Doctrine` · `Belief_Stabilization_Doctrine` · `Customer_Attention_Framework` (deliberately a GAP map) · `SHARED_LOCKED_DOCTRINES.md` (the pointer list to locked canon homed elsewhere).

## `01-conceptual-design-agent/` — 29 files

`README.md` is the agent card. See it for stages, gates and what it hands off.

| Item | Role |
|---|---|
| `skills/customer-conceptual-design-agent/SKILL.md` | **the agent** — C0–C5, Gates D and C, the notebook, the hand-off. Load this to start |
| `skills/customer-conceptual-design-agent/two-concepts.md` | **new 2026-10-26** — the two-concept overlay on vendored problem-diagnosis: pair, format, Gate C C-1–C-7, R12, Phase B per pair, withdrawal, promotion |
| `skills/customer-conceptual-design-agent/comparison-format.md` | **new 2026-10-26** — format of `CONCEPT_COMPARISON.md` (CSP builder's, + a belief-effect row) |
| `skills/customer-conceptual-design-agent/paircheck.py` | **new 2026-10-26** — checks the pair, `--gate`, `--promoted`; byte-identical to the CSP builder's |
| `skills/problem-diagnosis/` (7 files) | C1 + C3. **VENDORED byte-identical** — bank v1.0, owner Ashish. Questions change only through the CSP home's channel (bank owner approval → bankcheck → CHANGELOG → mirror); this copy is re-vendored after, never edited first |
| `skills/customer-persona-brief/SKILL.md` + `references/customer-personas.md` (vendored) | C2. The canon is the two buying-decision shapes (Ramesh/Sunil). **Standing gap:** post-install moments — renewal, pause, closure, transfer, outage — are U5 extrapolations with zero walkthrough coverage; every post-install brief carries that as `[ASSUMPTION]` |
| `skills/customer-system-design-lens/SKILL.md` | C3 — concept **§L**, seven lenses, the Customer OS gate, flags `SD-` |
| `skills/customer-jtbd-proof/SKILL.md` + `proof-format.md` + `proofcheck.py` | **new 2026-10-26** — C3, per concept: the JTBD proof and its systems paradigm, flags `JP-` (proposed); `proofcheck.py` byte-identical to the CSP builder's |
| `skills/customer-leading-metric-proof/SKILL.md` + `metrics-format.md` + `metriccheck.py` | **new 2026-10-26 (second change)** — C3, per concept: leading metrics and the proof they move first, flags `LM-` (proposed); `metriccheck.py` byte-identical to the CSP builder's |
| `skills/customer-concept-gap-finder/SKILL.md` + `gaps-format.md` + `gapcheck.py` | **new 2026-10-26** — C3, per concept, cold: coverage map and ranked gaps, flags `CG-` (proposed); `gapcheck.py` byte-identical to the CSP builder's |
| `skills/customer-concept-board/SKILL.md` + `template.html` | C4 — `CONCEPT_BOARD.html`, v1.1: both concepts side by side, each with its proof, leading metrics, gaps and belief section, flags `CB-` |
| `agents/customer-diagnosis-critic-agent.md` | independent cold read before Gates D and C; in CONCEPT mode also checks §L |
| `agents/customer-insight-agent.md` | evidence: VoC, tickets, chat reports, funnels. Flags `VI-` |
| `agents/customer-copy-audit-agent.md` | evidence: the **shipped** app's Hindi+English copy corpus, cited key + `file:line` @ commit. Flags `LC-`. Also a standalone sweep (shortcut 4) |

## `02-implementation-design-agent/` — 34 files

`README.md` is the agent card. See it for the stage table, the checkpoints, the belief gate and Gates L and V.

| Item | Role |
|---|---|
| `skills/customer-implementation-design-agent/SKILL.md` | **the agent** — I0–I12, the I3→I4 checkpoints, the I7 belief gate, Gates L and V, the Design Package, then the build (I11) and its handoff page (I12) |
| `skills/customer-visual-render/SKILL.md` + `frame-template.html` | I6 and I8 — a **chat-thread board** per chat state (pinned context apart from the bubble ladder) plus 360×720 screen frames. Flags `VR-`; conformance VR-C1–VR-C7 |
| `skills/customer-apk-handoff/SKILL.md` | **new 2026-11-03** — I12: the engineering handoff page made from the I11 APK, and its Markdown review file (2026-11-13); also standalone on any handed-over customer-app APK. The CSP builder's `apk-handoff`, adapted: "The customer app, as the kit meets it" (no mock flavour, `qaDebug`, QA test data, chat states, SDUI, both languages) and a customer H-R4 |
| `skills/customer-apk-handoff/kit/**` (4 files) + `reference/handoff-format.md` | **new 2026-11-03** — `capture.py`, `apk_truth.py`, `build_handoff.py`, `template.html` and the format reference, **byte-identical to the CSP builder's** |
| `skills/customer-apk-handoff/examples/diwali-2026/**` (4 files) | **new 2026-11-03** — the CSP builder's worked run, byte-identical, carried as the format's one complete example |
| `skills/customer-apk-handoff/examples/customer-new-connection/**` (3 files) | **new 2026-11-03** — the customer app's setup and first screens in Hindi and English, run on a `qaDebug` build (parity PASS) |
| `skills/wiom-motion/SKILL.md` | I4 — motion doctrine **v1.0 LOCKED** (Ashish, Aug 26 2026), **VENDORED**, + §9 Motion Spec procedure. It binds "the Wiom Android apps"; **customer-app shipped motion has not been audited against it** |
| `skills/wiom-ds-design-lens/README.md` | **POINTER, deliberately not a copy.** The DS design lens is built and homed in the CSP builder from `github.com/abhishekgarg-wiom/wiom-design-system` (owner Abhishek Garg). Forking it here would create a second stale truth |
| `agents/` — 16 lanes | journey · hierarchy · ui-elements · **payment-flows** · **recharge-understanding** · **belief-stabilization** · spec-author · copy (CUSTOMER register, Hindi and its English sibling since v1.1; chat keys governed by `BELIEF_REVIEW.md` §4) · **copy-critic** (English cold read before OUTPUT, C40) · language · attention (expect `AT-GAP`) · comms · measurement (First Recharge = the acquisition event) · ds-steward · design-qa · **ui-builder** (I11, new 2026-11-03: the CSP builder's `ui-builder` body with a customer call point and the Lane Map) |

## `90-later-versions/` — 2 files, parked

`v2-figma/skills/wiom-figma/README.md` (pointer) · `README.md`. `v3-code/README.md` was removed on 2026-11-03, when ui-builder became I11. **Never loaded in V1**, even where a governed file names them. In this builder V1 = visual designs plus one QA build and its handoff page (I11–I12), V2 = Figma, V3 = production code — not the Agentic Wiom agency levels of the same names.

## `99-reference/` — 24 files, records not procedure

`documents/` the walkthrough page (**stale twice over**, rebuild owed) + `RULES_PRINCIPLES_GUARDRAILS.md` (the derived index of all 202 rules) · `evidence/` five precedent folders + `data-notes/` (funnel denominators, pre-booking chat-data traps — the only two the Boundary Map cites) · `superseded/`: `context-pointers.md` (V.0's pointer table, replaced by the snapshot) and `customer-design-run-SKILL-v0.md` (**V.0's single-pipeline procedure**, carried in at the merge with a header marking it unrunnable — it is what every "V.0 wording" row of the alias table refers to).

---

## Path map — V.0 → V1.0

Read any carried or vendored file's V.0 path through this table. **Never edit a vendored file to fix a path** (`README.md` alias table).

| V.0 path | V1.0 path |
|---|---|
| `skills/customer-design-run/SKILL.md` | **split**: `01-…/skills/customer-conceptual-design-agent/SKILL.md` + `02-…/skills/customer-implementation-design-agent/SKILL.md` |
| `skills/problem-diagnosis/*` | `01-conceptual-design-agent/skills/problem-diagnosis/*` |
| `skills/customer-persona-brief/*` | `01-conceptual-design-agent/skills/customer-persona-brief/*` |
| `skills/wiom-customer-ux/*` | `00-shared/skills/wiom-customer-ux/*` |
| `skills/wiom-motion/*` | `02-implementation-design-agent/skills/wiom-motion/*` |
| `skills/wiom-ds-design-lens/*` | `02-implementation-design-agent/skills/wiom-ds-design-lens/*` |
| `skills/wiom-figma/*` | `90-later-versions/v2-figma/skills/wiom-figma/*` |
| `doctrines/*` | `00-shared/rulebook/doctrines/*` |
| `agents/customer-code-truth-agent.md`, `agents/customer-wioms-way.md` | `00-shared/agents/` |
| `agents/customer-diagnosis-critic-agent.md`, `…-insight-agent.md`, `…-copy-audit-agent.md` | `01-conceptual-design-agent/agents/` |
| `agents/<the other 14>` | `02-implementation-design-agent/agents/` |
| `documents/wiom-customer-design-lanes*.html` | `99-reference/documents/` |
| `documents/context-pointers.md` | `99-reference/superseded/` — superseded by `00-shared/rulebook/org-context/` |
| `evidence/*` | `99-reference/evidence/*` |
| `_build/*` | `_build/*` (`DECISIONS`, `LANE_MAP_CANON`, `VENDORED`, `check_vendored.sh`, `VERIFICATION` rewritten; `inv-part-A|B|C` carried unchanged) |
| `skills/customer-design-run/SKILL.md` | `99-reference/superseded/customer-design-run-SKILL-v0.md` — **unrunnable**, kept so old stage numbers and rule IDs resolve |
| `design-runs/*` | **the repo root** `design-runs/` — outside the builder, where this builder's own rule puts a run directory |
| `DESIGN_RUN_PLAN.md` (per run) | `MISSION_NOTEBOOK.md` (per run) — format: `00-shared/skills/mission-notebook/SKILL.md` |
| (no V.0 equivalent) | `00-shared/rulebook/README.md` · `00-shared/rulebook/org-context/` · the three new skill lanes |

## Reviewed, deliberately NOT included

- **The full Wiom Design System** (code included) — engineering canon, owner Abhishek Garg, shipped from the DS repo. Reached through the pointer in `02`; forking it would create a second stale truth.
- **The CSP-side lanes, personas, attention doctrines and workflow entries** — the CSP builder is their single home. This system reaches them through the Lane Map's hand-off row and the inventory's cross-app edges.
- **The CSP OS specifications beyond the snapshot** — `org-context/02-os-context/01-csp-os/` is carried because it came with the snapshot, but it is **not a customer lane's rule source**.
- **`context/_maintainer/` and every `_archive/`** — the context set's own instruction is "Never load anything under `_archive/` or `_maintainer/`". The per-workflow `_maintainer/` folders **were** kept, because their interface readings and provenance are what a customer design run needs; they are read as compiled evidence, not as rules.
- **App repo clones, one-off HTML prototypes, Figma snapshots** — working files, not system pieces; the evidence READMEs point at them where rules cite them.
- **`figma-analyst`** — a parked lane that lives in the CSP builder and is not forked here (`90-later-versions/README.md`). `ui-builder` was on this list until 2026-11-03, when it came in as `customer-ui-builder` for I11.
