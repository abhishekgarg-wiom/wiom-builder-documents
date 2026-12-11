# MANIFEST — Solution to Design V3.0

Status: v2.0 DRAFT, awaiting Ashish Agrawal's lock · Built 2026-11-23 (pass-E and happy-flow speed-ups 2026-11-25; the storyboard at Gate W·V 2026-11-26; the agent owns the solution within its mandate 2026-11-30; shipped screens from the screenshot repos 2026-12-01; plain words, phase files and stretches 2026-12-02; lean start reads 2026-12-04; the Review 1 working prototype 2026-12-05) in `wiom-tech/wiom-builder-documents`. Self-contained: everything a run reads is in this folder, except the app repos it builds and reads.

Contents: 1 Files in this folder · 2 Copied lanes (CSP) · 3 Copied lanes (customer) · 4 Read as reference · 5 Org context and outside sources · 6 Checks

## 1. Files in this folder

| Path | Role |
|---|---|
| `README.md` | What the folder is, the flow, the gates, new vs reused, the apps, rulings and gaps |
| `RUN_PROMPT.md` | The prompt to paste, with the PRD and the builder's name |
| `HOW_IT_WORKS.md` | The run in one page, with the plain step names people see |
| `IMPROVEMENTS.md` | What changed and why, with the test evidence moved out of the procedure |
| `MANIFEST.md` | This file |
| `CHANGELOG.md` | Versions |
| `VERSION` | One line: the procedure's version; whoever copies the folder outside git adds the commit. S0 reads it for the notebook's `Folder:` line when the folder is not a git repo |
| `VENDORED.md` | Generated: where every copied file came from, the content hash, the one path rewrite, and the file list with hashes |
| `csp-design-builder/` | Copied: the CSP builder's implementation half (§2), with the conceptual files its lanes cite |
| `customer-design-builder/` | Copied: the customer builder's implementation half (§3), with the same |
| `context/` | Copied: the repo's org context, without its top-level `_maintainer/` (§5) |
| `01-solution-to-design-agent/README.md` | Agent card |
| `01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md` | **The procedure: the agent.** S0–X1, Gates W·V, L·F, F, L·E, E; Lane Map; launch rules; the alias table and the overrides are in `01-solution-to-design-agent/skills/solution-to-design-agent/phases/reused-lanes.md`; hard rules R1–R13 |
| `01-solution-to-design-agent/READING_MAP.json` | What the operator, each stretch and each lane read at the start, with a size budget (`s2dcheck.py budget`) |
| `01-solution-to-design-agent/skills/solution-to-design-agent/phases/phase-1-understand.md` | Phase 1: S0 to Gate W·V, the base commit, the standing rulings (stretches 1a, 1b, 1r) |
| `01-solution-to-design-agent/skills/solution-to-design-agent/phases/phase-2-main-journeys.md` | Phase 2: pass F to Gate F, Gate L·F and locks by exception (stretches 2s, 2a, 2b) |
| `01-solution-to-design-agent/skills/solution-to-design-agent/phases/phase-3-what-can-go-wrong.md` | Phase 3: pass E to Gate E, reconcile steps, the amends check, the HOLD path (stretches 3s, 3a, 3b) |
| `01-solution-to-design-agent/skills/solution-to-design-agent/phases/phase-4-hand-over.md` | Phase 4: X1, `SOLUTION_PACKAGE.md`, the hand-off messages, X2 (stretches 4s, 4) |
| `01-solution-to-design-agent/skills/solution-to-design-agent/reference/lane-map.md` | §3 Lane Map: who owns what; when the operator may hold a lane's pen |
| `01-solution-to-design-agent/skills/solution-to-design-agent/reference/run-files.md` | §5: where every file of a run goes |
| `01-solution-to-design-agent/skills/solution-to-design-agent/reference/two-apps.md` | §10: two apps in one PRD |
| `01-solution-to-design-agent/skills/solution-to-design-agent/reference/prd-changes.md` | §11: a new PRD version, or a PRD that is wrong |
| `01-solution-to-design-agent/skills/solution-to-design-agent/reference/screenshot-repos.md` | Override 16 in full: reading the screenshot repos, picking, copying, pairing and dating a capture; passed to every code-truth launch |
| `01-solution-to-design-agent/skills/solution-to-design-agent/reference/base-commit.md` | The base-commit drift check in full (moved out of phase 1) |
| `01-solution-to-design-agent/skills/solution-to-design-agent/reference/change-rounds.md` | Small changes after a gate: how they are logged and re-checked |
| `01-solution-to-design-agent/skills/solution-to-design-agent/reference/hold-path.md` | The hold path: fixing a QA HOLD or coverage BLOCK by the narrowest rebuild |
| `01-solution-to-design-agent/skills/solution-notebook/SKILL.md` | `MISSION_NOTEBOOK.md` format: sections, statuses, gate-log lines, flag ledger and prefixes; points to the starter |
| `01-solution-to-design-agent/skills/solution-notebook/gate-log-lines.md` | Every gate-log line's exact form, looked up when a line is written |
| `01-solution-to-design-agent/skills/solution-notebook/starter-template.md` | The empty `MISSION_NOTEBOOK.md`, read at S0 only |
| `01-solution-to-design-agent/skills/solution-workflow-board/SKILL.md` | S4c: rules for the workflow page, the full text the Gate W·V page links to |
| `01-solution-to-design-agent/skills/solution-workflow-board/template.html` | S4c: the page template |
| `01-solution-to-design-agent/skills/solution-workflow-board/build_board.py` | S4c: builds `SOLUTION_WORKFLOW.html` from the run's files and checks the page against them |
| `01-solution-to-design-agent/skills/solution-storyboard/SKILL.md` | S4e and Gate W·V: build, publish and read back the storyboard page; the lock; the PNG export |
| `01-solution-to-design-agent/skills/solution-storyboard/kit/storyboard.html` | S4e: the page template (the review desk, the kit's design-system parts, the review store) |
| `01-solution-to-design-agent/skills/solution-storyboard/kit/build_storyboard.py` | S4e: checks `storyboard.json`'s structure, embeds the captures, writes `STORYBOARD.html` and `STORYBOARD.md`; `--png` exports each screen for Gate F |
| `01-solution-to-design-agent/skills/solution-storyboard/kit/PARTS.md` | The kit's parts, the design-system component each stands for, and its tokens |
| `01-solution-to-design-agent/skills/flow-prototype/SKILL.md` | F9, E9: the pass prototype from the APK, through the V2.0 apk-handoff kit |
| `01-solution-to-design-agent/skills/flow-prototype/emu.sh` | One emulator session for the whole run: `up`, `fresh`, `net`, `down` (override 13) |
| `01-solution-to-design-agent/skills/flow-prototype/capture_run.py` | Runs the kit's capture without babysitting: `plan`, `run` (keep-going, loader screens without a UI dump, every dump capped), `time` (seconds per step on one walk), `merge`, `kill`, `burst`; tested by `checks/test_capture_run.py` |
| `01-solution-to-design-agent/skills/flow-prototype/app_prototype.py` | X1: `build` writes the tech `prototype.html` (built and checked locally, never published) from the kit's capture (real captures, recorded taps; phone frame on desktop, full screen on a phone), `shots` the 3-width screenshot check, `responsive` the kit page's phone-fit copy; tested by `checks/test_app_prototype.py` |
| `01-solution-to-design-agent/agents/prd-reader-agent.md` | S1: `PRD_TRACE.md` |
| `01-solution-to-design-agent/agents/solution-critic-agent.md` | S1b, S4b, E12: independent check in PRD, WORKFLOW and COVERAGE modes |
| `01-solution-to-design-agent/agents/solution-workflow-agent.md` | S4: `SOLUTION_WORKFLOW.md` |
| `01-solution-to-design-agent/agents/storyboard-agent.md` | S4d: `storyboard.json`, and each change round at Gate W·V |
| `01-solution-to-design-agent/agents/review-prototype-agent.md` | S4f: `REVIEW1_PROTOTYPE.html` + `.md`, the Review 1 working prototype and its one review link (every flow and known corner case, every channel side by side, a switch per open decision, solution notes, simulator, case picker, `?selftest=1`); the builder's standing rules |
| `01-solution-to-design-agent/agents/corner-case-agent.md` | E0: `CORNER_CASES.md`, cold |
| `01-solution-to-design-agent/agents/stretch-runner.md` | Runs one stretch (the work between two human stops) for the operator and returns the messages, questions and hand-over |
| `01-solution-to-design-agent/agents/learning-agent.md` | X2: `LEARNINGS.md`, the ledger updated, at most three proposals |
| `01-solution-to-design-agent/formats/prd-trace-format.md` | Format of `PRD_TRACE.md` |
| `01-solution-to-design-agent/formats/workflow-format.md` | Format of `SOLUTION_WORKFLOW.md` |
| `01-solution-to-design-agent/formats/storyboard-format.md` | Format of `storyboard.json`, `STORYBOARD.md` and `STORYBOARD_REVIEW.md` |
| `01-solution-to-design-agent/formats/corner-cases-format.md` | Format of `CORNER_CASES.md`, with the twelve classes |
| `01-solution-to-design-agent/formats/coverage-format.md` | Format of `COVERAGE.md` |
| `01-solution-to-design-agent/formats/talking-card.md` | The short card for every message to a person |
| `01-solution-to-design-agent/formats/talking-to-people.md` | The full rulebook for messages, questions, approvals and plain blocks |
| `01-solution-to-design-agent/formats/critic-examples.md` | Real catches, false alarms and misses from past runs; the critic and corner-case agents read it before judging |
| `01-solution-to-design-agent/learning/LEDGER.md` | The memory across runs: scores, the watch list, changes on trial |
| `01-solution-to-design-agent/learning/DECISIONS.md` | Past decisions that apply beyond one feature, offered as suggestions (S0) |
| `01-solution-to-design-agent/learning/proposals/README.md` | Where the learning helper's proposals go, and how one is approved |
| `01-solution-to-design-agent/checks/s2dcheck.py` | Mechanical checks: `ids`, `trace`, `workflow`, `storyboard`, `reviewproto` (the Review 1 prototype's coverage table reaches every `HF-`, `CC-`, surface and open decision), `corners`, `coverage`, `paths` (this folder's own files resolve inside it), `context` (every org-context path a customer lane cites exists in `context/`, override 9), `amends` (every pass-F line a pass-E file no longer holds, §8), `baseline` (every shipped-screen capture names its screenshot source and is a byte-identical copy of it, override 16), `plain`, `score`, `delegated`, `budget`, `logline`, `names` |
| `01-solution-to-design-agent/checks/sync_lanes.py` | Copies the lanes and the org context in (`--build`) or verifies them, against their sources or against `VENDORED.md` |
| `01-solution-to-design-agent/checks/ds_index.py` | Writes `<run>/<app>/DS_INDEX.md`, the table of contents of the copied design system the components lane reads first (written while Gate W·V waits) |
| `01-solution-to-design-agent/checks/words_sync.py` | Keeps the app's words equal to copy's `OUTPUT.md` without a build lane: `check`, `apply`, `same`, `quote`, `uses` (override 14) |
| `01-solution-to-design-agent/checks/test_ds_index.py` | 3 tests: headings and tables with their lines, code blocks skipped, the folder's copy indexes |
| `01-solution-to-design-agent/checks/test_s2dcheck.py` | Each check passes on the fixture and fails on a broken copy; the fixture's storyboard builds into a page; the customer lanes' context paths resolve in `context/`; `amends` lists changed pass-F rows; `baseline` fails a changed, unsourced or missing capture; the copies match `VENDORED.md` |
| `01-solution-to-design-agent/checks/test_words_sync.py` | Tests for `words_sync.py` |
| `01-solution-to-design-agent/checks/test_build_board.py` | Tests for the workflow page builder |
| `01-solution-to-design-agent/checks/fixtures/` | A synthetic example run (an invented payout-delay PRD, its trace, workflow, storyboard with a generated stand-in capture, corner cases, coverage and `flow.json`). Not a real PRD |
| `revora-agents/README.md` | The Revora version: three agents, how to set them up in Revora, what is tested and what is not |
| `revora-agents/shared/contracts.md` | The shared rules for the three Revora agents: steps and `Next:` values, run state, handoff note, packets, gates and replies, loop caps, and the sixteen places Revora changes this procedure (RV-1 to RV-13) |
| `revora-agents/shared/formats/` | Masters of the two formats the Revora agents write: `handoff-note.md`, `run-state.md` |
| `revora-agents/guide/AGENTS.md`, `revora-agents/guide/skills/` | Design Guide: prompt and 10 skills (`s2d-intake` … `s2d-package`, with `s2d-storyboard` for Gate W·V) |
| `revora-agents/critic/AGENTS.md`, `revora-agents/critic/skills/` | Design Critic: prompt and 6 skills (`s2d-prd-critique` … `s2d-coverage`) |
| `revora-agents/builder/AGENTS.md`, `revora-agents/builder/skills/` | App Builder: prompt and 4 skills (`s2d-baseline` … `s2d-handoff`) |
| `revora-agents/scripts/` | `check_output.py` (master format check; each skill carries a copy), `sync_copies.py`, 21 tests on a synthetic run in `fixtures/` |

## 2. Copied lanes, CSP side

Root: `csp-design-builder/` in this folder (written `<CSP>` in the procedure), copied from Wiom Unified Design Builder (C+I) V2.0. Used for the CSP app and the Technician App.

| Stage | Lane | Path |
|---|---|---|
| S2, any | code-truth-agent | `<CSP>/00-shared/agents/code-truth-agent.md` |
| S3 | persona-brief | `<CSP>/01-conceptual-design-agent/skills/persona-brief/SKILL.md` |
| F1, E1 | journey-agent | `<CSP>/02-implementation-design-agent/agents/journey-agent.md` |
| F2, E2 | hierarchy-agent | `<CSP>/02-implementation-design-agent/agents/hierarchy-agent.md` |
| F3, E3 | ui-elements-agent | `<CSP>/02-implementation-design-agent/agents/ui-elements-agent.md` |
| F4, E4 | wiom-motion §9 | `<CSP>/02-implementation-design-agent/skills/wiom-motion/SKILL.md` |
| F5, E5 | spec-author-agent | `<CSP>/02-implementation-design-agent/agents/spec-author-agent.md` |
| E6 (pass F: none, override 4) | visual-render | `<CSP>/02-implementation-design-agent/skills/visual-render/SKILL.md` |
| F7, E7 | copy-agent | `<CSP>/02-implementation-design-agent/agents/copy-agent.md` |
| F7, E7 | csp-copy-critic-agent (English cold read, copy check C39) | `<CSP>/02-implementation-design-agent/agents/csp-copy-critic-agent.md` |
| F8, E8 | ui-builder | `<CSP>/02-implementation-design-agent/agents/ui-builder.md` |
| F9, E9, X1 | apk-handoff (and its kit) | `<CSP>/02-implementation-design-agent/skills/apk-handoff/SKILL.md` |
| F10, E10 | wioms-way | `<CSP>/00-shared/agents/wioms-way.md` |
| E11 | design-qa-agent | `<CSP>/02-implementation-design-agent/agents/design-qa-agent.md` |
| on demand | attention-agent | `<CSP>/02-implementation-design-agent/agents/attention-agent.md` |
| on demand | comms-agent | `<CSP>/02-implementation-design-agent/agents/comms-agent.md` |
| on demand | language-agent | `<CSP>/02-implementation-design-agent/agents/language-agent.md` |
| on demand | measurement-agent | `<CSP>/02-implementation-design-agent/agents/measurement-agent.md` |
| on demand | ds-steward-agent | `<CSP>/02-implementation-design-agent/agents/ds-steward-agent.md` |
| every lane | Boundary Map | `<CSP>/00-shared/rulebook/README.md` |

## 3. Copied lanes, customer side

Root: `customer-design-builder/` in this folder (written `<CUS>`), copied from the same. Used for the customer app.

| Stage | Lane | Path |
|---|---|---|
| S2, any | customer-code-truth-agent | `<CUS>/00-shared/agents/customer-code-truth-agent.md` |
| S3 | customer-persona-brief | `<CUS>/01-conceptual-design-agent/skills/customer-persona-brief/SKILL.md` |
| F1, E1 | customer-journey-agent | `<CUS>/02-implementation-design-agent/agents/customer-journey-agent.md` |
| F2, E2 | customer-hierarchy-agent | `<CUS>/02-implementation-design-agent/agents/customer-hierarchy-agent.md` |
| F3, E3 | customer-ui-elements-agent | `<CUS>/02-implementation-design-agent/agents/customer-ui-elements-agent.md` |
| F3→F4, E3→E4 | customer-payment-flows-agent (checkpoint) | `<CUS>/02-implementation-design-agent/agents/customer-payment-flows-agent.md` |
| F3→F4, E3→E4 | customer-recharge-understanding-agent (checkpoint) | `<CUS>/02-implementation-design-agent/agents/customer-recharge-understanding-agent.md` |
| F4, E4 | wiom-motion §9 | `<CUS>/02-implementation-design-agent/skills/wiom-motion/SKILL.md` |
| F5, E5 | customer-spec-author-agent | `<CUS>/02-implementation-design-agent/agents/customer-spec-author-agent.md` |
| E6 (pass F: none, override 4) | customer-visual-render | `<CUS>/02-implementation-design-agent/skills/customer-visual-render/SKILL.md` |
| F7, E7 | customer-belief-stabilization-agent (chat-key gate) | `<CUS>/02-implementation-design-agent/agents/customer-belief-stabilization-agent.md` |
| F7, E7 | customer-copy-agent | `<CUS>/02-implementation-design-agent/agents/customer-copy-agent.md` |
| F7, E7 | customer-copy-critic-agent (English cold read, copy check C40) | `<CUS>/02-implementation-design-agent/agents/customer-copy-critic-agent.md` |
| F8, E8 | customer-ui-builder | `<CUS>/02-implementation-design-agent/agents/customer-ui-builder.md` |
| F9, E9, X1 | customer-apk-handoff (and its kit) | `<CUS>/02-implementation-design-agent/skills/customer-apk-handoff/SKILL.md` |
| F10, E10 | customer-wioms-way | `<CUS>/00-shared/agents/customer-wioms-way.md` |
| E11 | customer-design-qa-agent | `<CUS>/02-implementation-design-agent/agents/customer-design-qa-agent.md` |
| on demand | customer-attention-agent | `<CUS>/02-implementation-design-agent/agents/customer-attention-agent.md` |
| on demand | customer-comms-agent | `<CUS>/02-implementation-design-agent/agents/customer-comms-agent.md` |
| on demand | customer-language-agent | `<CUS>/02-implementation-design-agent/agents/customer-language-agent.md` |
| on demand | customer-measurement-agent | `<CUS>/02-implementation-design-agent/agents/customer-measurement-agent.md` |
| on demand | customer-ds-steward-agent | `<CUS>/02-implementation-design-agent/agents/customer-ds-steward-agent.md` |
| every lane | Boundary Map | `<CUS>/00-shared/rulebook/README.md` |

## 4. Read as reference, never run as the operator

| Path | Why |
|---|---|
| `<CSP>/02-implementation-design-agent/skills/implementation-design-agent/SKILL.md` | The rules the procedure points to: the copy-stage gate, Gate L, the I1b baseline, I11 and I12 |
| `<CUS>/02-implementation-design-agent/skills/customer-implementation-design-agent/SKILL.md` | The same for the customer side, plus its checkpoints and chat-key belief gate |
| `<CSP>/00-shared/skills/mission-notebook/SKILL.md` | The notebook format this folder's notebook is built on |
| `<CSP>/00-shared/skills/wiom-design-ux/workflow-inventory.md` | The map of Wiom's workflows, for the workflow agent |
| `<CSP>/00-shared/rulebook/README.md` §2e, `<CUS>/00-shared/rulebook/README.md` §2f | The list of Wiom's code repos and the read-only rule |
| `<CSP>/README.md`, `<CUS>/README.md` | Each builder's "Alias table" for the V.0 names in its files, passed with every launch |

## 5. Org context and outside sources

| Source | Where | Read by |
|---|---|---|
| Wiom Operational and System Terminology | `context/00-global-context/Wiom-Operational-Terminology.md`, `Wiom-System-Terminology.md` | prd-reader (§3 terms); language and copy (flag-only) |
| Company, solution, OS and workflow context | `context/` (entry point `context/context-index.md`) | the CSP builder's lanes, through `<CSP>/00-shared/rulebook/ORG-CONTEXT.md`; the customer builder's lanes too, in place of their own snapshot (procedure override 9) |
| `https://github.com/wiom-tech/wiom-csp-app-apr09` (`master`) | outside: an app repo | S2, F8, E8 (CSP app) |
| `https://github.com/wiom-tech/customer-app-kotlin` (`main`) | outside: an app repo | S2, F8, E8 (customer app) |
| `https://github.com/wiom-tech/csp-app-screenshots` (`main`, private) | outside: the CSP app's Maestro screenshots | S2, F1b, E1b: the baseline's captures (override 16) |
| `https://github.com/wiom-tech/customer-app-screenshots` (`main`, private) | outside: the customer app's Maestro screenshots | S2, F1b, E1b: the baseline's captures (override 16) |
| The other read-only repos in the Boundary Maps | outside | code-truth, when a lane needs them |

## 6. Checks

Run from inside this folder:

```bash
python3 01-solution-to-design-agent/checks/s2dcheck.py paths
```

```bash
python3 01-solution-to-design-agent/checks/s2dcheck.py context
```

```bash
python3 01-solution-to-design-agent/checks/sync_lanes.py
```

```bash
python3 -m unittest discover -s 01-solution-to-design-agent/checks -v
```

`paths` checks every backticked path and every relative link in this folder's own Markdown, expanding `<CSP>` and `<CUS>`, and fails on any that leads outside the folder. `sync_lanes.py` verifies the copies: against their sources when the folder sits in the repo, or against `VENDORED.md` when it stands alone. To refresh the copies after their sources change, run `sync_lanes.py --build` from a clone of the repo and commit the result.
