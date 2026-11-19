# CHANGELOG — Wiom Customer Design Builder V1.0 (C+I)

Every edit from `Wiom Customer Design Builder V.0`, with its reason. **V.0 was not touched**: its 84 files were checksummed before the build and verified unchanged after (`_build/VERIFICATION.md`).

---

## 2026-11-19 — Wiom's code repos are allowed sources, read only (Draft) — same as the CSP builder

Requested 2026-11-19 by Ashish Agrawal: every run uses eight Wiom code repos as a read-only reference. The same change as the CSP builder's of the same date (`wiom-tech/wiom-builder-documents`, `csp-design-builder/CHANGELOG.md`). Checked first: `RUN_PROMPT.md` allows only this folder and the external sources the Boundary Map names, and the Boundary Map named only the customer app and its backend folder. customer-code-truth-agent also reached the CSP and technician apps for cross-app questions.

- **Boundary Map §2f**: new rows for the backends `customer-java`, `booking-service-java` and `user-registry-java`; `message-orchestrator-service`; and the other side of a cross-app wire, `wiom-csp-app-apr09`, `Technician-App` and `csp-os-yaml`. A note under the table gives the rules: a clone fetched at the run's start, the commit recorded, code cited as repo, file and commit; never changed, except I11's build branch in the customer app's repo, never pushed; a change needed in another repo is a flag naming it, never made or faked in the UI; code backs or disproves a belief, never replaces evidence from people.
- **customer-code-truth-agent**, Method "Repos": names the five new repos, with the same read-only rules.
- **`RUN_PROMPT.md` step 6**: a bullet on Wiom's code repos.

## 2026-11-13 — I12: the interactive prototype is named everywhere and checked by the build (Draft) — same as the CSP builder

Requested 2026-11-13 by Ashish Agrawal: the artifact the Implementation Design Agent produces should have an interactive prototype whose screens are the same as inside the APK. The same change as the CSP builder's of the same date (`wiom-tech/wiom-builder-documents`, `csp-design-builder/CHANGELOG.md`). The prototype was already here (2026-11-03): the handoff page opens with one, made of the APK's captures, with a tap target for each recorded tap. The run prompt and READMEs never named it, and the build did not check it.

- **The build checks the prototype.** `kit/build_handoff.py` and `reference/handoff-format.md` are copied again from the CSP home, byte-identical. The build stops when `prototype.start` or `prototype.order` names a screen that was not captured. The parity report fails when a captured screen is left out of the prototype, and has a Prototype block: the screen it opens on, the number of tap targets, and which screens are reached by tapping from the first screen. The page itself is unchanged.
- **`customer-apk-handoff/SKILL.md`**: a paragraph on the prototype up front; H2 "Capture the moves, not only the screens"; H5; H6; H-R1.
- **Named in the procedure and the prompts**: customer-implementation-design-agent (I12, R10), `RUN_PROMPT.md`, `README.md`, `02-implementation-design-agent/README.md`.
- **Lane Map rows not changed**: they already say "a prototype made of emulator captures of that APK".

## 2026-11-13 — I11 names the app repo's branch; I12 writes a review file (Draft) — same as the CSP builder

Requested 2026-11-13 by Ashish Agrawal: whenever anyone runs the Implementation Design Agent, it builds the APK from the app's own repo, and from that APK makes the artifact and a `.md` file for review. The same change as the CSP builder's of the same date (`wiom-tech/wiom-builder-documents`, `csp-design-builder/CHANGELOG.md`).

