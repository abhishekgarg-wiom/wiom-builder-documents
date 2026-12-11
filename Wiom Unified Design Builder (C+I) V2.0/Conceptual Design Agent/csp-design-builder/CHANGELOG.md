# CHANGELOG — Wiom Builder (Concept+Implementation) V1.0

Every change V1.0 makes relative to `Wiom Design Builder V.0` (`~/.claude/Wiom Design Builder V.0/`, untouched). Paths are relative to this folder. File-level provenance for every file is in `MANIFEST.md`.

## 2026-12-11 — Copy agent writes English; add the CSP copy critic (Draft)

Requested 2026-12-11 by Abhishek Garg (design owner): the CSP copy agent writes the English too, checked by a critic, the same change the customer copy agent got the same day. Checked first: copy-agent v1.1 wrote Hindi only ("Does not write English fallbacks"), and a read of the live partner app (3,885 English lines @ `wiom-csp-app-apr09` master `304205395`) found 1,108 lines that need a change, 49 must-fix.

- **copy-agent v1.2**: SKILL 3 english-writing (rules E1–E14: meaning not words; never empty or Hindi, English menu names; partner words not office words; Net-Box / नेट-बॉक्स; customer for the person, connection for the account; sentence case; placeholders and figures kept; fragments read whole; no English-only promise; one name per thing; who does what and exact times; design notes are never copy; no em-dash; examples not exempt). Checks C38–C44, measures 13–14, R18c (ruled terms), output table gains English and Critic columns.
- **Design-owner rulings applied (11 Dec 2026)**: NetBox leaves the Hindi English-whitelist (Hindi says नेट-बॉक्स); कनेक्शन for the person becomes कस्टमर; the renewal status label is रिन्यूअल पेंडिंग / "Renewal pending"; R3b's Title Case rule for short English CTA tokens is retired for sentence case.
- **New `csp-copy-critic-agent`**: reads every English string alone first, then against the Hindi, the screen and the CSP persona lens; PASS / FIX / BLOCK with the misreading and an English-only fix; calibration examples from the partner review.

## 2026-11-19 — Wiom's code repos are allowed sources, read only (Draft)

Requested 2026-11-19 by Ashish Agrawal: every run uses eight Wiom code repos as a read-only reference. Checked first: `RUN_PROMPT.md` allows only this folder and the external sources the Boundary Map names, and the Boundary Map named the three app repos only (one of them `zerobase-customerapp`, the customer app the workflow inventory profiled). The backends, the CSP OS configuration and the chat-message service were not allowed sources.

- **Boundary Map §2e**: the app row now names `wiom-tech/wiom-csp-app-apr09`, `wiom-tech/customer-app-kotlin` and `wiom-tech/Technician-App` (`zerobase-customerapp` kept only for the inventory's citations). New rows: the backends `customer-java`, `booking-service-java`, `user-registry-java`; `csp-os-yaml`; `message-orchestrator-service`. A note under the table gives the rules: a clone fetched at the run's start, the commit recorded, code cited as repo, file and commit; never changed, except I11's build branch in the app's own repo, never pushed; a change needed in another repo is a flag naming it, never made or faked in the UI; code backs or disproves a belief, never replaces evidence from people.
- **code-truth-agent**, Method "Repos": names all eight repos, with the CSP app as primary, and the same read-only rules.
- **`RUN_PROMPT.md` step 6**: a bullet on Wiom's code repos.

## 2026-11-13 — I12: the interactive prototype is named everywhere and checked by the build (Draft)

Requested 2026-11-13 by Ashish Agrawal: the artifact the Implementation Design Agent produces should have an interactive prototype whose screens are the same as inside the APK. Checked first: it was already here. Since 2026-11-03 the handoff page has opened with a prototype made of the APK's captures, with a tap target for each recorded tap (`apk-handoff` H-R1, `kit/template.html`). Two things were missing. The run prompts and READMEs never named it. And the build did not check it: a captured screen left out of `prototype.order` vanished from the prototype while the parity report still said "shown as its capture".

- **The build checks the prototype.** `kit/build_handoff.py` stops when `prototype.start` or `prototype.order` names a screen that was not captured. The parity report fails when a captured screen is left out of the prototype, and has a new Prototype block: the screen it opens on, how many captured screens it holds, the number of tap targets, the screens reached by tapping through from the first screen, and the screens that open from the screen list only. The review file's "At a glance" carries one line of the same. The page itself is unchanged.
- **`apk-handoff/SKILL.md`**: a paragraph on the prototype up front; H2 "Capture the moves, not only the screens" (a tap between two captured screens is a flow step with `from` and `tap`, so it becomes a tap target); H5 (every captured screen in the prototype's list); H6 (walk the prototype from its first screen, read the parity report's Prototype lines); H-R1 (the page opens with the prototype, and every captured screen is in it).
- **`reference/handoff-format.md`**: `start` and `order` are described; the `from` row says what a link becomes in the prototype; "What the build writes".
- **Named in the procedure and the prompts**: implementation-design-agent (I12, R8), `RUN_PROMPT.md` step 7, `README.md`, `02-implementation-design-agent/README.md`.
- **Tested** on the Diwali handoff of 2026-11-03: the page came out byte-identical to the published one, parity PASS, 3 screens, 2 tap targets, all 3 reached by tapping from the first screen. A copy with one screen left out of `order` gave parity FAIL; a copy with an unknown `start` or `order` id did not build.
- **Lane Map rows not changed**: they already say "a prototype made of emulator captures of that APK".

## 2026-11-13 — I11 names the app repo; I12 writes a review file (Draft)

Requested 2026-11-13 by Ashish Agrawal: whenever anyone runs the Implementation Design Agent, it builds the APK from the app's own repo, and from that APK makes the artifact and a `.md` file for review. Checked first: I11 and I12 were already here (2026-11-03), but I11 said only "the app repo to clone", and I12 wrote a page with no Markdown copy to review.

- **I11 names its source.** The app repo is `https://github.com/wiom-tech/wiom-csp-app-apr09`, branch `master`. That is the default branch; the repo also has a `main`, which is never the base. ui-builder clones it fresh for the run, or fetches first, and cuts the build branch from the tip of `origin/master`. It builds `./gradlew assembleMockDebug`. `BUILD_REPORT.md` opens with the repo, the base branch and the commit. A design for another app (the Technician App) has no source named: the operator asks the owner. Changed: implementation-design-agent ("I11 — build", scope fence, stages table, R8, description), `ui-builder.md` call point.
- **I12 writes the review file.** `kit/build_handoff.py` now also writes `handoff.md` beside `handoff.html`: the page's header, sources, sections, gaps, checklist and questions as Markdown, with a link to each capture, from the same `handoff.json`, capture folder and truth file. A third argument, the published page's link, puts the link in the review file and changes nothing in the page. Changed: `apk-handoff/SKILL.md` (description, kit table, H0, H6, H7, H-R5), `reference/handoff-format.md` ("What the build writes"), implementation-design-agent (I12, stages table, final assembly, hand-off).
- **mission-notebook §4**: `BUILT APK …` now carries the app repo and the base branch and commit; `HANDOFF PUBLISHED …` carries the review file.
- **READMEs, run prompt, manifest**: builder `README.md`, `02-implementation-design-agent/README.md`, `RUN_PROMPT.md` step 7, `MANIFEST.md` rows.
- **Tested** on the Diwali handoff of 2026-11-03: the page came out byte-identical to the published one, parity PASS, and `handoff.md` carried all 10 sections (3 captured and 3 blocked screens, 13 gaps, 23 checklist items, 8 questions).
- **Lane Map rows not changed**: they stay true as written.

## 2026-11-03 — I11 build and I12 APK handoff (Draft)

Requested 2026-11-03 (design.3@wiom.in): every implementation run should end with the solution as an APK and an engineering handoff page made from that APK, with an interactive prototype and the build details, so the page and the build cannot disagree. Why: Vikash's Diwali ₹200 banner arrived as a spec, an HTML page and an APK that disagreed in four places (browser vs in-app WebView, the FPN banner's position, the offer URL, screenshots from another build). A page drawn from the spec would have handed engineering the wrong build.

