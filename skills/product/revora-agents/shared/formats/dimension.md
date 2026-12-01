# Format: dimension result

Written by the Concept Reviewer, one per dimension per review, concept stage only. Saved as `dim-<dimension>-concept-vN.md`, e.g. `dim-strategy-concept-v2.md`. `<dimension>` is one of the six in the ```dimensions block of `formats/review.md`. The merged review lists every dimension with its file. A dimension with nothing wrong still writes its file, with the checks it ran and an empty findings table.

First line after the header: `# Dimension: <dimension> — concept-vN`, then `**Dimension:** <id>`, `**Reviewed:** concept-vN.md`, `**Result:** pass | findings`.

| Section | What goes in it |
| --- | --- |
| Checks run | One row per check in the dimension's brief: what was checked, result, evidence. |
| Findings | The one findings table (`contract#findings`). Rule is the concept rule code from `standards/severity.md#concept-stage` (`concept-H strategy`), optionally followed by ` borderline`; its letter must match the Severity. Header row only if none. |

Three dimensions must add one more table, after `## Findings` (the script checks it by `**Dimension:**`): `strategy` adds `## Strategy rows` with one row per item in the ```strategy block below (`standards/strategy-check.md`); `simpler-option` adds `## Own ladder`, built before reading the Guide's ladder; `evidence-measure-size` adds `## Numbers re-run`, one row per number in the document.

```format
headings:
- ## Checks run
- ## Findings
tables:
## Checks run => | Check | Result | Evidence |
## Findings => | ID | Severity | Rule | Dimension | Where | Finding | Evidence | Why it matters | Question or fix | Who answers | Status |
fields:
- **Dimension:**
- **Reviewed:**
- **Result:**
steps:
- read-inputs
- run-checks
- check
```

```dimension-tables
strategy: ## Strategy rows => | Item | Holds / breaks / not relevant | Quote | Reason |
simpler-option: ## Own ladder => | Rung | Option | Expected effect on M1 | Evidence |
evidence-measure-size: ## Numbers re-run => | Number | Where | Query | Guide's value | Re-run value | Match |
```

Strategy items: every `##` section of `02-Wiom-Strategic-Tradeoffs.md`, and, from `00-Wiom-Company-Context.md`, every bold model truth, the purpose and direction, and the five how-to-decide tests. Update this block when those files change.

```strategy
T1 Platform over infrastructure
T2 The customer belongs to Wiom, not the CSP
T3 Pay-as-you-go over commitment
T4 Unbundled over bundled
T5 Low revenue per customer and high volume
T6 Many small CSPs over few large ones
T7 Neutral rules over negotiated ones
T8 CSPs are heard but do not decide
T9 Automation over headcount
T10 Open protocols over custom integrations
T0 The one that governs the rest
MT1 PM-WANI, shared capacity and variable costs
MT2 Transport independence
MT3 Long-term customer value: affordability plus curated choice
MT4 Platform
MT5 Product
MT6 Financial
MT7 Operational
MT8 Bharat
P1 Purpose: Don't settle never justifies pressuring customers to spend or denying their choice to pause
P2 Direction: 50 crore Indians, access then curation
H1 How to decide 1, cash-flow fit
H2 How to decide 2, scale
H3 How to decide 3, platform
H4 How to decide 4, Bharat
H5 How to decide 5, automation
```

Each Strategy rows `Item` cell starts with the item's code (`T3`, `MT5`); the script checks every code is present and the second column is `holds`, `breaks` or `not relevant`. A `breaks` row needs a High or Critical finding in `## Findings` (`concept-H strategy`).