- **I11 names its source in full.** The app repo is `https://github.com/wiom-tech/customer-app-kotlin`, branch `main`, its default branch. customer-ui-builder clones it fresh for the run, or fetches first, and cuts the build branch from the tip of `origin/main`. `BUILD_REPORT.md` opens with the repo, the base branch and the commit. Changed: customer-implementation-design-agent ("I11 — build", scope fence, stages table, R10, description), `customer-ui-builder.md` call point.
- **I12 writes the review file.** `kit/build_handoff.py` and `reference/handoff-format.md` are copied again from the CSP home, byte-identical: the build now also writes `handoff.md` beside `handoff.html`, the page's content as Markdown, and takes the published page's link as an optional third argument. Changed here: `customer-apk-handoff/SKILL.md` (description, "When it runs", kit table, H0, H6, H7, H-R5), customer-implementation-design-agent (I12, stages table, final assembly, hand-off).
- **mission-notebook §4**: `BUILT APK …` now carries the app repo and the base branch and commit; `HANDOFF PUBLISHED …` carries the review file.
- **READMEs, run prompt, manifest**: `02-implementation-design-agent/README.md`, `RUN_PROMPT.md` step 7, `MANIFEST.md`.
- **Lane Map rows not changed**: they stay true as written.

## 2026-11-03 — I11 build and I12 APK handoff (Draft) — same as the CSP builder

Requested 2026-11-03 (design.3@wiom.in): bring the customer builder to the CSP builder's new I11/I12 stages (`wiom-tech/wiom-builder-documents` PR #94, merge `bdd763b`). Why: a solution's spec, HTML page and APK can disagree (the CSP side's Diwali ₹200 banner did, in four places), and a handoff page drawn from the spec hands engineering the wrong build. So every screen on the handoff page is a capture of the APK, and a screen the capture cannot reach is listed as blocked, never drawn.

- **New skill `customer-apk-handoff`** (`02-…/skills/customer-apk-handoff/`): `SKILL.md` (H0–H7, H-R1–H-R5) is the CSP builder's `apk-handoff` with a new section, "The customer app, as the kit meets it", and a customer H-R4. `kit/` (4 files), `reference/handoff-format.md` and `examples/diwali-2026/` are byte-identical to the CSP builder's. New `examples/customer-new-connection/`: the customer app's setup and first screens in Hindi and English.
- **New agent `customer-ui-builder`** (`02-…/agents/`): the CSP builder's activated `ui-builder` body unchanged, with a customer call point (clone `wiom-tech/customer-app-kotlin`, build `qaDebug -PwiomEnvGate=false`, the app's `CLAUDE.md` binds, event names from `MEASUREMENT_SPEC.md`, never on a phone) and this builder's Lane Map.
- **customer-implementation-design-agent**: description, title, mission and scope fence (app code only at I11); stages table rows I11 and I12; new "I11 / I12" rules; I12 in the skill-lane list and R1; final assembly and hand-off include the APK and the page; new hard rule **R10** (the handoff is made from the build).
- **mission-notebook §4**: line formats `BUILT APK …`, `PAUSED AT I11 …`, `HANDOFF PUBLISHED …`; the starter plan comment adds I11 and I12.
- **Lane Map**: canon first, then all carriers. The implementation row says I0–I12; the parked `ui-builder | 90 · V3` row becomes `customer-ui-builder | 02 · I11`; new `customer-apk-handoff` row. 22 carriers (the new agent is one), 35 piped rows each.
- **Docs**: root `README.md` (intro, flow, folder map, new files, alias table R1–R10 and V1/V2/V3, two declared gaps), `02-…/README.md`, `90-later-versions/README.md`, `00-shared/rulebook/README.md`, `RUN_PROMPT.md` step 10, `MANIFEST.md` (rows, and section counts brought up to date: 291 files, `01` 29, `02` 34, `90` 2), `_build/DECISIONS.md` decisions 22–26. `90-later-versions/v3-code/README.md` removed.
- **Customer-only adjustments** (DECISIONS 22–26): customer names; `qaDebug` in place of a mock flavour, because the app has none and every flavour carries the production package; a check against the package and the branch's diff in place of the CSP builder's shipped baseline (I1b), which this builder does not have; QA numbers and sandbox payments only with the decider's say-so, never an admin token; chat states, SDUI sources and both languages captured; the kit returns no label keys and an empty token block on this app, and the skill says where to read them instead.
- **Tested** on 3 Nov 2026: `customer-app-kotlin` @ `be7d3d6` built with `./gradlew assembleQaDebug -PwiomEnvGate=false` (`wiom-qa-debug-2026_11_03-qa-3116.apk`, com.i2e1.wiom_gold); `apk_truth.py` returned identity, 21 activities, 0 label keys and an empty token block; the starting flow captured 3 screens with 4 links on the read-only `Wiom_Test` AVD; `build_handoff.py` built the page with parity PASS. Not published: it was a kit check, not a handoff.
- **Not changed:** every vendored file; `customer-visual-render` (its VR-R3, "not an engineering hand-off", still holds). **Owed:** `99-reference/documents/RULES_PRINCIPLES_GUARDRAILS.md` and its published page, already stale since 2026-10-26, now also lack R10 and the I11/I12 scope fence; a regeneration, never a hand-edit.