- **New skill `apk-handoff`** (`02-implementation-design-agent/skills/apk-handoff/`): `SKILL.md` (H0–H7, hard rules H-R1–H-R5); `kit/capture.py` drives the APK on a read-only emulator and records each screen's PNG, UI dump and every transition's tapped bounds; `kit/apk_truth.py` reads identity, activities, label keys, Wiom tokens, URLs and intents from the manifest and a jadx decompile; `kit/build_handoff.py` + `kit/template.html` build one self-contained page and a parity report; `reference/handoff-format.md`; `examples/diwali-2026/`. The prototype is made only of captures; a screen the capture cannot reach is listed as blocked, never drawn. Runs as I12, and on its own on any handed-over APK.
- **ui-builder activated** from `90-later-versions/v3-code/` to `02-implementation-design-agent/agents/ui-builder.md` (git mv) as the I11 lane, per `90-later-versions/README.md` "How to activate". Its body gains a V1.0 call-point note; the rest is unchanged. `v3-code/` is gone; production build lanes stay V3.
- **implementation-design-agent**: description, mission and scope fence (app code only at I11, in a standalone clone, mock flavour); stages table rows I11 and I12; new "I11 / I12" rules (baseline row-by-row check moved here from the old "if the owner asks for a build" bullet, COPY PENDING builds show keys, no build environment → `PAUSED AT I11`, findings go back to I11 or the owning lane); final assembly and hand-off include the APK and the page; new hard rule R8 (the handoff is made from the build).
- **mission-notebook §4**: line formats `BUILT APK …`, `PAUSED AT I11 …`, `HANDOFF PUBLISHED …`.
- **Lane Map**: the ui-builder row (now `02 · I11`) and a new apk-handoff row, and the implementation-design-agent row (I0–I12), in all 15 carriers.
- **READMEs and run prompt**: builder `README.md` (flow, guide stage 5, parked list, V1/V2/V3 terms, ruling 6), `02-implementation-design-agent/README.md`, `90-later-versions/README.md`, `RUN_PROMPT.md` step 7; `MANIFEST.md` rows.
- **Tested** on Vikash's `wiom-csp-mock-diwali.apk` (com.wiom.csp.mock 1.1.69-mock) against Mukul Yadav's PRD v0.7.1: 3 screens captured (FPN overlay, offer page in Chrome, the page after “समझ गया”), 3 blocked with logged reasons (the mock build's live IVR call returns 401 and logs out), parity PASS. Published: https://claude.ai/artifact/L62ATCKPFtB7G6fnZnxjNi
- **Not changed:** `customer-design-builder/`, a synced copy of Rukmum's repo; the customer side needs the same change there.

## 2026-10-26 (later) — leading-metric proof (Draft)

Requested and confirmed by Ashish Agrawal (2026-10-26): a skill that derives leading metrics from the problem statement and the proposed concept and proves they will be impacted and improve, for both builders; shown on the walkthrough page and confirmed before wiring.

- **New skill `leading-metric-proof`** (`01-conceptual-design-agent/skills/leading-metric-proof/`: `SKILL.md`, `metrics-format.md`, `metriccheck.py`). Per concept, `LEADING_METRICS_<X>.md`: the lagging metric quoted from DIAGNOSIS §S3; candidates from the JTBD proof's sensors; one primary leading metric on the functional chain and at most two secondary, each defined exactly (numerator, denominator, cohort, window, good direction, source, baseline) and proved to move — Change → Response → Metric → Lag, each with evidence — with a counter-metric, a falsifier, a lagging check and eight stress tests (M-2 to M-4 and M-7 from `15-Wiom-Evidence-Principles-WIP.md`); verdicts WILL MOVE · EXPECTED TO MOVE · CANNOT SHOW. Sizes only with a source; never event names or stop-lines.
- **C3 order** (problem-diagnosis §7 step 5): checks → values → JTBD proof → **leading metrics (5d)** → gap scan (5e) → comparison (5f); conceptual-design-agent C3 steps 7–11 renumbered.
- **Gate C condition C-7** (problem-diagnosis §4): the leading-metrics file is current and its primary metric is not CANNOT SHOW, or the decider accepted that (`DX-STANCE-LM-F`). `paircheck.py --gate` checks it; `paircheck.py` treats the file as a companion.
- **diagnosis-critic-agent DC-C15**; **concept-gap-finder** CG-MEASURE reads the file; **concept-board** section X.4b per concept, and `LM-` flags in X.12; **comparison** §P2 row; concept-format companions and record-only hand-off.
- **Lane Map**: the new row in all 15 carriers. **Proposals for the lock:** `LM-` PROPOSED in the mission-notebook registry and design-qa X5; measurement-agent reads the chosen concept's `LEADING_METRICS_<X>.md` and designs the instrument, never redefines the metric.
- **Tested** on the synthetic run: `metriccheck.py` passes a well-formed file and catches 17 seeded defects; `paircheck.py --gate` fails C-7 without a stance and passes with one.

## 2026-10-26 — two concepts, a JTBD proof and a gap finder (Draft, conceptual segment only)

Requested by Ashish Agrawal (2026-10-26): in the conceptual solution, create two different concepts instead of one; add a skill that proves how a concept solves the JTBDs and which systems-thinking paradigm it works through; add a skill that finds and highlights a concept's gaps. The proof's shape borrows from harness engineering (each JTBD a bounded contract with a completion criterion; a sensor on every link; rules both written and mechanically enforced; a receipt; a failure changes the system, not the test).

- **Two concepts.** C3 writes `SOLUTION_CONCEPT_A.md` and `_B.md`, each complete per concept-format, and `CONCEPT_COMPARISON.md` (new `problem-diagnosis/comparison-format.md`). The pair must differ in mechanism, and in leverage point, actor or realisation; UI-only variants count as one. Shared sections (header `Built on`/`Decider`, carried risks, §2, §3, the §L table) are word for word in both files. One concept only under `DX-SINGLE-CONCEPT`, with reasons. The decider confirms one at Gate C; it is **promoted** to `SOLUTION_CONCEPT.md` (and its values check to `CONCEPT_VALUES_CHECK.md`), so every file the Implementation Design Agent reads keeps its name and shape. New `problem-diagnosis/paircheck.py` checks the pair and the promotion.
- **New skill `jtbd-proof`** (`skills/jtbd-proof/`: `SKILL.md`, `proof-format.md`, `proofcheck.py`). Per concept, `JTBD_PROOF_<X>.md`: the system today as a causal-loop chart; the **systems paradigm** — a closed key SP-0…SP-7 over the rows of `10-Wiom-Systems-Thinking.md` §2 (where the failure lives), checked against the leverage point the concept enters at (§L) and each point's §4 "Fails when"; one contract per JTBD with must-be-true conditions written before the concept is read, each failing condition carried through Change → Response → Outcome with evidence classes, a falsifier and a sensor; seven stress tests (persona moment, nobody acts, JTBD conflict, push or pull, effort moved or removed, objective guard, delay); verdicts PROVEN · PROVEN ON ASSUMPTIONS · NOT PROVEN, with a receipt. Retry cap: two revision rounds per flag, then the decider.
- **New skill `concept-gap-finder`** (`skills/concept-gap-finder/`: `SKILL.md`, `gaps-format.md`, `gapcheck.py`). Per concept, run cold as an independent subagent: `CONCEPT_GAPS_<X>.md` with a coverage map built from the diagnosis and persona (every JTBD part, final root cause, actor and hand-off, fear, constraint, guardrail — ✅ ⚠️ ❌), gaps from 13 closed classes with severity CRITICAL · MAJOR · MINOR, each with consequence, a testable "closes when" and its authority, and highlights for the board. Finds, never fixes.
- **Gate C** (problem-diagnosis §4): C-1–C-3 now hold per concept offered; new C-5 (the chosen concept's proof passes; functional JTBD not NOT PROVEN; emotional/social only by `DX-STANCE-JP-…`) and C-6 (no open CRITICAL gap; every open MAJOR gap closed or accepted as `DX-STANCE-CG-…`). The gate question names a concept. New hard rule **R12 — two concepts, one choice**; R11 notes that runs confirmed before the pair rule are not STALE.
- **Phase B** (problem-diagnosis §7) is now 11 steps: directions and lens → choose the pair → write both → concept checks per concept → prove → scan cold → compare → present and settle → Gate C → iterate.
- **conceptual-design-agent**: C3 table and steps, wioms-way and concept-gap-finder launches, C4 inputs, Gate C promotion (`APPLIED concept promotion` line), C5 freeze list and hand-off fields, amendment rules for the pair, CR1 (R1–R12), new CR10 (checks before eyes) and CR11 (only the promoted concept goes downstream).
- **diagnosis-critic-agent**: CONCEPT mode reads the pair, runs the three checkers, judges DC-C1–C11 per concept, and adds DC-C12 (the pair), DC-C13 (JTBD proof), DC-C14 (gap scan); per-concept and pair verdicts.
- **system-design-lens**: the §L table is shared by both concepts; the closing paragraph becomes "Why this concept holds"; lenses (i)–(ii) are where the pair is tested.
- **concept-board v1.1**: one page with the comparison first, the shared problem, persona and directions, then a full article per concept with its JTBD proof and its gaps highlighted (CRITICAL alert, severity and coverage colours); the self-check now covers three stamps, charts per source file and the highlight list.
- **Lane Map**: rows for `jtbd-proof` and `concept-gap-finder` added, and the problem-diagnosis row updated, in the three 01 carriers (conceptual-design-agent, diagnosis-critic-agent, insight-agent).
- **Record-only revisions** (concept-format, Two concepts): recording a decider's answer, stance or accepted gap, or carrying the proof's assumptions and sensors into §9/§8, bumps the revision but keeps the proof, gap report and comparison current (logged `v<n>.r<k> — record-only` in §G; the checkers read it). **`paircheck.py --gate`** checks C-5 and C-6 for every concept offered before the gate question. A concept is withdrawn only on the decider's word (`<NAME>.WITHDRAWN.v<n>.md`, `DX-SINGLE-CONCEPT`).
- **Cold review applied** (independent subagent, same day): 25 findings (7 high) — promotion vs the comparison stamp, stances making companions stale, who may write ACCEPTED, the functional-JTBD stance, N/A on a stated JTBD, a proof quoting the sibling's leverage cell, withdrawal authority, conditions checked after the choice, verdict holes, shared §2 wording, the paradigm key adding doctrine (now questions citing the file; S-4/S-5 advisory), gap-finder inputs, sensor-less links, example and cross-reference slips. All fixed; Phase B renumbered so "present and settle" stays §7 step 6, the step the bank's section K cites.
- **Tested** on a synthetic run directory (not committed): the checkers pass a well-formed pair, a record-only revision, the gate check, promotion and a withdrawal, and catch 22 seeded proof defects, 13 gap-report defects and 4 pair defects; the board self-check catches a stale stamp, a missing highlight and unsourced text; every edited Mermaid chart renders with Mermaid 11. Not yet run on a live problem.

- **One architecture, two builders.** The three checker scripts (`paircheck.py`, `proofcheck.py`, `gapcheck.py`) are written builder-neutral and are byte-identical in the customer builder, which received the same change the same day.

**Not done — outside the conceptual segment, for the lock sitting**
- The Lane Map copies in the 02 carriers (11 files) and in `00-shared/agents/code-truth-agent.md` do not yet carry the two new rows or the changed problem-diagnosis row.
- `JP-` and `CG-` are proposed prefixes; the registry in `00-shared/skills/mission-notebook/SKILL.md` §5 is changed only by lock (the operator logs the proposal in notebook §10). design-qa-agent's X5 prefix list (02) does not know them yet.
- `00-shared/agents/wioms-way.md` "V1.0 call points" still says "the recommended direction in `SOLUTION_CONCEPT.md`"; the operator names the concept file and output in each launch instead.
- implementation-design-agent's I0 exemption (b) gap test (02) does not know the pair; a reused run is judged as before.
- The question bank is unchanged: K1 and K3 say "the recommended direction", read per concept by problem-diagnosis §7 step 5. A rewording is the bank owner's to make (bank "How to change this bank").
- ~~`customer-design-builder/` is unchanged~~ — superseded the same day: the customer builder got the same architecture in the same change (`../customer-design-builder/CHANGELOG.md`, 2026-10-26), ahead of Rukmum's repo by Ashish's ruling.
- **Drafted for the lock (same day), not locked:** the first four items above, as proposals in place — the three Lane Map rows in the 10 02 agent carriers, `implementation-design-agent/SKILL.md` and `code-truth-agent.md` (the table is now identical in all 15 carriers, modulo each one's bold row); `JP-` and `CG-` rows marked PROPOSED in the mission-notebook §5 registry, and both prefixes in design-qa X5; the wioms-way C3 call point per concept (`SOLUTION_CONCEPT_<X>.md` → `CONCEPT_VALUES_CHECK_<X>.md`, promoted at Gate C); the I0 (b) gap test judging a reused pre-pair run as before (problem-diagnosis R11).

## 2026-10-21 — org-context read live from the repo

- Ruling (Ashish Agrawal, 2026-10-21): the org-context layer is the repo's `context/`, read at `../../../context/` (relative to this folder), not a snapshot.
- Removed `00-shared/rulebook/org-context/` (17 snapshot files at `df0c678a` + `SNAPSHOT.md`). Added `00-shared/rulebook/ORG-CONTEXT.md`.
- Paths updated in: `00-shared/README.md`, `00-shared/rulebook/README.md` (Boundary Map), `00-shared/skills/mission-notebook/SKILL.md`, `01-conceptual-design-agent/README.md`, `conceptual-design-agent/SKILL.md`, `persona-brief/SKILL.md`, `system-design-lens/SKILL.md`, `02-implementation-design-agent/README.md`, `implementation-design-agent/SKILL.md`, `99-reference/README.md`, `MANIFEST.md`, `README.md`, `RUN_PROMPT.md`.
- The Boundary Map's quoted status lines were read at `df0c678a`; each file's own status line governs (`ORG-CONTEXT.md`).

## Addition — 2026-10-14 — design-decision-architecture (Draft)

- **New skill:** `01-conceptual-design-agent/skills/design-decision-architecture/`. It drives Document 2, the Design Decision Architecture commissioned by locked Document 1 ("Wiom Experience Design: Context, Problem and Objective"), using Satyam's brief of 14 Oct 2026 in #ux-priorities. It works by interview: Setup S1–S6, architecture A1–A9, worked example W1–W8, close C1–C4. It has four gates, each confirmed by the decider. Every claim is labelled Settled, Derived or Open. It proposes before it asks, using the Rules & Tradeoffs sheet and both builders.
- **New agent:** `01-conceptual-design-agent/agents/decision-architecture-agent.md`. EVIDENCE mode returns cited proposals, rule mappings and conflicts. CRITIC mode does a cold read before each gate, against a closed list of authorities: Document 1, the brief, the bank and the format.
- **Placement:** this is a separate run from the C0–C5 procedure, so `conceptual-design-agent/SKILL.md` is unchanged. It sits in 01 because its output is conceptual: principles and the reasoning that comes before screens.
- **Not yet done:** the new agent is not in the shared 27-row Lane Map carried by the 13 carrier agents. Adding it needs a coordinated edit to every carrier, which is left for the lock sitting.
- **Governed files untouched.**

## v1.0 DRAFT — 2026-09-28 — awaiting Ashish Agrawal's lock

### Structure
- **Split.** V.0's single pipeline became two operator agents over one shared layer: `01-conceptual-design-agent/` (C0–C5) and `02-implementation-design-agent/` (I0–I10), with `00-shared/` for what both call. Partition rule: shared only when both agents' procedures call an item.
- **`skills/design-run/SKILL.md` not carried — split.** Its stage-0 part → `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md`; its stages 1–9 → `02-implementation-design-agent/skills/implementation-design-agent/SKILL.md` (meaning unchanged, names adapted).
- **Persona moved before the concept** (V.0 stage 1 → C2), per the V1 guide; problem-diagnosis R2 amended so persona-brief may run after DIAGNOSIS CONFIRMED.
- **Lane Map** replaced in all 13 carrier agents (22 V.0 rows → 27 V1.0 rows, with a Home column) and carried by the two agent procedures. Identical in every carrier, modulo the carrier's own bold row.
- **Run plan → mission notebook.** `DESIGN_RUN_PLAN.md` → `MISSION_NOTEBOOK.md` (format: `00-shared/skills/mission-notebook/`).
- **Parked** (byte-identical): `wiom-figma` + `figma-analyst` → `90-later-versions/v2-figma/`; `ui-builder` → `90-later-versions/v3-code/`; `wiom-ds-design-lens` → `90-later-versions/on-hold/`.
- **Deduplicated** (V.0 held byte-identical pairs): `documents/builder-documents/context/user-personas.md` (= customer-personas.md), `documents/builder-documents/builder-project-docs/ESCALATION_POLICY_SPEC_v0.2_DRAFT.md`, `.../ESCALATION_S0_MEASUREMENT_BRIEF.md` — each kept once. `wiom-terminology.md` (0 bytes) not carried.
- **Moved out of the active rulebook** to `99-reference/documents/superseded/`: `wiom-company-context.md` (the customer adoption doctrine with one routing line missing — the doctrine in `wiom-design-ux` is its one home) and `design-philosophies-capture-aug31.txt` (a saved Google sign-in page; the capture had failed).
- **Org/OS context snapshot added:** `00-shared/rulebook/org-context/` = `wiom-tech/wiom-builder-documents` `context/` @ `df0c678a` (2026-09-28), 17 files, archives excluded, each verified against its git blob. Not in V.0 (the repo gained it after V.0 was cut). Provenance: its `SNAPSHOT.md`.
- **Snapshot drift corrected:** V.0's `agents/copy-agent.md` still pointed at the retired CSP persona v1.0; V1.0 applies the Sep 14 2026 LOCKED ruling (v2.0) already in the runtime copy.
- **Frame size corrected during build:** the visual frame follows the design system's fixed 360 × 720 (`wiom-design-foundations/references/spacing.md` §7), not the 360 × 800 first drafted.

### New files

- `README.md`, `MANIFEST.md`, `RUN_PROMPT.md`, `CHANGELOG.md` — root docs.
- `00-shared/README.md` · `00-shared/rulebook/README.md` (Boundary Map) · `00-shared/rulebook/org-context/SNAPSHOT.md` · `00-shared/skills/mission-notebook/SKILL.md`.
- `01-conceptual-design-agent/README.md` · `skills/conceptual-design-agent/SKILL.md` · `skills/system-design-lens/SKILL.md` · `skills/concept-board/SKILL.md` + `template.html`.
- `02-implementation-design-agent/README.md` · `skills/implementation-design-agent/SKILL.md` · `skills/visual-render/SKILL.md` + `frame-template.html`.
- `90-later-versions/README.md` · `99-reference/README.md`.

### Edits to carried files

Only the Lane Map and the edits listed here changed. Line counts come from a diff against the V.0 original and include the Lane Map swap (13 carriers: 22 V.0 rows → 27 V1.0 rows, same table in every carrier). Governed files — doctrines, the question bank, the workflow inventory and doctrine, the motion doctrine, the design system, evidence — are byte-identical to V.0.


**`00-shared/agents/code-truth-agent.md`** ← `agents/code-truth-agent.md` · +32 / −23 lines

- after the opening paragraph under '# Code Truth Agent' (new lines 11-12) — Added one line: '**V1.0 call points:** the Conceptual Design Agent calls you at C1 (diagnosis evidence) and C3 (existing capabilities to reuse; concept-check pre-fills); the Implementation Design Agent calls you in the I-stages (feasibility, journey states, e… *(§9 insight-agent/code-truth-agent entry ('plus, for code-truth, one line naming its call …)*
- ## Method, bullet 'The workflow map is a prior, not an authority.' — `00-shared/skills/wiom-design-ux/workflow-inventory.md` *(§9 item (2) path rewrite per §7 (wiom-design-ux -> 00-shared/skills/); P7)*

**`00-shared/agents/wioms-way.md`** ← `agents/wioms-way.md` · +13 / −4 lines

- new section '## V1.0 call points' inserted after '## What You Are NOT' and before '## Con… — Short section: C3 concept values verdict (Conceptual Design Agent, C3 step 5 of 01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md) -> CONCEPT_VALUES_CHECK.md: 7-pillar table on the recommended direction in SOLUTION_CONCEPT.md read with PERSON… *(§9 wioms-way entry ('add a short "V1.0 call points" section'); §4 C3/I9 rows)*
- ## Your Reference Skills, heading '### 1. Wiom Design UI (`wiom-design-ui`)' — ### 1. Wiom Design UI (`wiom-design-ui`) — V1.0 location: `02-implementation-design-agent/skills/wiom-design-ui/` *(§9 wioms-way entry 'paths' + §9 item (2) per §7)*
- ## Your Reference Skills, heading '### 2. Wiom Design UX (`wiom-design-ux`)' — ### 2. Wiom Design UX (`wiom-design-ux`) — V1.0 location: `00-shared/skills/wiom-design-ux/` *(§9 wioms-way entry 'paths' + §9 item (2) per §7)*
- ## Your Reference Skills, heading '### 3. Wiom's Figma (`wiom-figma`)' — ### 3. Wiom's Figma (`wiom-figma`) — V1.0 location: `90-later-versions/v2-figma/skills/wiom-figma/` — PARKED: not active in V1 (Figma is V2) *(§9 wioms-way entry ('its wiom-figma references point to a parked V2 skill — keep the text…)*
- 'V1.0 call points' section, C3 bullet, last sentence — No screens, no strings: the concept has neither yet. Give no rewrite at C3: for each ⚠️/❌ raise one `W-` flag naming the pillar, what in the direction breaks it, and the owning conceptual lane. *(R-p (C3 bullet: no rewrite, no strings; one W- flag per ⚠️/❌ naming pillar, breakage, own…)*
- 'Your Reference Skills', end of the '**How to use:**' line — ...rather than relying on memory alone. V1.0: instead of calling the `Skill` tool, read these skills' files at the V1.0 locations noted above; never load `wiom-figma` (parked, V2). *(R-p (the same V1.0 note, path authority))*

**`01-conceptual-design-agent/agents/diagnosis-critic-agent.md`** ← `agents/diagnosis-critic-agent.md` · +35 / −25 lines

- frontmatter description — Independent cold-read check of the stage-0 artifacts (C1 diagnosis, C3 concept) of a Wiom design run — *(§9 diagnosis-critic-agent (stage wording) + §6 alias)*
- Inputs — skill folder default — The default is `01-conceptual-design-agent/skills/problem-diagnosis/`. *(§9 diagnosis-critic-agent (skill path) + §7 path map)*
- Checks — CONCEPT mode, new check after DC-C10 — - **DC-C11 System-design lens.** Concept §L exists, with one row per §3 direction, in the format concept-format §L points to (`01-conceptual-design-agent/skills/system-design-lens/SKILL.md`). Each boundary a row names is cited by file and section. No directio… *(§9 diagnosis-critic-agent (CONCEPT mode gains ONE check; next free ID in the DC-C scheme …)*
- Output — "Checks run" line — DC-D1 … DC-D11 (or DC-C1 … DC-C11) — each PASS / FINDING / N/A (reason) *(§9 diagnosis-critic-agent (new check; task instruction: keep its output format consistent))*
- Inputs, new item 6 — 6. In CONCEPT mode, `01-conceptual-design-agent/skills/system-design-lens/SKILL.md` (the skill folder's sibling `../system-design-lens/SKILL.md`). *(R-w)*
- Citable authority, new item 6 — 6. In CONCEPT mode, for DC-C11 only: system-design-lens §3 and its SL- rules: `system-design-lens §3`, `system-design-lens SL2`. *(R-w)*
- DC-C11 — adds: 'Every CSP- or customer-facing direction's row records the test results system-design-lens (v) requires (the four gate tests of `12-Wiom-CSP-OS-Principles-WIP.md` §2; `11-Wiom-Customer-OS-Principles-WIP.md` §9).' and 'a missing test result' joins the PU… *(R-b (DC-C11 extension))*

**`01-conceptual-design-agent/agents/insight-agent.md`** ← `agents/insight-agent.md` · +29 / −22 lines

- Lane Map swap only.

**`01-conceptual-design-agent/skills/persona-brief/SKILL.md`** ← `skills/persona-brief/SKILL.md` · +12 / −6 lines

- frontmatter description — Use at C2 of the Conceptual Design Agent (after DIAGNOSIS CONFIRMED, before the concept), or standalone… *(§9 persona-brief (stage 1 → C2, runs after DIAGNOSIS CONFIRMED, before the concept))*
- intro paragraph, routing sentence — Out-of-lane content routes per the Lane Map in the conceptual-design-agent skill — load the conceptual-design-agent skill (`01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md`) for the owner table when applying this skill standalone. *(§9 persona-brief (routing "per the design-run lane map" → "per the Lane Map in the concep…)*
- Sources 1 — CSP — `00-shared/rulebook/wiom-context/personas/csp-personas.md` *(§9 persona-brief (persona doc paths → 00-shared/rulebook/wiom-context/personas/) + §6 ali…)*
- Sources 1 — Customer — `00-shared/rulebook/wiom-context/personas/customer-personas.md`; … (`00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md`) … Also (in the same persona doc): the two buying-decision shapes… *(§9 persona-brief (persona doc path; customer adoption doctrine path) + §2 (user-personas.…)*
- Sources 1 — Technician — `00-shared/rulebook/wiom-context/personas/technician-personas.md` *(§9 persona-brief (persona doc paths) + §6 alias)*
- Sources 3 — the problem statement — the owner-confirmed `DIAGNOSIS.md` only (C2 runs before the concept exists): its user-impact answers… *(§9 persona-brief (source 3 = confirmed DIAGNOSIS.md only, no concept yet))*
- after the Output code block, before Hard rules (added line) — "Implementation lanes check their work against this brief; a needed change re-enters this lane via the Conceptual Design Agent, and everything downstream goes STALE (implementation-design-agent R4, R5)." *(§9 persona-brief (add one sentence: implementation lanes check against this brief; change…)*

**`01-conceptual-design-agent/skills/problem-diagnosis/SKILL.md`** ← `skills/problem-diagnosis/SKILL.md` · +19 / −17 lines

- frontmatter description — Stage 0 (C1 diagnose, C3 concept) of the conceptual-design-agent. *(§9 item (3) + §6 alias (design-run stage-0 part → conceptual-design-agent; stage 0/Phase …)*
- intro paragraph (line 10) — ...copy strings and motion belong to the Implementation Design Agent's I-stages. *(§9 item (3) + §6 alias (stages 2–9 → I1–I10))*
- §2 Files — independent checker line — diagnosis-critic-agent (`01-conceptual-design-agent/agents/diagnosis-critic-agent.md`) *(§9 problem-diagnosis (critic path) + §7 path map)*
- §2 Files — independent checker line (appended sentence) — Added: "Launch it, and any evidence lane, per the runtime-isolation note in `01-conceptual-design-agent/skills/conceptual-design-agent/SKILL.md`." *(P8 (runtime isolation; cited by pointer per P2). Not in the §9 list; see open_questions)*
- §3 flowchart, Gate D exit — GD -- confirmed --> PB[C2 — persona-brief writes PERSONA_BRIEF.md]\n PB --> B[Phase B — ...] (B node label unchanged) *(§9 problem-diagnosis (hand-off chain C2 persona → C3 …; R2 lets C2 run after DIAGNOSIS CO…)*
- §3 flowchart, Gate C entry and exit — P2 -- yes --> CB[C4 — concept board for the current version]\n CB --> GC{{GATE C …}} … GC -- confirmed --> H([C5 hand-off: Implementation Design Agent]) *(§9 problem-diagnosis (hand-off chain … → C4 board → Gate C → C5 hand-off → Implementation…)*
- §4 The gate turn — Gate C bullet — the current to-be and system flowcharts (rendered where possible: on the C4 concept board, `CONCEPT_BOARD.html` for this version, where the environment can render it), then either… *(§9 problem-diagnosis (Gate C turn shows the concept board where the environment can rende…)*
- §5 Running the interview — Open — Use the run directory the conceptual-design-agent created at C0. *(§9 item (3) + §6 alias (design-run stage-0 part → conceptual-design-agent) + §4 C0)*
- §7 Phase B step 1 — Read the confirmed `DIAGNOSIS.md` and the C2 `PERSONA_BRIEF.md`. Then read… *(§9 problem-diagnosis (Phase B step 1 reads PERSONA_BRIEF.md))*
- §7 Phase B step 1, doctrine list — the attention doctrines in `00-shared/rulebook/attention/` *(§9 item (2) + §7 (doctrines → 00-shared/rulebook/) + §6 alias (design-builder doctrines/ …)*
- §7 Phase B step 3 — **Compare** them on the concept-format §3 columns, and apply the system-design-lens (`01-conceptual-design-agent/skills/system-design-lens/SKILL.md`) to each, writing concept §L. **Recommend**… *(§9 problem-diagnosis (applies the system-design-lens (§L) while generating/comparing dire…)*
- §8 R2, first clause — - do not start any I-stage of the Implementation Design Agent; *(§9 problem-diagnosis (R2 amended so C2 persona may run) + §6 alias ("stage ≥1" → any I-st…)*
- §8 R2, trailing paragraph (appended sentence) — (same sentence, verbatim) + " persona-brief (C2) may run once `DIAGNOSIS CONFIRMED` is in the gate log: a persona is facts about the user, not design." *(§9 problem-diagnosis (R2 amended: persona is facts about the user, not design) + §4 note)*
- §8 R11 — marks everything downstream STALE (implementation-design-agent R4, R5). *(§9 item (3) + §4 (design-run hard rules R1–R7 carry into the implementation procedure))*
- §9 After confirmation — Run directory — Record both confirmations in `MISSION_NOTEBOOK.md`'s gate log too. Copy every `DX-` flag, with its state, into its flag ledger. *(§9 item (3) + §6 alias (DESIGN_RUN_PLAN.md → MISSION_NOTEBOOK.md; design-run ledger → not…)*
- §9 After confirmation — started-by bullet — Started by the conceptual-design-agent: after Gate D, continue at C2 (persona-brief), then C3 (Phase B), C4 (concept board), Gate C, and C5 (hand-off), which initiates the Implementation Design Agent. Started standalone: ask the owner whether to start the Con… *(§9 problem-diagnosis (hand-off now goes to C2 persona → C3 → C4 board → Gate C → C5 hand-…)*
- §10 Changing the questions — mirroring bullet — mirror the change to the V1.0 folder and the repo PR. *(§9 problem-diagnosis ("design-builder folder" → the V1.0 folder; §10 mirroring note → V1.…)*
- §9 'Started standalone' — after Gate D, ask the owner whether to continue under the Conceptual Design Agent. On yes, load... (rest unchanged) *(R-i)*
- §7 Phase B step 1 — attention doctrines read from `00-shared/rulebook/attention/` and `escalation/` (the Alias Table maps V.0 `doctrines/` to all of the rulebook) *(confirmation round, path correction)*

**`01-conceptual-design-agent/skills/problem-diagnosis/concept-format.md`** ← `skills/problem-diagnosis/concept-format.md` · +13 / −6 lines

- intro, "The concept stops where design starts" paragraph — Those belong to the Implementation Design Agent's I-stages, which turn this concept… *(§9 concept-format (change "design-run stages 1–9" wording per §6))*
- Contents list — 12. §11 Deferred directions / 13. §L System-design lens / 14. §12 Design hand-off / 15. §K Concept checks / 16. §F Open flags · §G Gate log *(§9 concept-format (add §L to Contents after §11, before §12))*
- new section between §11 and §12 — ## §L System-design lens — "How each §3 direction would work as a system, and why the recommendation holds, written at C3 while the directions are compared (SKILL §7 step 3). Its format and method live in `01-conceptual-design-agent/skills/system-design-lens/… *(§9 concept-format (short section pointing to system-design-lens for its format, P2; state…)*
- §12 Design hand-off, lead line (added) — "The input to the C5 hand-off (`MISSION_NOTEBOOK.md` §7) and to the Implementation Design Agent." *(§9 concept-format (§12 "Design hand-off" = input to notebook §7 and the Implementation De…)*
- §12 bullet 1 — with the implementation-design-agent Scope rule applied *(§9 concept-format + §6 alias + §4 (scope rule carried into the implementation procedure))*
- §12 bullet 2 — **I-stages to run**, and any skips with their skip rule. *(§9 concept-format ("Design-run stages" wording per §6))*

**`02-implementation-design-agent/agents/attention-agent.md`** ← `agents/attention-agent.md` · +31 / −24 lines

- Doctrine list, item 7 Customer surfaces (line 54) — the Customer Adoption Doctrine (`00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md`, canon *(§9 attention-agent (paths) + §7 (wiom-design-ux → 00-shared/skills/))*
- ## Inputs, "No confirmed concept, no spec." (line 60) — (and `MISSION_NOTEBOOK.md` records no stage-0 exemption), stop and route to the Conceptual Design Agent (implementation-design-agent R7). *(§9 attention-agent (stage/orchestrator/run-plan wording) + §6 aliases (run plan → MISSION…)*

**`02-implementation-design-agent/agents/comms-agent.md`** ← `agents/comms-agent.md` · +31 / −24 lines

- Doctrine list, item 7 Customer campaigns (line 53) — the Customer Adoption Doctrine (`00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md`, locked *(§9 comms-agent (paths) + §7)*
- ## Inputs, "No confirmed concept, no spec." (line 57) — (and `MISSION_NOTEBOOK.md` records no stage-0 exemption), stop and route to the Conceptual Design Agent (implementation-design-agent R7). *(§9 comms-agent (stage/orchestrator/run-plan wording) + §6 aliases + §4 R7)*

**`02-implementation-design-agent/agents/copy-agent.md`** ← `agents/copy-agent.md` · +3 / −3 lines

- Boot Sequence, item 2 (line 33) — 2. CSP Persona doc — `00-shared/rulebook/wiom-context/personas/csp-personas.md`, or the version the human provides at run time (REFERENCE, "Wiom CSP Personas — Annu Bhaiya & Vikas" v2.0 LOCKED Sep 14 2026, supersedes v1.0; historical v1.0 at `/Users/wiom/Desk… *(§9 copy-agent (Sep 14 2026 CSP persona v2.0 ruling, V1.0 path) + §2 known drift note. Thi…)*
- § INPUT build-time input manifest table, CSP Persona row (line 100). This is copy-agent's… — | REFERENCE | CSP Persona — Wiom CSP Personas: Annu Bhaiya & Vikas (MD) | v2.0 LOCKED Sep 14 2026 | — | K0b ABORT | *(§9 copy-agent (Sep 14 2026 CSP persona v2.0 ruling). Byte-identical to the runtime copy's…)*
- Version note (line 14) — confirmed by Ashish Agrawal at the lock sitting, DESIGN_RUN_PLAN.md §11 (the V.0 run plan; V1.0 successor `MISSION_NOTEBOOK.md`), Aug 31 2026. *(§9 copy-agent ("+ run-plan name") and the §6 alias `DESIGN_RUN_PLAN.md` → `MISSION_NOTEBO…)*

**`02-implementation-design-agent/agents/design-qa-agent.md`** ← `agents/design-qa-agent.md` · +43 / −35 lines

- Citable authority, closed list item 1 (line 48) — PLUS the procedure and skill-lane contracts (the `conceptual-design-agent` and `implementation-design-agent` skills, the `problem-diagnosis` skill with its `question-bank.md` and output formats, the `persona-brief`, `system-design-lens`, `concept-board` and `… *(§9 design-qa-agent (closed authority item 1 lists the V1.0 procedure and skill-lane contr…)*
- Inputs paragraph (line 61), first part — The run directory: `MISSION_NOTEBOOK.md`, `DESIGN_PACKAGE.draft.md`, the conceptual-stage files (`DIAGNOSIS.md`, `SOLUTION_CONCEPT.md`, `STAGE0_CRITIQUE.md`, `PERSONA_BRIEF.md`, `CONCEPT_VALUES_CHECK.md`, `CONCEPT_BOARD.html`), the stage files (`JOURNEY_MAP.m… *(§9 design-qa-agent (inputs gain MISSION_NOTEBOOK.md replacing DESIGN_RUN_PLAN.md, CONCEPT…)*
- Inputs paragraph (line 61), after the copy files — `OUTPUT.md` + `LOG.md` if the copy stage ran, `visuals/` (`structure/` and `final/`, each with its `VISUAL_RENDER_LOG.md`) for the render passes that ran, `WIOMS_WAY_SCORECARD.md` — required whenever the notebook shows the values stage ran *(§9 design-qa-agent (inputs gain visuals/) + §6 alias (run plan → notebook))*
- Skip carve-out (line 63) — F-series checks apply only to stages `MISSION_NOTEBOOK.md` lists as run (its §4 stage plan). A stage the notebook lists as skipped or PENDING is N/A citing the notebook line — never a FAIL. A stage the notebook lists as run but whose file is missing is S1. A … *(§9 design-qa-agent (skip carve-out cites the notebook) + §5 (notebook §4 = stage plan and…)*
- F-D header line (line 68) — - F-D (conceptual stages C1–C5). N/A only for implementation-design-agent's exemption (a), cited. *(§9 design-qa-agent (F-D becomes the conceptual-stage check) + §4 (stage-0 exemptions (a)/…)*
- F-D sub-bullet 2 (line 70) — both confirmations appear in the notebook's gate log (§5), **quoting the decider's words**, *(§9(3) + §6 alias (design-run gate log → notebook §5 gate log))*
- F-D sub-bullet 3, timing (line 71) — `DIAGNOSIS CONFIRMED` is timestamped before the C2 persona entry, and both confirmations before the first I-stage or implementation-lane launch entry. A `PERSONA_BRIEF.md` predating `DIAGNOSIS CONFIRMED`, or any I-stage or implementation-lane output predating… *(§9 design-qa-agent (F-D with V1.0 timing: PERSONA_BRIEF.md after DIAGNOSIS CONFIRMED; eve…)*
- F-D sub-bullet 5 'the rest of this check', final clause (line 73) — as-is and to-be flowcharts, both traceability tables with no orphan element, and §L (system-design lens) present as `01-conceptual-design-agent/skills/problem-diagnosis/concept-format.md` §L requires. *(§9 design-qa-agent (F-D: §L present per concept-format))*
- F-series, new bullet inserted after F-C and before F-W (new line 83) — - F-VR (if visuals were rendered — I6 and/or I8): per the `visual-render` skill's own conformance list — every Journey §2 screen × §4 content state has a frame; every Hierarchy slot appears in its frame labelled with its slot-id; no rendered element without a… *(§9 design-qa-agent (ADD F-VR, items verbatim from the spec's list) + §10 visual-render (i…)*
- X5 (line 90) — every DX-/SD-/CB-/P-/J-/H-/U-/M-/SA-/VR-/L-/AT-/CM-/ME-/CD-/VI-/ST-/O-/GAP/PC flag, … appears in the draft package's Open Flags table and the notebook's flag ledger (§6); every scorecard `W-` item appears in the notebook's flag ledger *(§9 design-qa-agent (X5 flag-prefix list gains SD-/CB-/VR-) + §5 flag prefixes + §6 alias …)*
- X8 (line 93) — Stage files marked STALE in the notebook were re-run before this QA. *(§9(3) + §6 alias (run plan → MISSION_NOTEBOOK.md))*
- X10 (line 95) — On the new-screen skip path (I1 skipped, cite the notebook line), … S1, because it needs a concept amendment by the Conceptual Design Agent (implementation-design-agent R7). An open `J-CONCEPT-CONFLICT` is S1 unless the gate log shows a Conceptual Design Agen… *(§9 design-qa-agent (stage numbers per Alias Table incl. X10's 'stage 2 skipped' → I1) + §…)*
- Output format, '## Checks run' line (line 113) — Full F-/X-series list with PASS / FAIL / N/A (+ notebook citation for every N/A). *(§9 design-qa-agent (carve-out cites the notebook) + §6 alias)*
- Hard rules R3 (line 123) — N/A requires a notebook citation. *(§9 design-qa-agent (carve-out cites the notebook) + §6 alias)*
- Citable authority, item 1 (line 48), end of the sentence — ... and the parked lanes (Home `90`) — their declared output formats and hard rules, plus visual-render's §10 conformance list (VR-C1–VR-C6). A skill-lane output is held ... *(Task 1 / spec §9 (design-qa closed authority lists the visual-render contract). visual-re…)*
- Checks, F-VR (line 83) — - F-VR (if visuals were rendered — I6 and/or I8): the `visual-render` skill's own conformance list, VR-C1–VR-C6 (`02-implementation-design-agent/skills/visual-render/SKILL.md` §10), on each rendered pass (`visuals/structure/`, `visuals/final/`). Each failed i… *(Task 1 + P2: cite visual-render §10 by ID and stop restating it. Each old clause maps to …)*
- Checks, X5 (line 91) — every DX-/SD-/CB-/P-/J-/H-/U-/M-/DB-/SA-/VR-/.../O-/GAP/PC flag, every open `W-` from `CONCEPT_VALUES_CHECK.md` (C3), every open diagnosis-critic finding, and every Persona Brief §8 assumption ... ; every scorecard (I9) `W-` item appears in the notebook's fla… *(Task 1. DB- is in the mission-notebook registry (row `DB-`, CARRIED) and in spec §5. The …)*
- F-SA — …present, each stamped DRAFT — NOT LOCKED, or with a LOCKED line-1 stamp matched by a `SoT LOCKED` gate-log line; SC draft… *(R-f)*
- F-VR (end of bullet) — …Each failed item is a FAIL citing its VR-C ID. On the new-screen skip path (I1 skipped, cite the notebook line), VR-C1 covers every `SCREEN_HIERARCHY.md` screen section in place of the Journey §2 screens (visual-render §1). *(R-r (F-VR carve-out))*
- X5 prefix list — DX-/SD-/CB-/P-/J-/H-/U-/M-/SA-/VR-/L-/… (the V.0 set plus SD-/CB-/VR-) *(R-j)*
- X10 — an open J-CONCEPT-CONFLICT clears on an `AMENDMENT ENTRY <C1|C2|C3>` followed by a later `CONCEPT CONFIRMED` *(confirmation round (R-t consistency))*
- F-D exemption (b) — gap test wording: '(any earlier run, V.0 or V1.0)' *(R-i consistency)*

**`02-implementation-design-agent/agents/ds-steward-agent.md`** ← `agents/ds-steward-agent.md` · +30 / −23 lines

- The canon you steward, item 3 The amendment-loop precedent (line 49) — `02-implementation-design-agent/skills/wiom-design-system/clarifications-from-android-v2-rebuild.md`: *(§9 ds-steward-agent (paths) + §7 (wiom-design-system → 02-implementation-design-agent/ski…)*

**`02-implementation-design-agent/agents/hierarchy-agent.md`** ← `agents/hierarchy-agent.md` · +31 / −24 lines

- Inputs, 'No confirmed concept, no hierarchy' paragraph (line 47) — (and `MISSION_NOTEBOOK.md` records no stage-0 exemption), stop and route to the Conceptual Design Agent (implementation-design-agent R7). *(§9 hierarchy-agent (stage/orchestrator/run-plan wording) + §6 alias)*
- Inputs, bullet 1 (line 49) — **When I1 was skipped** (new screen in an existing journey) *(§9 hierarchy-agent (stage wording) + §6 alias (stage 2 journey → I1))*

**`02-implementation-design-agent/agents/journey-agent.md`** ← `agents/journey-agent.md` · +36 / −28 lines

- Inputs, bullet 1 'No confirmed concept, no journey' (line 47) — (and `MISSION_NOTEBOOK.md` records no stage-0 exemption), stop and route to the Conceptual Design Agent (implementation-design-agent R7). *(§9 journey-agent (stage wording: stage 0 → Conceptual Design Agent) + §9(3)/§6 alias (run…)*
- Inputs, bullet 2 'The problem statement' (line 48), opening clause — The problem statement (from the Implementation Design Agent) — from the Conceptual Design Agent's hand-off this is the owner-CONFIRMED *(§9(3) + §6 alias (orchestrator in a stage ≥1 context → implementation-design-agent; stage…)*
- Inputs, bullet 2, J-CONCEPT-CONFLICT sentence (line 48) — the run returns to the Conceptual Design Agent (implementation-design-agent R7); do not silently design around it. *(§9 journey-agent (J-CONCEPT-CONFLICT returns the run to the Conceptual Design Agent) + §4…)*
- Inputs, workflow-inventory bullet (line 51) — **`00-shared/skills/wiom-design-ux/workflow-inventory.md`** *(§9 journey-agent (paths) + §7 path map + P7)*
- Inputs, workflow-funnel-doctrine bullet (line 52) — **`00-shared/skills/wiom-design-ux/workflow-funnel-doctrine.md`** *(§9 journey-agent (paths) + §7 path map + P7)*
- Output format code block, '## 9. Open flags' last line (lines 107–108) — workflow cannot carry (J-CONCEPT-CONFLICT — returns the run to the\nConceptual Design Agent). (wrapped over two lines to keep the code block's width) *(§9 journey-agent (J-CONCEPT-CONFLICT returns the run to the Conceptual Design Agent))*
- frontmatter description — Use at I1, after the CONCEPT CONFIRMED hand-off (confirmed concept + Persona Brief exist), or when the user asks… *(R-k (nothing else changed))*

**`02-implementation-design-agent/agents/language-agent.md`** ← `agents/language-agent.md` · +29 / −22 lines

- Lane Map swap only.

**`02-implementation-design-agent/agents/measurement-agent.md`** ← `agents/measurement-agent.md` · +36 / −29 lines

- Doctrine list, item 6 Customer-app funnels (line 52) — the Customer Adoption Doctrine (`00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md`): *(§9 measurement-agent (paths) + §7)*
- Doctrine list, item 7 The workflow map (line 54) — `00-shared/skills/wiom-design-ux/workflow-inventory.md` *(§9 measurement-agent (paths) + §7)*
- Doctrine list, item 8 The cross-cutting funnel rules (line 55) — `00-shared/skills/wiom-design-ux/workflow-funnel-doctrine.md` §5 *(§9 measurement-agent (paths) + §7)*
- ## Inputs, "No confirmed concept, no spec." (line 59) — (and `MISSION_NOTEBOOK.md` records no stage-0 exemption), stop and route to the Conceptual Design Agent (implementation-design-agent R7). *(§9 measurement-agent (stage/orchestrator/run-plan wording) + §6 aliases + §4 R7)*
- ## Inputs, success-criteria sentence (line 61) — the problem statement's success criteria (from the Conceptual Design Agent's hand-off: `SOLUTION_CONCEPT.md` §8 *(§9 measurement-agent (stage wording) + §6 (stage 0 → conceptual agent). The phrasing mirr…)*
- Output template, heading ## 1b (line 72) — ## 1b. Guardrails (when the conceptual stages ran) *(§9 measurement-agent (stage wording) + §6 (stage 0/0.5 → C1/C3). "conceptual stages" matc…)*
- Output template, §1b note (line 75) — confirms it; the confirmation goes in the notebook's gate log (§5). *(§9 measurement-agent (run-plan wording) + §6 alias (design-run gate log → notebook §5 gat…)*

**`02-implementation-design-agent/agents/spec-author-agent.md`** ← `agents/spec-author-agent.md` · +30 / −23 lines

- Inputs, 'No confirmed concept, no draft' paragraph (line 55) — (and `MISSION_NOTEBOOK.md` records no stage-0 exemption), stop and route to the Conceptual Design Agent (implementation-design-agent R7). A pure-copy change under implementation-design-agent's skip rule adds no key or intent *(§9 spec-author-agent (stage/orchestrator/run-plan wording) + §6 alias + §4 (skip rules ca…)*

**`02-implementation-design-agent/agents/ui-elements-agent.md`** ← `agents/ui-elements-agent.md` · +32 / −25 lines

- Doctrine, authority order item 1 'Installed DS skills' (line 48) — (check `.claude/skills/` and `02-implementation-design-agent/skills/wiom-design-system/skills/{wiom-design-foundations, wiom-compose-layout-rules, components/<name>}/`), load the ones your slots need via the Skill tool (from the V1.0 path: read its `SKILL.md`… *(§9 ui-elements-agent (paths) + §7 DS component/foundation path + task brief ('~/.claude/s…)*
- Doctrine, authority order item 3 (line 50) — 3. `wiom-design-ui` (`02-implementation-design-agent/skills/wiom-design-ui/`) is the older Figma-token reference *(§9 ui-elements-agent (paths) + §7 (wiom-design-ui → 02-implementation-design-agent/skills…)*
- Inputs, 'No confirmed concept, no component spec' paragraph (line 56) — (and `MISSION_NOTEBOOK.md` records no stage-0 exemption), stop and route to the Conceptual Design Agent (implementation-design-agent R7). *(§9 ui-elements-agent (stage/orchestrator/run-plan wording) + §6 alias)*

### Stale V.0 text found and deliberately not changed

These sit in governed files (byte-identical by rule) or outside V1.0's edit scope. Each needs its owner, not a silent fix.

- `01-conceptual-design-agent/skills/problem-diagnosis/question-bank.md` — bank-change route names `~/.claude/...` and the V.0 folder (l.84); pre-fill path `~/.claude/skills/wiom-design-ux/workflow-inventory.md` (l.136); `*Feeds:* … design-run scope rule` (l.178, 394). Resolve via the README alias table. Changing the bank needs the bank owner (its own change route).
- `01-conceptual-design-agent/skills/problem-diagnosis/diagnosis-format.md` — 'The design-run ledger copies all of them' (§7) and 'stage-1 work' (§10) → notebook §6 / any I-stage.
- `01-conceptual-design-agent/skills/problem-diagnosis/concept-format.md` §12 — still lists insight-agent among on-demand lanes for the hand-off (in V1.0 it is a conceptual lane; the implementation procedure routes evidence gaps back instead).
- `02-implementation-design-agent/skills/wiom-motion/SKILL.md` (LOCKED doctrine) — 'design-run operator', 'stage 5', and §8's Figma/ui-builder paths (parked).
- `02-implementation-design-agent/agents/language-agent.md` l.48 — English whitelist still includes 'Recharge', which the Aug 31 2026 sitting (T1) struck for CSP surfaces.
- `02-implementation-design-agent/agents/attention-agent.md` l.48–50 — points at CSP-repo and `~/Downloads` copies of the attention doctrines rather than `00-shared/rulebook/attention/`; its 'A0–A5 intensity ladder' wording may predate the ES0–ES5 rename (unverified).
- `02-implementation-design-agent/agents/ui-elements-agent.md` — 'Toward build' hand-off notes and R7 name Figma/ui-builder lanes that are parked in V1.
- `00-shared/agents/wioms-way.md` — frontmatter still lists `wiom-figma` and Figma/Slack MCP tools; 'two skills' but lists three; references to Chhotu/Sochu; hard-coded tokens that duplicate the DS (a V.0 second copy).
- `00-shared/skills/wiom-design-ux/SKILL.md` — says the workflow doctrine and inventory have not been through a lock sitting; both now carry the Sep 8 2026 sitting record. `workflow-funnel-doctrine.md` §13 opens 'Empty until Ashish sits' though D-9 is filled.
- `00-shared/skills/wiom-design-ux/customer-adoption-doctrine.md` l.5 — reliability-vs-install-speed still an 'OPEN THREAD'; the workflow doctrine records it ruled at T-47 (Sep 8 2026).
- `00-shared/rulebook/attention/attention-framework/` — FEATURE_STATUS/IMPLEMENTATION_PLAN cite v1.3 as 'the locked' doctrine; the consolidated UAF v1.5 §22.1 lock register locks v1.5.
- `00-shared/rulebook/wiom-context/personas/customer-personas.md` — cites PERSONA-FINDINGS.md, which does not exist.
- Design system (vendored, owner Abhishek Garg): `typography.md` names `type.heading.lg` for sheet/dialog headers while wiom-bottomsheet/wiom-dialog use `type.heading.md`; wiom-toast §5 16 dp gutter vs cross-foundation rule 11's 8 dp; `color/core-tokens.md` heading says 11 stroke tokens, lists 13. → ds-steward-agent proposals.
- CSP persona conflict (flagged, README decision 14): `org-context/.../13-CSP-Persona.md` §6 vs the LOCKED `csp-personas.md` v2.0 on house names and on who collects recharge cash.
- Parked files (`90-later-versions/`) keep V.0 paths (`~/.claude/skills/`, `../wiom-design-system/`); `build_lens.py` cannot rebuild the lens where it now sits.
