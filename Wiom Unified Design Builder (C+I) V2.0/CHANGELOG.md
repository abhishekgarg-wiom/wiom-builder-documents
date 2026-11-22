# CHANGELOG — Wiom Unified Design Builder (C+I) V2.0

## 2026-11-20 · Design-side cleanup (PR #101)

- DS copies synced to wiom-design-system main @ 2fa260f (PR #17): dialog titles are `type.heading.md` in the foundations too, matching `wiom-dialog`. Lens rebuilt.
- visual-render and customer-visual-render frame templates: the toast host is `space-8` start/end (344 wide), not `space-16`. The toast, sheet-title and dialog-title `VR-TOKEN-CONFLICT` flags are removed; the DS no longer disagrees with itself on either.
- wioms-way.md: replaced a stale palette (Negative #E01E00, Warning #FF8000) with DS token names. Both writing playbooks name the info tokens instead of a raw hex.
- wiom-csp-design-learnings: frontmatter fixed so the skill loads; `titleLg` → `type.title.lg`.

## 2026-11-20 — CSP builder: Vikash's R1 learnings skills unpacked (Draft)

- PR #98 added the three skills as one `PR_files.zip`. They are now unpacked, byte-identical, at `csp-design-builder/02-implementation-design-agent/skills/`: `wiom-csp-design-learnings`, `wiom-csp-build-review-handoff`, `wiom-csp-app-screen-patterns`. The zip is removed.
- `csp-design-builder/MANIFEST.md` rows added. Placement (implementation only or `00-shared`), folding `wiom-csp-build-review-handoff` into `apk-handoff`, installing screen-patterns, and Q-1 / Q-7 / Q-10 remain open for Ashish Agrawal. No lock changes.
- Implementation package regenerated with `00-router/split-packages.py --build`.

## 2026-11-20 — DS copies synced toward the source (PODS-1 Task 1); the customer builder reads the DS inside V2.0 (Draft)

- **PODS-1 Task 1**: the 7 edits PR #62 made in place that were not required are reverted in all three vendored DS copies (`skills/code-generation/wiom-design-system`, this folder's CSP builder, and its Implementation package): badge cap, dialog Loading row, toast offline banner and money-outcome rule, loader Dots padding, progress Milestones gap, tabs implementor note. The 13 accepted edits stay. Task 2 (items 8–11) waits for Abhishek Garg's call in the ticket. The code-free lens in `Wiom Design Builder V.0` is rebuilt.
- **The customer builder no longer needs `Wiom Design Builder V.0` for the DS.** Its `wiom-ds-design-lens/README.md` pointer, `customer-ui-elements-agent`, `customer-design-qa-agent`, `customer-ds-steward-agent`, `customer-visual-render`, the rulebook row and `SHARED_LOCKED_DOCTRINES.md` now name `csp-design-builder/02-implementation-design-agent/skills/wiom-design-system/skills/`, which resolves both here and in the Implementation package. `customer-code-truth-agent`'s inventory prior points at the copy in `csp-design-builder/00-shared/`.
- The CSP DS copy's README no longer says it sits inside `Wiom Design Builder V.0/`.
- Customer-builder edits are local to this folder, ahead of `rukmumvatsalya/wiom-customer-design-builder`; they need to land there before the next `sync-builders.sh --sync`.
- **PODS-1 Task 2, decided by Abhishek Garg:** toast container `bg.default` for all types (8), list secondary/meta `body.sm` 12sp (9), toast margin 8 dp / 344 wide (10), dialog Alert glyph `icon.action` (11). All DS copies now equal the source branch `fix/pods-1-builder-sync` (abhishekgarg-wiom/wiom-design-system#16) byte for byte; lens rebuilt.
- **Everything design now lives in this folder; no V.0 link needed.**
  - The CSP builder was built from a V.0 snapshot taken before PRs #60, #61 and #62, so it had missed them. Ported now: 16 files patched as-is (persona, motion, question-bank, wiom-design-ui, workflow inventory, attention docs, Design Lanes page, insight / design-qa / spec-author / wioms-way agents); `ui-elements-agent` hand-merged. `wiom-design-ui/tokens.md` removed (V1 tokens, retired in #62), with `visual-render`, the rulebook and `MANIFEST.md` updated. The rejected #62 hunks were only path-portability rewrites that V2.0 already handles through its path map.
  - Strict YAML: 9 skills' frontmatter `description` lines that did not parse are now `>-` blocks (CSP and customer).
  - Code-free DS lens refreshed inside this folder (`csp-design-builder/90-later-versions/on-hold/skills/wiom-ds-design-lens/`, same bytes as the rebuilt V.0 lens).
  - 90 citations of `Wiom Design Builder V.0/…` files (mostly evidence lines in `workflow-inventory-profiles.json`) now name the identical file in this folder, so line numbers still hold. Customer hand-offs to "Wiom Design Builder V.0" now go to the CSP builder here via R4. Provenance lines (`mirrors … @ bbca195`) are left as history.
  - The customer builder's vendoring gate (`_build/check_vendored.sh`, `VENDORED.md`) reads `../csp-design-builder` instead of V.0: 11 of 13 match; the 2 problem-diagnosis files differ only by the two-concept change (item 4) and report `KNOWN`.
  - Not moved, by design: the repo's org context `context/` (company context, not design; CSP reads it live by Ashish's 2026-10-21 ruling, the customer builder carries its snapshot) and the engineering DS copy `skills/code-generation/wiom-design-system` (ships to engineers).

## 2026-11-19 — Wiom's code repos are allowed sources, read only (Draft)

Requested by Ashish Agrawal: every run uses eight Wiom code repos as a read-only reference for the whole run: `customer-app-kotlin`, `wiom-csp-app-apr09`, `Technician-App`, `customer-java`, `booking-service-java`, `user-registry-java`, `csp-os-yaml` and `message-orchestrator-service`.

- What was in the way: `RUN_PROMPT.md` allowed only this folder, Dhruv's terminology and the external sources the builders' Boundary Maps name. The maps named the app repos only, so a run had no licence to read the backends, the CSP OS configuration or the chat-message service.
- **This folder**: `RUN_PROMPT.md` (the "use only" sentence, and a step 1 bullet with the read-only rules); `README.md`, new section "Wiom's code repos" (the eight repos, what each is read for, the rules); the router (`SKILL.md` §1 table, and an R1 bullet: a code fact may be brought to the diagnosis as evidence, put to the owner, citing repo, file and commit); both package prompts (the same sentence and bullet).
- **The rules**: a clone fetched at the run's start, never a working tree with local changes; the commit recorded; code cited as repo, file and commit; never committed to, pushed or opened a pull request in; the one change a run makes is I11's build branch in the app's own repo, never pushed; a change needed in another repo is a flag naming it, never made or faked in the UI; code shows what the system does, never why people struggle with it.
- **CSP builder**: Boundary Map §2e, code-truth-agent, `RUN_PROMPT.md` step 6 (`csp-design-builder/CHANGELOG.md`, 2026-11-19).
- **Customer builder**: the same change, made in `rukmumvatsalya/wiom-customer-design-builder` on branch `implementation/apk-handoff` (its PR #2) and re-synced from there @ `b6c12a6` (`MANIFEST.md` sources row; `customer-design-builder/CHANGELOG.md`, 2026-11-19).
- Dhruv's skill is unchanged. Both packages regenerated with `00-router/split-packages.py --build`.

## 2026-11-13 — both builders: the handoff page's interactive prototype is named in every prompt and checked by the build (Draft)

Requested by Ashish Agrawal: the artifact the Implementation Design Agent produces should have an interactive prototype whose screens are the same as inside the APK.

- What was already here: the prototype itself. Since 2026-11-03 the handoff page has opened with a phone frame of the APK's captures, with a tap target for each recorded tap (`apk-handoff` H-R1 and its `kit/template.html`; the customer kit is the same file).
- What was missing: no run prompt or README named it, and the build did not check it. A captured screen left out of `prototype.order` vanished from the prototype while the parity report still said "shown as its capture".
- **The build checks the prototype** (`kit/build_handoff.py`, both builders, byte-identical). It stops when the prototype names a screen that was not captured. The parity report fails when a captured screen is left out of the prototype, and reports the screen it opens on, the number of tap targets, the screens reached by tapping through from the first screen, and those that open from the screen list only. The page itself is unchanged.
- **Both handoff skills**: the prototype described up front; H2 "Capture the moves, not only the screens"; H5; H6; H-R1. Both procedures name it at I12.
- **Customer copy re-synced** from `rukmumvatsalya/wiom-customer-design-builder` branch `implementation/apk-handoff` @ `4506b54` (that repo's PR #2 branch, with this change added as a local commit; `MANIFEST.md` sources row).
- This folder: `RUN_PROMPT.md` step 7, `README.md` ("The build"), `00-router/packages/Implementation Design Agent/README.md` and `RUN_PROMPT.md`.
- Both packages regenerated with `00-router/split-packages.py --build`.
- Details: `csp-design-builder/CHANGELOG.md` and `customer-design-builder/CHANGELOG.md`, 2026-11-13.

## 2026-11-13 — router: R0 asks for the product team's diagnosis file before any interview (Draft)

Requested by Ashish Agrawal: for the problem statement, first check whether it comes from the product team and whether they have the `.md` file made with Dhruv's `wiom-problem-diagnosis` skill. Ask for that file first. If there is none, ask the skill's questions to make it, before the conceptual design and then the implementation.

- What was already here: R1 reviewed a diagnosis when the owner happened to bring one, and interviewed when they did not.
- What was missing: the router never asked. A run could interview someone afresh while the product team already held a diagnosis.
- **R0 step 6 (new), `00-router/skills/design-builder-router/SKILL.md`:** two questions before R1. Does the problem come from the product team, and from which PM? Is there already a `<Problem_Name>_Diagnosis.md` made with the skill? The file comes before the interview: the router waits for it, and interviews only when the owner says none exists or it cannot be had.
- **R1:** a brought file is copied in unchanged and reviewed (the skill's Review command). No file means the skill's Diagnose interview with the owner. When the owner is not the problem's PM, gaps stay `[Q#]` or `[U#]` and the list of what is missing goes to the PM. A brought file never skips R1 (RR2).
- **Owner:** now defined in R0 step 5 as the person who brought the problem to the run and answers in it; Gate R is theirs. It used to read "the PM in the diagnosis header", which is the same person unless the file came from the product team (`README.md`, decisions 6 and 9; decision 9 is still open for a ruling).
- **R3 step 4:** when the diagnosis is the PM's and someone else answers the builder's C1, the diagnosis is evidence, not their answers. This is the builders' own §5 rule, now spelled out for this case.
- `routing-format.md`: `ROUTING.md` §0 records where the problem comes from and the answer on the file; §1 records whether the diagnosis was brought or made in the run.
- `RUN_PROMPT.md` step 2 and `00-router/packages/Conceptual Design Agent/RUN_PROMPT.md` step 2 carry R0. `README.md`: the parts table, the flow and decisions 6 and 9.
- Dhruv's skill is unchanged (still byte-identical to its source). `Conceptual Design Agent/` regenerated with `00-router/split-packages.py --build`.

## 2026-11-13 — both builders: the APK comes from the app's repo, and the handoff has a review file (Draft)

Requested by Ashish Agrawal: whenever anyone runs the Implementation Design Agent, it uses the app repos to build an APK, and from that APK makes the artifact and a `.md` file for review.

- What was already here: the CSP builder's I11 (mock-flavour APK) and I12 (handoff page made from the APK), since 2026-11-03.
- What was missing: I11 never named the app repo or its branch; I12 wrote no Markdown file; the customer builder had no I11 or I12 in this folder.
- **App repos, named in each procedure's "I11 — build":** CSP `https://github.com/wiom-tech/wiom-csp-app-apr09` at `master` (the default branch; the repo also has a `main`, never the base), customer `https://github.com/wiom-tech/customer-app-kotlin` at `main`. Fresh clone or fetch first, build branch cut from that tip, repo and base commit at the top of `BUILD_REPORT.md` and in the `BUILT APK …` line.
- **Review file:** `build_handoff.py` now also writes `handoff/handoff.md`, the handoff page's content as Markdown, from the same `handoff.json`, capture folder and truth file. The page itself is unchanged.
- **Customer builder gains I11 and I12** (`customer-ui-builder`, `customer-apk-handoff`): re-synced from `rukmumvatsalya/wiom-customer-design-builder` branch `implementation/apk-handoff` @ `49885d7`, that repo's PR #2 with the same 2026-11-13 change added. The copy is now 291 files and ahead of that repo's `main` by two open PRs (`MANIFEST.md`, "Recorded exceptions").
- This folder: `RUN_PROMPT.md` step 7 and `README.md` ("The build") cover both sides; `README.md` now says I0–I12; `MANIFEST.md` sources, exceptions and file counts (the headline count was last correct on 2026-10-21); `00-router/packages/Implementation Design Agent/README.md` and `RUN_PROMPT.md`.
- Both packages regenerated with `00-router/split-packages.py --build`.
- Details: `csp-design-builder/CHANGELOG.md` and `customer-design-builder/CHANGELOG.md`, 2026-11-13.

## 2026-11-03 — CSP builder: the build and its handoff page (Draft)

- Why: a solution's spec, HTML and APK can disagree (the Diwali ₹200 banner did, in four places), and a handoff page drawn from the spec hands engineering the wrong build.
- New stages after Gate V: **I11** builds the accepted design as a mock-flavour APK (ui-builder, activated from `90-later-versions/`), **I12** publishes the handoff page made from that APK (new skill `apk-handoff`: emulator captures as the prototype, values from the decompile, spec-vs-APK differences, PRD gaps, checklist, parity report).
- `apk-handoff` also runs on its own on any handed-over APK.
- Details: `csp-design-builder/CHANGELOG.md`, 2026-11-03.
- `Implementation Design Agent/` regenerated with `00-router/split-packages.py --build`; its `README.md` and `RUN_PROMPT.md` describe I11 and I12.
- Not changed: `customer-design-builder/` (synced from Rukmum's repo).

## 2026-10-30 — CSP builder: designs start from the shipped screen (Draft)

- Why: on run `csp-commitment-signal-cd8ccd` a drilldown was specified as bordered design-system cards while the shipped screen is flat sections with a status banner. It passed every stage, QA and Gate V, and was built, because no stage compared it with the app. Stage files agreed with each other, and that was taken as correctness.
- New stage I1b: code-truth-agent writes `SHIPPED_BASELINE.md` and real `baseline/` captures for every existing screen a run touches.
- hierarchy-agent: starts from the shipped order and lists every shipped section in a Shipped departures table (R8, `H-SHIPPED-DEPARTURE`).
- ui-elements-agent: the shipped composable comes before the DS skill on an existing screen (R9, `U-SHIPPED-VS-DS`); no look-alike containers.
- spec-author-agent: the VS carries composables and departures to Gate L (R8).
- visual-render: boards show the shipped capture beside each frame (VR-C7, `VR-BASELINE`).
- design-qa-agent: F-BASE and X11 shipped parity; the baseline joins the closed authority list.
- implementation-design-agent: "Extend the shipped screen" rule, and a parity check for any build asked for after Gate V.
- Not changed: `customer-design-builder/`, which is a synced copy of Rukmum's repo; the same gap exists there.

## 2026-10-29 — the two halves as shareable packages

Requested by Ashish Agrawal: separate the conceptual agent and its skills from the implementation agent and its skills, so each can be shared with different people. He chose generated packages over moving the builders.

- **`Conceptual Design Agent/`**: the router plus each builder's `00-shared/` and `01-conceptual-design-agent/`, and the customer builder's `_build/`. Its `RUN_PROMPT.md` runs the router and the Conceptual Design Agent, then stops at C5 with a hand-over: `HANDED OFF … — PAUSED: hand-over to the Implementation Design Agent package`. A C0 exemption (a pure copy change, or reuse of a confirmed concept) is pointed to the other package.
- **`Implementation Design Agent/`**: each builder's `00-shared/`, `02-implementation-design-agent/`, `90-later-versions/` and `99-reference/`, and the customer `_build/`. Its `RUN_PROMPT.md` starts at I0 from a handed-over run directory. On a wrong concept it records `RETURNED …` and hands the run back, instead of loading the conceptual procedure.
- **Reference copies.** Each package carries the few files of the other half its lanes read or cite: term rulings, the copy contract, the motion doctrine, and the funnel data notes on the conceptual side; QA's conceptual authorities, the concept format, and the persona canon on the implementation side. Each package's `MANIFEST.md` lists them with their reasons.
- **Paths are unchanged.** The builders keep their folder names inside each package. The one rewrite is the CSP builder's `../../context/`, which becomes `../../../context/` because the package sits one folder deeper.
- **`00-router/split-packages.py`** builds (`--build`) and verifies both packages: they must match their sources, and every path a package's agents cite must resolve inside it, apart from the two hand-over files. Run `--build` after any change to the builders, the router or a re-sync.
- Nothing in `csp-design-builder/`, `customer-design-builder/` or the router's lanes changed.

## 2026-10-26 (later) — both builders: leading-metric proof (Draft)

- `csp-design-builder/` gains `leading-metric-proof`; `customer-design-builder/` gains `customer-leading-metric-proof` (same method, byte-identical `metriccheck.py`, the customer milestone spine and First Recharge as the acquisition event). C3 step 5d, Gate C condition C-7, critic DC-C15, board section X.4b. Details: each builder's `CHANGELOG.md`.
- The customer copy is again ahead of Rukmum's repo: the same commit is added to `rukmumvatsalya/wiom-customer-design-builder` PR #1 (`MANIFEST.md`, "One recorded exception").

## 2026-10-26 — both builders: two concepts, JTBD proof, gap finder (Draft)

- `csp-design-builder/01-conceptual-design-agent/` now produces two concepts per run, proves each against the JTBDs (naming its systems-thinking paradigm) with the new `jtbd-proof` skill, scans each cold for gaps with the new `concept-gap-finder` skill, and lets the decider choose one at Gate C. The chosen concept is promoted to `SOLUTION_CONCEPT.md`, so the Implementation Design Agent and the router are unchanged. Details and what is left for the lock sitting: `csp-design-builder/CHANGELOG.md`, 2026-10-26.
- `customer-design-builder/`: the same architecture (Ashish Agrawal: "the architecture must be same"), made here first, ahead of Rukmum's repo, where the identical change is open as [PR #1](https://github.com/rukmumvatsalya/wiom-customer-design-builder/pull/1). It was meant for PR #86, which merged before it was pushed, so it lands in a follow-up PR. problem-diagnosis is vendored there, so the two-concept rules live in an overlay, `01-conceptual-design-agent/skills/customer-conceptual-design-agent/two-concepts.md`; new skills `customer-jtbd-proof` and `customer-concept-gap-finder`; the three checker scripts are byte-identical to the CSP builder's. Details: `customer-design-builder/CHANGELOG.md`, 2026-10-26. `sync-builders.sh` reports DRIFT for it until mirrored (`MANIFEST.md`, "One recorded exception").
- Outside the conceptual folders, both builders carry the same lock proposals: Lane Map rows, PROPOSED `JP-`/`CG-` prefixes, the per-concept values call point, the I0 (b) note.
- Not changed: `00-router/`.

## 2026-10-21 — the CSP builder reads the repo's `context/` live

- Ruling (Ashish Agrawal, 2026-10-21): the builders read Wiom's context from this repo's `context/` folder, not from a copy.
- `csp-design-builder/`: the 18-file snapshot `00-shared/rulebook/org-context/` (incl. `SNAPSHOT.md`) is removed; every reference now points at `../../context/` (relative to the builder root). New `00-shared/rulebook/ORG-CONTEXT.md` says where the layer lives and what a run records. The netbox-recovery note moved with the repo: `../../context/04-workflow-context/netbox-recovery/00-core.md`.
- `00-router/`: the terminology fallback and the `RT-TERM` check read `../context/` (the repo's `context/` beside this folder).
- Through the Wiom Builder, this folder and `context/` are checked out side by side at one pinned commit, so the same relative paths resolve on a builder's machine.
- Not changed: `customer-design-builder/` still carries its own `org-context` copy (byte-identical to Rukmum's repo; a change there goes to her repo first, then is synced in).

## 2026-10-15 — v1.0 DRAFT, built

- Created the folder: one home for the CSP and Customer design builders.
- Copied `Wiom Design Builder V1.0 (C+I)/` (this repo @ `4d765e6`) to `csp-design-builder/`, byte-identical, 181 files. The original stays in place.
- Copied `Wiom Customer Design Builder V1.0 (C+I)/` (`rukmumvatsalya/wiom-customer-design-builder` @ `98c4cf1`) to `customer-design-builder/`, byte-identical, 266 files.
- Vendored Dhruv's `wiom-problem-diagnosis` skill (this repo @ `4d765e6`) to `00-router/skills/wiom-problem-diagnosis/`, byte-identical, 6 files.
- New: the Router Agent (`design-builder-router`), its `ROUTING.md` format, `routing-critic-agent`, `sync-builders.sh`, and this folder's README, RUN_PROMPT and MANIFEST.
- No file inside either builder was changed.
- Cold review applied before first use (same day): the hand-off passes only the verbatim request; the diagnosis enters C1 through the builders' own problem-diagnosis §5 (the owner's answers, or evidence); the D1–D5 mapping is stated as partial, with D3.4 named; side rules reduced to two signals with an ordered table; carry-over duties (§3.1) added so returns and two-sided runs still fire after hand-off; critic checks K1, K4–K9 aligned.

## 2026-10-15 — moved into its home

- This folder now lives at `Wiom Design Builder V1.0 (C+I)/` and replaces that folder's old top-level contents, so the builders are not duplicated in the repo.
- The CSP builder moved from the folder's top level into `csp-design-builder/` as a pure rename (181 files, 100% similarity), so its git history follows it. Its contents did not change. It is no longer a copy; `sync-builders.sh` now checks only the Customer builder and Dhruv's skill.
- Wording: "Unified folder" became "this folder" throughout; README decision 1 recorded as ruled.
- Outside this folder: `skills/product/workflow-context/SKILL.md` now names both builders' `org-context` snapshots as derived copies.

## 2026-10-15 — renamed to V2.0

- The folder `Wiom Design Builder V1.0 (C+I)/` is renamed `Wiom Unified Design Builder (C+I) V2.0/` (a pure rename; contents and history unchanged). The two builders inside keep their own V1.0 names.
- Titles, the router's and critic's status lines (now v2.0 DRAFT), and folder-name references updated; entries above keep the name in use at the time.
- README: a note that this folder's V2.0 is not the builders' "V2 = Figma".
- Outside this folder: `skills/product/workflow-context/SKILL.md` points at the new name.
