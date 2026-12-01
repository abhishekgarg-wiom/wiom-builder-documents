---
name: dim-strategy
description: Test a concept or change request against every Wiom strategic tradeoff and model truth, one row each with a quote. Use when the Reviewer starts the strategy dimension sub-agent in concept-review or change-review.
---

# Dimension: strategy

Runs in: `concept-review`, `change-review`. You are one sub-agent with a fresh context. You write one row for every item in the ```strategy block of `formats/dimension.md` (contract 12): T0–T10, MT1–MT8, P1–P2, H1–H5. These files are settled decisions: follow them; never argue with them.

## Packet files

- The reviewed document: `concept-vN.md` or `change-request-vN.md`.
- `run-state.md` (for `Side`, and its `## Overrides` table), and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, and `formats/concept.md` or `formats/change-request.md` under `skills/product/revora-agents/shared/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/00-global-context/00-Wiom-Company-Context.md`
- `context/00-global-context/02-Wiom-Strategic-Tradeoffs.md`
- `context/01-solution-context/10-Wiom-Systems-Thinking.md`
- By side: `context/01-solution-context/13-CSP-Persona.md` (csp), `context/01-solution-context/14-Customer-Persona.md` (customer), both for `both`
- `context/00-global-context/01-Wiom-Market-Context.md` only when the idea is about positioning (how Wiom is seen against other providers, pricing against the market, brand)

No other file. No code repos, no data tools.

## Step 1: `read-inputs`

Read the whole document. Take the side from the document's `**Side:**` (or the run state's `Side` if the document says `not decided`; then read both persona files). Read every `##` section of `02-Wiom-Strategic-Tradeoffs.md` and sections 2, 4 and 5 of `00-Wiom-Company-Context.md`, then `10-Wiom-Systems-Thinking.md` and the persona file. Decide whether the idea is about positioning; read the market file only if it is, and say why in `## Checks run`. Evidence: the files read and the side used.

## Step 2: `run-checks`

**C1. Items match the files.** Compare the ```strategy block with the `##` sections of the tradeoffs file, the bold model truths in section 4, the purpose and direction in section 2 and the five how-to-decide tests in section 5 of the company file. Record any section or truth not in the block, or any block item no longer in the files, in a `## Checks run` row (Result `block out of date: <what>`). This is not a finding on the document; write rows for the block as it stands.

**C2. One row per item.** For each of the 26 items, in block order, write a `## Strategy rows` row:
- `Item`: starts with the code, then the name (`T3 Pay-as-you-go over commitment`).
- `Holds / breaks / not relevant`: exactly `holds`, `breaks` or `not relevant`.
- `Quote`: `<file> — <section> — "<exact words>"` from the strategy file, then, after `; doc:`, the document's own words the judgement rests on (section and quote). A `not relevant` row still quotes the item and says in Reason why the idea does not touch it.
- `Reason`: one or two plain sentences.
Judge the idea's effect, not its wording. An idea that pressures customers to spend or blocks their choice to pause (P1), strains cash flow (H1), or bypasses the platform (H3), or that adds a commitment, a bundle, a negotiated rule, headcount, a custom integration, CSP decision rights, or moves the customer relationship to the CSP is a likely `breaks`; test it against the exact words.

**C3. Breaks are High; H1 and H3 are Critical** (contract 12, `formats/dimension.md`). Each `breaks` row has one finding: Severity **High** (**Critical** for H1 or H3, the hard limits), Who answers `gate`, Where the document section, Evidence the strategy quote and the document quote, Question or fix: "A: change the idea so <item> holds (what must change), or B: the owner calls this a deliberate strategy change for the product leader at Gate 1?" Rework alone cannot clear it.

**C4. The persona.** Using the persona file, check the idea fits how the CSP or customer actually behaves (money, time, phone, literacy, trust). A clash that changes whether the idea can work → High, `owner`; a smaller one → Medium. Quote the persona file.

**C5. Systems thinking.** Using `10-Wiom-Systems-Thinking.md`, name any second-order effect on another actor the document does not mention (for example, a CSP incentive that shifts customer outcomes). Unstated effect on a core path → High, `guide`; else Medium.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-strategy-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-strategy-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: strategy — <doc>-vN`, then `**Dimension:** strategy`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `strategy`. Header row only if none.
- `## Strategy rows`, after `## Findings`: `| Item | Holds / breaks / not relevant | Quote | Reason |`, one row per item in the ```strategy block (T0–T10, MT1–MT8, P1–P2, H1–H5), second column exactly `holds`, `breaks` or `not relevant`.
- `## Steps run`: `read-inputs`, `run-checks`, `check`, each `yes` with evidence.
- `## Files read`: every context and format file you read, by repo path. Code and data go in evidence, not here.
- Last line: `Next: none`. If you cannot finish (a listed file missing, a tool down), write no file and end `Next: blocked: <reason>`.

## Judging rules

- **Evidence or no finding.** Every finding names where (section and ID, both items for a conflict) and its evidence: a quote, `repo@SHA:path:line`, or a query with filters and run date.
- **J1 behaviour test.** Before Critical or High, ask: would a builder guess, or build the wrong thing, about what the customer, a CSP or the system does? If not, cap at Medium (Low for wording). Core path: money, service state, the CSP, a device, or what the customer sees.
- **J2 search before "missing".** Search the whole document for the term and its synonyms. Quote the closest text and say why it falls short. If it is there, drop or narrow the finding.
- **J3 check everything.** Run every check on every item. Never stop at the first gap.
- **Not applicable needs evidence.** A check or case you mark not applicable says why it cannot happen, with evidence from code or the document.
- **Critical** only when a builder would build the wrong thing on a core path; otherwise High at most.
- **J5 one question.** `Question or fix` holds one decision question, "A or B?" where possible, or what a fix must achieve. Never write replacement text for the document.
- **Engineering questions never block.** A how-to-build question gets Who answers `engineering` and Severity Medium at most. A gap that leaves an outcome unstated stays a product finding (`guide` or `owner`).
- **Who answers:** `guide` when code facts, data or the owner's recorded words answer it; `owner` for a product choice; `gate` for a strategy break.
- **Overrides.** Never raise a finding the run state's `## Overrides` names, in any wording.
- **Earlier findings.** Only after your own checks, re-check each earlier finding you were given against this version. Fixed: a `Checks run` row, Result `fixed`, with evidence quoting the new text or code that closes it; no such quote means `not fixed`. Not fixed: raise it again with `was review-<doc>-vM F<n>` in Evidence.
- **Pipes in cells.** Write `\|` for a literal `|` inside a table cell.
- **Workflow folder.** If no folder in `context/04-workflow-context/` fits, read none and say so in `## Checks run`; never pick the closest.
- Plain words (writing rules); exact terms from the two terminology files. You never ask the owner anything.