## 2026-10-26 (later) — leading-metric proof (Draft) — same as the CSP builder

Requested and confirmed by Ashish Agrawal (2026-10-26): a skill that derives leading metrics from the problem statement and the proposed concept and proves they will be impacted and improve, for both builders. The CSP builder gained `leading-metric-proof` in the same change (`wiom-tech/wiom-builder-documents`, `Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/`).

- **New skill `customer-leading-metric-proof`** (`01-…/skills/customer-leading-metric-proof/`: `SKILL.md`, `metrics-format.md`, `metriccheck.py` byte-identical to the CSP builder's). Per concept, `LEADING_METRICS_<X>.md`: the lagging metric quoted from DIAGNOSIS §S3; candidates from the JTBD proof's sensors; one primary leading metric on the functional chain, anchored to the customer milestone spine (First Recharge is the acquisition event — Customer Adoption Doctrine §4, Doctrine 8), and at most two secondary, each defined exactly and proved to move — Change → Response → Metric → Lag, each with evidence — with a counter-metric, a falsifier, a lagging check and eight stress tests; verdicts WILL MOVE · EXPECTED TO MOVE · CANNOT SHOW. Sizes only with a source; never event names or stop-lines.
- **`two-concepts.md`**: companions and record-only hand-off (§3); Gate C condition **C-7** (§4) — the primary metric is not CANNOT SHOW, or the decider accepted that (`DX-STANCE-LM-F`); R12; Phase B step 5 now (d) leading metrics → (e) gap scan → (f) comparison, and step 6 shows the primary metric; §8 runs four checks; §9 single mode. `paircheck.py` (byte-identical) checks C-5 to C-7 with `--gate`.
- **customer-conceptual-design-agent**: Adds row, Lane Map row, C3 table, steps 7–11 renumbered, `LM-` flags, C4 inputs and alignment turn, Gate C, C5 hand-off and freeze, amendment step 5, CR11.
- **customer-diagnosis-critic-agent DC-C15**; **customer-concept-gap-finder** reads the file (CG-MEASURE); **customer-jtbd-proof** When; **customer-concept-board** section X.4b and `LM-` in X.12; **comparison-format** §P2 row.
- **Lane Map**: canon first, then the new row in all 21 carriers (34 piped rows each). **Proposals for the lock:** `LM-` PROPOSED in the mission-notebook registry and customer-design-qa X5; customer-measurement-agent reads the chosen concept's `LEADING_METRICS_<X>.md` and designs the instrument, never redefines the metric.
- **Not changed:** every vendored file.

## 2026-10-26 — two concepts, a JTBD proof and a gap finder (Draft) — same architecture as the CSP builder

Requested by Ashish Agrawal (2026-10-26): the CSP and customer builders must share one conceptual architecture. The CSP builder gained it the same day (`wiom-tech/wiom-builder-documents`, `Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/`, CHANGELOG 2026-10-26); this is the customer side.

- **Two concepts.** C3 writes `SOLUTION_CONCEPT_A.md` and `_B.md`, each complete, and `CONCEPT_COMPARISON.md`. The pair must differ in mechanism, and in leverage point, actor or realisation. The decider confirms one at Gate C; it is **promoted** to `SOLUTION_CONCEPT.md` (and its values check to `CONCEPT_VALUES_CHECK.md`), so implementation reads the same files as before.
- **Where the rules live.** problem-diagnosis is vendored byte-identical and never edited here, so the rules are an overlay: `01-…/skills/customer-conceptual-design-agent/two-concepts.md` (pair, format, Gate C C-1–C-6, rule R12, Phase B per pair, withdrawal, promotion, record-only revisions), with `comparison-format.md` and `paircheck.py` beside it. `_build/VENDORED.md` gains drift item 4.
- **New skill `customer-jtbd-proof`** — the CSP builder's `jtbd-proof`, adapted: this builder's paths and persona (post-install U5 lines count as `ASSUMPTION`), and Response links read against §L's belief effect (`SD-BELIEF`). Systems paradigm key SP-0…SP-7 over `10-Wiom-Systems-Thinking.md` §2. `proofcheck.py` byte-identical.
- **New skill `customer-concept-gap-finder`** — the CSP builder's `concept-gap-finder`, adapted: belief, Customer OS (`OS-CONFLICT`) and adoption-doctrine authorities. Same 13 classes and severities; `gapcheck.py` byte-identical.
- **customer-conceptual-design-agent**: C3 steps 1–10 for the pair, launches (values per concept; the gap finder cold), C4 inputs, Gate C promotion, C5 freeze and hand-off, amendment steps 5–6, CR1 (R12), new CR11 (checks before eyes) and CR12 (only the promoted concept goes downstream).
- **customer-diagnosis-critic-agent**: CONCEPT mode reads the pair and runs the three checkers; adds DC-C11 (§L — previously only passed at launch), DC-C12 (pair), DC-C13 (JTBD proof), DC-C14 (gap scan); per-concept and pair verdicts.
- **customer-system-design-lens**: the §L table is shared by both concepts; the closing paragraph becomes "Why this concept holds"; directions are numbered 1, 2, 3.
- **customer-concept-board v1.1**: the CSP builder's two-concept board plus this builder's belief section per concept (X.3b), OS-CONFLICT in boundaries, customer wording.
- **Lane Map**: canon first (`_build/LANE_MAP_CANON.md`), then mirrored — two new rows and the updated problem-diagnosis row in all 21 carriers (33 piped rows each).
- **Proposals for the lock, outside 01:** `JP-` and `CG-` rows marked PROPOSED in the mission-notebook registry and in customer-design-qa X5; a "V1.0 call points" section in customer-wioms-way (it had none) with the per-concept C3 verdict; the I0 (b) note that a reused pre-pair run is judged as before.
- **Not changed:** every vendored file (`_build/check_vendored.sh` still compares clean in content).

## 2026-10-14 (later the same day) — V.0 merged in; one builder folder

**Ruled by Rukmum:** *"if they are both for the customer app only, merge"* — they are, so V.0 is absorbed (`_build/DECISIONS.md` decision 21). The repo now holds **one** builder folder.

**How it was done, and how we know nothing was lost.** A content-hash comparison of every V.0 file against the whole of V1.0 found 32 differing files. Thirty were V1.0 rewrites of a V.0 counterpart — `README.md`, `MANIFEST.md`, `RUN_PROMPT.md`, the 19 agent lane files (new Lane Map + corrected paths), and the five `_build` records. **Two had no counterpart, and both were moved, not dropped:**

| V.0 path | Now at | Why there |
|---|---|---|
| `design-runs/live-copy-audit-2026-10-13/` (4 files) | **repo root** `design-runs/` | This builder's own rule: a run directory lives in the working repo, **never inside the builder folder** (`RUN_PROMPT.md` step 10; conceptual SKILL C0 step 3). V.0 had it inside the folder; the move brings it into line |
| `skills/customer-design-run/SKILL.md` | `99-reference/superseded/customer-design-run-SKILL-v0.md` | The predecessor procedure. It is what every "V.0 wording" row of the `README.md` alias table refers to, so it is kept — with a header marking it **unrunnable** and naming the two skills that replaced it |

**Claims rewritten rather than left stale** (the build's founding claim was "V.0 untouched beside me", which is no longer true): root `README.md`, `README.md` status line and open question 5, `MANIFEST.md`, `_build/VERIFICATION.md` check 1, `_build/DECISIONS.md`.

**Not touched:** the 27 files citing the **CSP** builder's `Wiom Design Builder V.0` — a different repo, correctly cited, and still the vendoring source (`_build/VENDORED.md`).

**V.0 is recoverable, not deleted:** its complete tree is in git history at commit `c5a3975` and tag `merge-ready-1`.

```bash
git checkout c5a3975 -- "Wiom Customer Design Builder V.0"
```

---

## 2026-10-14 — V1.0 (C+I) built from V.0

**Source:** `Wiom Customer Design Builder V.0` (this repo, tag `merge-ready-1` + commit `6b442b6`).
**Architecture followed:** `Wiom Design Builder V1.0 (C+I)` in `wiom-tech/wiom-builder-documents` @ `f619a9f`.
**Built by:** Claude, operated by Rukmum. **Status:** v1.0 DRAFT — nothing here is locked.

### 1. The split

| V.0 | V1.0 | Note |
|---|---|---|
| `skills/customer-design-run/SKILL.md` | **split in two**: `01-conceptual-design-agent/skills/customer-conceptual-design-agent/SKILL.md` (C0–C5) and `02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md` (I0–I10) | Meaning carried; names adapted. V.0's R1–R8 become conceptual CR1–CR10 and implementation R1–R9; R7 (diagnose first) and R8 (doctrine status) keep their meaning verbatim in substance |
| stage 1 persona | **C2 — before the concept** | The persona shapes the mechanism. problem-diagnosis R2 is amended for this (declared, not edited: the file is vendored) |
| the 4→5 checkpoints | **I3→I4**, same conditions | Position preserved on purpose |
| the stage-7 chat-key check | **the I7 belief gate**, unchanged in substance | `BS-REVIEW-MISSING` still stops the chat keys |
| HUMAN LOCK / "PAUSED AT STAGE 7" | **Gate L** | A name for what V.0 already did |
| (none) | **Gate V** — visual sign-off, only on QA SHIP | New |
| `DESIGN_RUN_PLAN.md` | `MISSION_NOTEBOOK.md` | New format, see §2 |

### 2. New files

| File | Why |
|---|---|
| `00-shared/skills/mission-notebook/SKILL.md` | One notebook per run, written by both agents; replaces `DESIGN_RUN_PLAN.md` and adds the objective, boundary-value, hand-off and learning sections. Registers **24 flag prefixes** (V.0's 21 + `SD-` `CB-` `VR-`) and the `CHECKPOINTS` / `BELIEF GATE` / `OS-CONFLICT` gate-log lines |
| `00-shared/rulebook/README.md` | The **Customer Boundary Map** — an index of every rule source by layer and topic, quoting each source's own status. It never restates a rule |
| `00-shared/rulebook/org-context/` + `SNAPSHOT.md` | The governance layer V.0 lacked. See §3 |
| `01-…/skills/customer-system-design-lens/SKILL.md` | Concept **§L**: seven lenses — mechanism, leverage point, persona fit, objective effect, **belief effect**, boundary check (incl. the **Customer OS gate**), reuse. Flags `SD-` |
| `01-…/skills/customer-concept-board/SKILL.md` + `template.html` | The concept as one page for alignment, with **section 5b: what the customer would come to believe**. Flags `CB-`. Template derived from the CSP builder's, + 5b |
| `02-…/skills/customer-visual-render/SKILL.md` + `frame-template.html` | Review visuals: structure pass (I6) and final pass (I8). A **chat-thread frame** per chat lifecycle state alongside 360×720 screen frames. Flags `VR-`. Template derived from the CSP builder's, + the chat-thread container and its CSS |
| `_build/LANE_MAP_CANON.md` | The canonical Lane Map — two operator rows, a **Home** column, 30 lane rows |
| `_build/DECISIONS.md` | 20 decisions: V.0's eight amended, three settled with Rukmum on 2026-10-14, nine made to build and reversible |
| `_build/VENDORED.md`, `_build/check_vendored.sh` | Re-pathed for the new layout; baseline moved to `f619a9f` |
| `README.md`, `MANIFEST.md`, `RUN_PROMPT.md`, this file, and the five section READMEs | Orientation and the alias table |

### 3. The org-context snapshot — the biggest substantive change

V.0 reached the company and OS context **by pointer only** (`documents/context-pointers.md`, now in `99-reference/superseded/`). V1.0 snapshots it: `00-shared/rulebook/org-context/` = the `context/` folder of `wiom-tech/wiom-builder-documents` @ **`f619a9f`** (2026-10-14), **168 files**, with `_archive/` and the top-level `_maintainer/` excluded per that set's own instruction. Settled as `_build/DECISIONS.md` decision 9.

What that brings in, which the customer builder did not have in any form:

- **The eight Customer OS specifications** (`02-os-context/02-customer-os/`) — Relationship-State v2.0, Continuity v2.0, Customer Management v2.1, B2I v5.1, ARR v2.0, SQ Driver v2.0 (all LOCKED), plus Closure v3.0 and Recovery v3.0. Per `context-index.md`'s tier table (**owner ruling, 2026-10-13**) these are *followed*, and amending one needs its owner's approval — hence the new `OS-CONFLICT` flag and the Customer OS gate in concept §L lens (vi).
- **Five code-read workflow models** (`04-workflow-context/`) — booking-fee-to-address, address-to-install, recharge-to-isp-renewal, service-task-to-resolution, netbox-recovery — each with `00-core.md`, a problem router, exact-code-value lifecycles, design hazards, and per-app **interface readings** that cite the customer app's Kotlin `file:line`. `USING-WORKFLOW-CONTEXT.md` is a reading procedure written for the conceptual-design stage, so the lens cites it directly.
- **The tier table**, which states how far each tier binds — the thing V.0's R8 doctrine-status discipline had no external anchor for.
- **Terminology at v0.7** (14 Oct 2026). The CSP builder's own V1.0 Boundary Map still records v0.5; where the two disagree on a status, **this snapshot's file headers win** (they are newer), and the difference is raised rather than reconciled silently.

**Two traps recorded, not fixed:** `wiom-cust-closure-os-v3.0-locked-…` and `wiom-cust-recovery-os-v3.0-locked-…` both read **DRAFT** in their headers despite `locked` in the filename — v2.0 of each is the locked predecessor. `customer-system-design-lens` SL7 makes "read the header, never the filename" a hard rule.

### 4. Edits to carried lane files — exactly two kinds

The 19 agent lane files were carried from V.0. Nothing in their contracts, inputs, outputs or hard rules changed. Only:

1. **The Lane Map block** (from `## Lane Map` to the "If work in front of you…" line) was replaced with the canon from `_build/LANE_MAP_CANON.md`, each file bolding its own row and appending `(you)`. Verified: 31 piped rows and exactly one `(you)` in all 19 files plus both procedure skills.
2. **Moved-folder paths** were rewritten, because a broken path is a real defect rather than old wording: `` `skills/wiom-customer-ux/ `` → `00-shared/skills/wiom-customer-ux/` (46) · `` `doctrines/ `` → `00-shared/rulebook/doctrines/` (34) · `` `skills/wiom-ds-design-lens/ `` → `02-implementation-design-agent/…` (8) · `` `skills/customer-persona-brief/ `` → `01-conceptual-design-agent/…` (5) · `` `evidence/ `` → `99-reference/evidence/` (4) · `` `skills/wiom-motion/ `` → `02-implementation-design-agent/…` (3) · `` `agents/customer-…` `` → `02-implementation-design-agent/agents/…` (3) · `` `skills/problem-diagnosis/ `` → `01-conceptual-design-agent/…` (1). All 26 distinct rewritten paths verified to resolve on disk.

**V.0 stage numbers and rule IDs inside those files were left alone**, as were every `customer-design-run` reference. They resolve through the alias table in `README.md`. This follows the CSP V1.0 precedent: carried text is read through an alias table, not edited.

### 5. Vendored canon — untouched, re-verified

All 13 vendored files were carried byte-identical and verified against the CSP source at `f619a9f` on 2026-10-14: `_build/check_vendored.sh` exits 0. The baseline moves from V.0's `4abce0e` to `f619a9f`; **no vendored file drifted between those commits.**

`_build/VENDORED.md` records three **accepted drifts of reference, not bytes** — places where a vendored file's wording no longer matches this builder's structure and must be read through the alias table rather than edited:
1. problem-diagnosis names `diagnosis-critic-agent`; here the operator launches `customer-diagnosis-critic-agent` (carried from V.0's own note).
2. problem-diagnosis §7 step 1 names `wiom-design-ux`, "the design-builder `doctrines/` folder" and the Technician Positioning Principles.
3. **`concept-format.md` does not list §L.** `customer-system-design-lens` writes §L between §11 and §12 by its own authority and declares the gap in its §1. **This is a proposal for the format's owner**: either the CSP home adds §L, or this builder forks the format under a `customer-` name and loses the M5 name exemption for that one file. Open question 3 in `_build/DECISIONS.md`.

### 6. Corrections to V.0's own records

| What | V.0 said | V1.0 |
|---|---|---|
| Lane count | README, `_build/DECISIONS.md` decision 1 and the walkthrough page say **18 lanes / 20 prefixes** | **19 agent lanes, 8 skill lanes, 24 prefixes.** `customer-copy-audit-agent` was added 2026-10-13 and those three records were never updated. (V.0's `MANIFEST.md` already said 19 and 21 — so V.0 was internally inconsistent) |
| `O-NO-COPY-LANE` | the CSP builder raises it on standalone customer surfaces | **Retired on customer runs.** The CSP flag exists because that builder has no owner for customer strings; this builder is that owner (`customer-copy-agent`, CUSTOMER register, W-10 on every batch). Carrying it here would be false |
| `documents/context-pointers.md` | the live pointer table for shared context | **Superseded** by the snapshot; moved to `99-reference/superseded/` and kept for the record |

### 7. Not done in this pass — declared, not hidden

- **The walkthrough page is not rebuilt.** `99-reference/documents/wiom-customer-design-lanes.html` is V.0's and is now stale twice over: it predates `customer-copy-audit-agent` *and* the C/I split. The published artifact is authoritative, so it needs a rebuild from `.src.html`, never a hand-edit — and best after V1.0 is locked, so a DRAFT structure is not published as settled. `_build/DECISIONS.md` decision 20; `99-reference/README.md` carries it as owed work.
- **The four v0.1 DRAFT doctrines were not hardened.** Their sitting records are still empty; that is Ashish's.
- **No file was installed into `~/.claude`.** V.0's lanes are still the live runtime, which is why both procedures carry the runtime-isolation rule.
- **`_build/inv-part-A.md`, `inv-part-B.md` and `inv-part-C.md`** were carried unchanged from V.0 as build-inventory records of that assembly. They describe V.0's layout and were not re-pathed; they are history, not procedure.
