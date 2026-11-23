# MANIFEST — Solution to Design V1.0

Status: v1.0 DRAFT, awaiting Ashish Agrawal's lock · Built 2026-11-23 on `wiom-tech/wiom-builder-documents` main `e213bb5`.

Contents: 1 Files in this folder · 2 Reused lanes (CSP) · 3 Reused lanes (customer) · 4 Read as reference · 5 Outside sources · 6 Checks

## 1. Files in this folder

| Path | Role |
|---|---|
| `README.md` | What the folder is, the flow, the gates, new vs reused, the apps, rulings and gaps |
| `RUN_PROMPT.md` | The prompt to paste, with the PRD and the builder's name |
| `MANIFEST.md` | This file |
| `CHANGELOG.md` | Versions |
| `01-solution-to-design-agent/README.md` | Agent card |
| `01-solution-to-design-agent/skills/solution-to-design-agent/SKILL.md` | **The procedure: the agent.** S0–X1, Gates W, L·F, F, L·E, E; Lane Map; launch rules and alias table; hard rules R1–R12 |
| `01-solution-to-design-agent/skills/solution-notebook/SKILL.md` | `MISSION_NOTEBOOK.md` format: sections, statuses, gate-log lines, flag ledger and prefixes, starter |
| `01-solution-to-design-agent/skills/solution-workflow-board/SKILL.md` | S4c: rules for the Gate W page |
| `01-solution-to-design-agent/skills/solution-workflow-board/template.html` | S4c: the page template |
| `01-solution-to-design-agent/skills/flow-prototype/SKILL.md` | F9, E9: the pass prototype from the APK, through the V2.0 apk-handoff kit |
| `01-solution-to-design-agent/agents/prd-reader-agent.md` | S1: `PRD_TRACE.md` |
| `01-solution-to-design-agent/agents/solution-critic-agent.md` | S1b, S4b, E12: independent check in PRD, WORKFLOW and COVERAGE modes |
| `01-solution-to-design-agent/agents/solution-workflow-agent.md` | S4: `SOLUTION_WORKFLOW.md` |
| `01-solution-to-design-agent/agents/corner-case-agent.md` | E0: `CORNER_CASES.md`, cold |
| `01-solution-to-design-agent/formats/prd-trace-format.md` | Format of `PRD_TRACE.md` |
| `01-solution-to-design-agent/formats/workflow-format.md` | Format of `SOLUTION_WORKFLOW.md` |
| `01-solution-to-design-agent/formats/corner-cases-format.md` | Format of `CORNER_CASES.md`, with the twelve classes |
| `01-solution-to-design-agent/formats/coverage-format.md` | Format of `COVERAGE.md` |
| `01-solution-to-design-agent/checks/s2dcheck.py` | Mechanical checks: `ids`, `trace`, `workflow`, `corners`, `coverage`, `paths` |
| `01-solution-to-design-agent/checks/test_s2dcheck.py` | 20 tests: each check passes on the fixture and fails on a broken copy |
| `01-solution-to-design-agent/checks/fixtures/` | A synthetic example run (an invented payout-delay PRD, its trace, workflow, corner cases, coverage and `flow.json`). Not a real PRD |

## 2. Reused lanes, CSP side

Root: `../Wiom Unified Design Builder (C+I) V2.0/csp-design-builder/` (written `<CSP>` in the procedure). Used for the CSP app and the Technician App.

| Stage | Lane | Path |
|---|---|---|
| S2, any | code-truth-agent | `<CSP>/00-shared/agents/code-truth-agent.md` |
| S3 | persona-brief | `<CSP>/01-conceptual-design-agent/skills/persona-brief/SKILL.md` |
| F1, E1 | journey-agent | `<CSP>/02-implementation-design-agent/agents/journey-agent.md` |
| F2, E2 | hierarchy-agent | `<CSP>/02-implementation-design-agent/agents/hierarchy-agent.md` |
| F3, E3 | ui-elements-agent | `<CSP>/02-implementation-design-agent/agents/ui-elements-agent.md` |
| F4, E4 | wiom-motion §9 | `<CSP>/02-implementation-design-agent/skills/wiom-motion/SKILL.md` |
| F5, E5 | spec-author-agent | `<CSP>/02-implementation-design-agent/agents/spec-author-agent.md` |
| F6, E6 | visual-render | `<CSP>/02-implementation-design-agent/skills/visual-render/SKILL.md` |
| F7, E7 | copy-agent | `<CSP>/02-implementation-design-agent/agents/copy-agent.md` |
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

## 3. Reused lanes, customer side

Root: `../Wiom Unified Design Builder (C+I) V2.0/customer-design-builder/` (written `<CUS>`). Used for the customer app.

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
| F6, E6 | customer-visual-render | `<CUS>/02-implementation-design-agent/skills/customer-visual-render/SKILL.md` |
| F7, E7 | customer-belief-stabilization-agent (chat-key gate) | `<CUS>/02-implementation-design-agent/agents/customer-belief-stabilization-agent.md` |
| F7, E7 | customer-copy-agent | `<CUS>/02-implementation-design-agent/agents/customer-copy-agent.md` |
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
| `../Wiom Unified Design Builder (C+I) V2.0/README.md` | The list of Wiom's code repos and the read-only rule |

## 5. Outside sources

| Source | Read by |
|---|---|
| `../context/00-global-context/Wiom-Operational-Terminology.md`, `Wiom-System-Terminology.md` | prd-reader (§3 terms); language and copy (flag-only) |
| `https://github.com/wiom-tech/wiom-csp-app-apr09` (`master`) | S2, F8, E8 (CSP app) |
| `https://github.com/wiom-tech/customer-app-kotlin` (`main`) | S2, F8, E8 (customer app) |
| The other read-only repos in V2.0's README | code-truth, when a lane needs them |

## 6. Checks

```bash
python3 "Solution to Design V1.0/01-solution-to-design-agent/checks/s2dcheck.py" paths
```

```bash
python3 -m unittest discover -s "Solution to Design V1.0/01-solution-to-design-agent/checks" -v
```

Both are run from the repo root. `paths` checks every backticked path and every relative link in this folder's Markdown, expanding `<CSP>` and `<CUS>`.
