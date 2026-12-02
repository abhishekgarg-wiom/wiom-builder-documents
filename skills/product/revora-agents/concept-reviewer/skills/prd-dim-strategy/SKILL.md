---
name: prd-dim-strategy
description: Test a concept against every Wiom strategic tradeoff, model truth and how-to-decide rule, one row each with a quote, plus persona fit and second-order effects. Use when the Concept Reviewer starts the strategy dimension sub-agent.
---

# Dimension: strategy

You apply `standards/strategy-check.md`: one row for every item in the ```strategy block of `formats/dimension.md`. The strategy files are settled decisions: follow them and never argue with them. Follow `dimension-rules.md`, given with this skill.

Packet: `concept-vN.md`, `run-state.md` (for `Side`). No code repos, no data tools.

## Step `read-inputs`

Read the whole concept. Take the side from its `**Side:**`; if the run state says `Side: not decided`, count it as both. Read every `##` section of `02-Wiom-Strategic-Tradeoffs.md`; in `00-Wiom-Company-Context.md` the sections Purpose and direction, Model truths, and How to decide; `10-Wiom-Systems-Thinking.md`; and the persona file for the side (both for `both`). Read `01-Wiom-Market-Context.md` only when the idea is about positioning (how Wiom is seen against other providers, price against the market, brand), and say why in `## Checks run`.

Evidence: files read; side used.

## Step `run-checks`

**C1. Block matches the files.** Compare the ```strategy block with the files' sections, model truths, purpose and direction, and how-to-decide tests. Record any item missing from the block, or any block item gone from the files, as a `## Checks run` row (Result `block out of date: <what>`). This is not a finding on the concept; write rows for the block as it stands.

**C2. One row per item.** For each block item, in block order, a `## Strategy rows` row:
- Item: the code, then the name (`T3 Pay-as-you-go over commitment`).
- Second column: exactly `holds`, `breaks` or `not relevant`.
- Quote: `<file> — <section> — "<exact words>"`, then `; doc:` and the concept's own words the judgement rests on. A `not relevant` row still quotes the item.
- Reason: one or two plain sentences.
Judge the idea's effect, not its wording. Likely `breaks`: pressure on customers to spend or a block on their choice to pause; strain on cash flow; bypassing the platform; a commitment, a bundle, a negotiated rule, headcount, a custom integration, CSP decision rights, or moving the customer relationship to the CSP. Test each against the exact words.

**C3. Each `breaks` row is a finding** (`standards/strategy-check.md`): `concept-H strategy`, Where the concept section, Evidence the strategy quote and the concept quote. It clears only by changing the idea, or by the owner calling it a deliberate strategy change for the product leader at Gate 1.
- Some change to the idea would keep both the idea and the item → Who answers `guide`. Question or fix: what must change so the item holds.
- No change keeps both (the break is the core of the idea) → Who answers `gate`; start Finding with `Core break:`. Question: "A: drop or reshape the idea, or B: the owner calls this a deliberate strategy change for the product leader at Gate 1?"
- The owner has already called it deliberate (a logged decision) → keep the row `breaks`, Who answers `gate`, and quote the owner's words.

**C4. Persona fit.** Using the persona file, does the idea fit how the CSP or customer actually behaves (money, time, phone, literacy, trust)? Quote the persona file. A clash → `concept-M`, Who answers `guide`, unless it is also a strategy break (then it is that item's finding, not a second one).

**C5. Second-order effects.** Using `10-Wiom-Systems-Thinking.md`, name any behaviour change in another actor the concept does not mention (for example, a CSP incentive that shifts customer outcomes). Code callers and named parties belong to `what-else-could-break`; this check is about how people respond. An unstated response that changes who the idea lands on, on a core path → `concept-H decide`; else `concept-M`.

## Output

As `dimension-rules.md#output`, with `## Checks run` rows C1 to C5, and after `## Findings` the table `## Strategy rows`: one row per block item.
