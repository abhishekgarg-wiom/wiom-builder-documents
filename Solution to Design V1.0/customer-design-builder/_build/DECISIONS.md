# Build decisions — Wiom Customer Design Builder V1.0 (C+I)

Built 2026-10-14 from `Wiom Customer Design Builder V.0`, following the architecture of the CSP team's `Wiom Design Builder V1.0 (C+I)` (`wiom-tech/wiom-builder-documents` @ `f619a9f`). **V.0 is left untouched and was verified byte-identical before and after.**

**Status:** v1.0 DRAFT. **Owner/maintainer:** Rukmum (Design). **Lock authority for doctrines:** Ashish Agrawal. **DS owner:** Abhishek Garg. **Customer OS owners:** Satyam (architecture authority), Adit Goel (consolidation).

V.0's eight build decisions (now at `99-reference/`-adjacent history — the file lived at `Wiom Customer Design Builder V.0/_build/DECISIONS.md` before the merge; see git `c5a3975`) still stand except where a row below replaces one. Decisions 9–11 were settled with Rukmum on 2026-10-14, one question at a time; decisions 12–20 were made in order to build and are **reversible** — none is locked until she or Ashish says so.

## Carried from V.0, amended

| # | V.0 decision | V1.0 |
|---|---|---|
| 1 | Agent roster: 18 agents | **19 agent lanes** (copy-audit was added Oct 13 2026 and V.0's README/DECISIONS/walkthrough were never updated). Homes: `00` code-truth, wioms-way · `01` diagnosis-critic, insight, copy-audit · `02` the other 14. |
| 2 | Skill lanes: 6, exact CSP mirror | **8 skill lanes.** `customer-design-run` splits into `customer-conceptual-design-agent` (C0–C5) and `customer-implementation-design-agent` (I0–I10); three new lanes join — `customer-system-design-lens`, `customer-concept-board`, `customer-visual-render`. `wiom-customer-ux` and `wiom-ds-design-lens` stop being Lane Map rows: the first is a doctrine home in `00-shared/skills/`, the second a pointer in `02`. |
| 3 | Doctrine status: new doctrines ship v0.1 DRAFT; nothing self-locks | **Unchanged**, and now explicit as a hard rule in both procedures (conceptual CR9, implementation R8). The Customer OS specs are the exception in the other direction: a LOCKED one binds, and amending it needs its owner's approval. |
| 4 | Evidence: 5 precedent folders | **Unchanged**, moved to `99-reference/evidence/`. |
| 5 | Pipeline: identical 0+9 spine to CSP; 3 customer lanes as checkpoints | **Replaced by the C/I split.** The spine is now C0–C5 + I0–I10 with four gates (D, C, L, V), matching the CSP V1.0 stage IDs so parity survives the split. The two money/model checkpoints keep their position (V.0's 4→5 is now I3→I4) and the chat-key belief gate keeps its position (V.0's stage 7 is now I7). The alias table in `README.md` maps every old number. |
| 6 | One canonical Lane Map, embedded verbatim | **Unchanged in rule, new in content:** `_build/LANE_MAP_CANON.md` now has two operator rows and a **Home** column. 30 lane rows, mirrored into 19 agent files + both procedure skills. |
| 7 | Walkthrough artifact | **Owed, not built.** `99-reference/documents/wiom-customer-design-lanes.html` is the V.0 page and is now doubly stale (it predates copy-audit *and* the C/I split). Decision 20. |
| 8 | Rukmum owns; home `~/Documents/wiom-customer-design-builder/` | **Unchanged.** V1.0 is a sibling folder in the same repo. |

## Settled with Rukmum, 2026-10-14

| # | Question | Locked answer |
|---|---|---|
| 9 | The system-design lens needs the org/OS context readable at C3. V.0 kept **pointers** ("shared canon NOT forked"); CSP V1.0 took a **snapshot**. Which? | **Snapshot them.** `00-shared/rulebook/org-context/` is a verified snapshot of the repo's `context/` folder @ `f619a9f` — 168 files, `_archive/` and the top-level `_maintainer/` excluded. Provenance, scope and re-sync: `org-context/SNAPSHOT.md`. The cost is a second copy that can go stale; the mitigation is that every run records the commit it read and re-syncing is a logged step. `99-reference/superseded/context-pointers.md` is V.0's pointer table, kept for the record. |
| 10 | Who holds each of the four gates on a customer run? | **Rukmum holds all four** — Gates D, C and V as the decider named at D0.2, Gate L as the lock authority. **Ashish Agrawal remains the lock authority for doctrine, which is not a run gate.** A `DX-DOCTRINE` flag goes to him and does not block Gate C unless the concept depends on it. If a D0.2 answer names someone else, that person holds D, C and V and the notebook records the name. |
| 11 | What does a "visual" mean for a chat-first app? | **A chat-thread board plus screen frames, in one pass.** `customer-visual-render` renders one chat-thread frame per chat lifecycle state — pinned context above and visibly apart from the bubble ladder — alongside 360×720 frames for non-chat screens. The basic-native-bubbles rule is a **render law**, not a note: no gradient, no animation, no filled button in a bubble, no promo card; a spec that asks for one is drawn as specified **and** flagged `VR-UPSTREAM`. Conformance check VR-C7 enforces the pinned/bubble separation. |

## Made to build V1.0 — reversible, awaiting a ruling

| # | Decision | Why, and what the alternative was |
|---|---|---|
| 12 | **Two agents as operator skills**, not installable subagents. | An operator has to run interviews and hold gates mid-run, and a subagent cannot. Same reasoning the CSP V.0 used to fold its orchestrator into `design-run`. Alternative: a subagent pair — rejected. |
| 13 | **Persona moves before the concept** (C2), and problem-diagnosis R2 is amended so persona may run after Gate D. | The persona should shape the mechanism, not follow it. Implementation lanes still check their work against the brief. This is the CSP V1.0 move, adopted. |
| 14 | **The three customer lanes stay in `02`; their doctrines move to `00-shared/rulebook/doctrines/`.** | The partition rule: an item is shared only when *both* procedures call it. C3 must not be able to propose a mechanism that violates payment staging, model teaching or chat belief — so the **concept reads the doctrines** and the **lanes stay barred** until Gate C. Exactly the precedent CSP V1.0 set for attention/comms/language/measurement. The alternative — moving payment-flows and recharge-understanding into `01` — was rejected because a staging decision and a teaching verdict are design decisions, not mechanism decisions. |
| 15 | **C3 declares three dependencies instead of designing them**: `O-MONEY-ASK`, `O-MODEL-TEACHING`, `O-EARLY-WORDING`. | Decision 14 only works if the concept can still *name* what it depends on. These three flags are carried into notebook §7's **Surfaces touched** and **Belief intent** lines, and a condition the concept declared true **cannot be recorded N/A at I0**. Without them the checkpoints could be silently skipped. |
| 16 | **A seventh lens — belief effect — in `customer-system-design-lens`** (`SD-BELIEF`). | The CSP lens has six. The customer app's work is belief, so the concept states what the customer must come to believe, **where that belief lives** (pinned context = truth, chat = interpretation) and whether it survives the bad path. A direction needing chat to carry a truth the pinned context does not state is unsound at the mechanism level, and that is cheaper to catch at C3 than at I7. The board shows it as section 5b, before Gate C. |
| 17 | **copy-audit is a `01` evidence lane**, with a fourth single-question shortcut. | V.0 already said its `LC-` findings are stage-0 evidence "like insight's", and insight sits in `01`. It also runs standalone as a live sweep, so the conceptual agent's §5 gains a fourth shortcut kind. Alternative: `02` — rejected, it audits shipped copy rather than a design package. |
| 18 | **`O-NO-COPY-LANE` is retired on customer runs.** | The CSP builder raises it on standalone customer surfaces because it has no owner for them ("string resolution needs a human owner"). This builder **is** that owner: `customer-copy-agent`, CUSTOMER register, W-10 on every batch. Carrying the flag here would be false. |
| 19 | **Vendoring still points at CSP *V.0*, not CSP V1.0.** | CSP V1.0 is itself an unlocked DRAFT carrying the same files byte-identical from its V.0. One upstream, not two. Re-point `_build/VENDORED.md` once CSP V1.0 is locked. All 13 vendored files verified byte-identical on 2026-10-14. |
| 20 | **The walkthrough page is not rebuilt in this pass.** | It needs the C/I split, 19 lanes, 24 prefixes and four gates, and the published artifact is authoritative — a rebuild, never a hand-edit. Recorded as owed work in `99-reference/README.md` and the root `CHANGELOG.md`. |

| 21 | **V.0 and V1.0 merge into one builder.** V.0 is absorbed; the repo has a single builder folder. | **Ruled by Rukmum, 2026-10-14**, on the condition she stated: *"if they are both for the customer app only, merge"* — and they are; V.0 was the customer twin and V1.0 is its split, both scoped to `wiom-tech/customer-app-kotlin`. Nothing was lost: a content-hash comparison found exactly **two** items in V.0 with no counterpart anywhere in V1.0, and both were moved rather than dropped — the 13 Oct 2026 live-copy-audit run to the **repo-root `design-runs/`** (which is where this builder's own rule puts a run directory: in the working repo, never inside the builder folder), and `skills/customer-design-run/SKILL.md` to `99-reference/superseded/customer-design-run-SKILL-v0.md`, carrying a header that marks it unrunnable and names what replaced it. The other 30 differing files were all V1.0 rewrites of a V.0 counterpart (README, MANIFEST, RUN_PROMPT, the 19 lane files with their new Lane Map, the five `_build` records). V.0's complete tree stays recoverable from git at `c5a3975` and tag `merge-ready-1`. **The cost, stated plainly:** the repo no longer carries a locked-in-practice fallback beside this DRAFT, and V1.0's founding claim changes from "V.0 untouched beside me" to "V.0 absorbed, recoverable from history" — `_build/VERIFICATION.md` check 1 now says both halves of that. |

## Made 2026-11-03 for I11 and I12 — reversible, awaiting a ruling

The CSP builder added I11 (build the accepted design as a mock-flavour APK) and I12 (`apk-handoff`: the handoff page made from that APK) on 2026-11-03 (`wiom-tech/wiom-builder-documents` PR #94). These are the choices made to bring the same stages here.

| # | Decision | Why, and what the alternative was |
|---|---|---|
| 22 | **Customer names: `customer-apk-handoff` and `customer-ui-builder`.** The kit, the format reference and the CSP worked example stay byte-identical to the CSP builder's. | The M5 rule (`VENDORED.md`): only a byte-identical file keeps its CSP name, and both `SKILL.md` and the call point need customer facts. The checker scripts of 2026-10-26 set the same pattern. Alternative: one skill homed in the CSP builder and pointed to from here — rejected, because this repo must run on its own and the procedure needs the customer facts. |
| 23 | **I11 builds `qaDebug` with `-PwiomEnvGate=false`** where the CSP builder builds its mock flavour. | The customer app has no mock flavour (`app/build.gradle.kts` @ `be7d3d6`: `dev`, `qa`, `prod`, all `com.i2e1.wiom_gold`). `qaDebug` with the picker compiled out is what the app's own cloud suite builds, and it was run end to end on 2026-11-03 (`customer-apk-handoff/examples/customer-new-connection/`). It runs against the QA backend, so screens that need server state are blocked unless QA fixtures reach them. Alternatives: `devDebug` (same backend, Sentry off, less used by the app's own automation); or a mock flavour, which is the app team's to add, not this builder's. |
| 24 | **I11 checks the build against the package and the branch's diff**, not a shipped baseline. | This builder has no I1b (`SHIPPED_BASELINE.md`, the CSP builder's 2026-10-30 change). Alternative: port I1b first — a separate change, and a larger one. |
| 25 | **`customer-ui-builder` carries the Lane Map**, so there are 22 carriers. | The canon's rule is that every agent file here carries it. The CSP builder's `ui-builder` does not. Alternative: exempt it from the mirror check. |
| 26 | **QA numbers and QA test payments need the decider's say-so before I12 captures; no admin token is ever used.** | The build talks to a live QA backend, and a capture that books, pays or changes state there has effects beyond the emulator (`customer-apk-handoff` H-R4). A state only an admin token can reach is blocked. |

## Open questions for Ashish Agrawal

These are V1.0's own; they are not blocked on anything in this folder.

1. **Terminology precedence.** `Wiom-Operational-Terminology.md` (now v0.7, 14 Oct 2026) says it wins on any word; this builder's Hindi UI-term home is `glossary.md`, whose Usage Rule 7 carries its own 2026-08-27 lock ruling. No ruling says which wins where they meet. Until he rules, a clash is flagged and neither is picked.
2. **The customer-overlay glossary proposal** (नेट / नेट सेटअप / लगाना) is still DRAFT. Strings it would change carry its PC.
3. **§L in `concept-format.md`.** The vendored format file does not list §L. Either the CSP home adds it, or this builder forks the format under a `customer-` name and loses the M5 name exemption for it.
4. **The four v0.1 DRAFT doctrines** still have empty sitting records. Nothing in V1.0 hardens them.
5. ~~Should V1.0 supersede V.0 as the folder you run?~~ **Closed by Rukmum, 2026-10-14 — decision 21: merged.** What remains open is narrower: **neither folder is installed into `~/.claude`**, so the machine's V.0 lanes are still the live runtime and the runtime-isolation rule in both procedures still binds. Installing V1.0 is a separate decision.

## Authoring conventions (carried from V.0, amended)

1. **Mirror the section order** of the lane file being written: frontmatter → title + exclusive-area paragraph → Lane Map (canon, own row bolded `(you)`) → handoff sentence → Doctrine/Inputs → Output (contracted file with its literal section template) → Hard rules (R1…Rn).
2. **DRAFT discipline**: new doctrine files open with `**Status:** v0.1 DRAFT — not locked. Lock authority: Ashish Agrawal. Sitting record: §<n> (empty).` Rules tables carry per-row Status = the status of the row's **SOURCE**, cited verbatim.
3. **Status as written, never as filenamed.** Two Customer OS files say `locked` in the filename and `DRAFT` in the header (Closure v3.0, Recovery v3.0). Read the header. (`customer-system-design-lens` SL7.)
4. **Terminology**: the shared glossary binds; the customer overlay is a DRAFT proposal and is never stated as locked fact.
5. **Never assume current product behaviour.** Any claim about what the app does today cites a code-verified source — the inventory's ↻ profile @ its commit, an `org-context/04-workflow-context/*/_maintainer/interfaces/customer-app*.md` reading, or a customer-code-truth-agent finding — or is marked `[ASSUMPTION — verify via customer-code-truth-agent]`. (Now a hard rule: implementation R9.)
6. **Chat surfaces**: chat = belief stabilization, never sales; pinned context = truth, chat = interpretation; basic native bubbles only. Homed in `chat-copy-guidelines.md` + the Belief Stabilization doctrine, cited from there, and enforced at render by VR-C7.
7. **Never edit a vendored file** to fix a path or a stage name. Use the alias table in the root `README.md`.
8. File paths referenced between files are relative to this V1.0 folder root.
