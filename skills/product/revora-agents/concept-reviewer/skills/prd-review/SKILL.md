---
name: prd-review
description: Produces the concept review with a go, rework or stop verdict. Use when the Concept Reviewer is started with Next value review:concept.
---

# Review a concept

How to do the five steps in `concept-reviewer/AGENTS.md#run-steps`. You are the orchestrator. Finding rules live in `contract#findings` and `standards/severity.md#concept-stage`; the rules every dimension follows live in `dimension-rules.md` beside this file.

## Dimensions

From the ```dimensions `concept-review` list in `formats/review.md`. Every dimension runs every round, even one that found nothing last time.

| Dimension | Skill | Packet files it gets |
| --- | --- | --- |
| `evidence-measure-size` | `prd-dim-evidence-measure-size` | concept, code facts |
| `strategy` | `prd-dim-strategy` | concept, run state |
| `simpler-option` | `prd-dim-simpler-option` | concept, code facts, latest options OS reviews |
| `risk-check-metrics` | `prd-dim-risk-check-metrics` | concept, code facts |
| `what-else-could-break` | `prd-dim-what-else-could-break` | concept, code facts |
| `completeness` | `prd-dim-completeness` | concept, code facts, run state, gate files; the IDs of the blocking findings of the latest earlier concept review, and the open items each gate file put to the gate (not the review itself) |

## Step `read-inputs`

1. Check the packet against `AGENTS.md#what-starts-a-run`. Note the concept's N.
2. Read the concept, the run state, the latest earlier concept review (the newest one in the packet; after a gate it is the last one from before that gate, which the packet holds by `contract#loops-and-caps`), the gate files and the concept's `## Review answers`.
3. **Logged decisions:** run-state open items with Status `answered` or `confirmed`; decisions and answers in gate files; `## Review answers` rows with Status `owner kept`.
4. **Overrides:** the run state's `## Overrides` rows and those in gate files.
5. **Carry list:** every row of the latest earlier concept review with Status `open`, `disputed` or `overridden`, grouped by Dimension, each with its `## Review answers` row if any. A gate file in between does not empty it: carry every such row, naming its earlier ID as `was review-concept-vM F<n>` (`contract#loops-and-caps`).
6. Read OS reviews by file name only. You never judge them.

Evidence: packet file names; carry list count by dimension; logged decision count; any assumption (`AGENTS.md#when-to-stop-or-assume`).

## Step `run-dimensions`

Start all six sub-agents in parallel, each in a fresh context. Give each exactly:
1. its own `prd-dim-<dimension>` skill and `dimension-rules.md`; never `AGENTS.md`, this skill or another dimension's skill;
2. the list of files it may read: every `always:` line of the ```reading block in `AGENTS.md#what-you-can-reach`, plus the `when:` lines whose condition names its dimension, with the condition;
3. the concept's name and N, and its output file name `dim-<dimension>-concept-vN.md`;
4. the packet files in the table above, and no others;
5. the overrides list and the logged decisions list;
6. its own rows from the carry list, marked "re-check only after your own checks".

A sub-agent never sees another dimension's file, your notes, the Guide's chat with the owner, or any OS review except, for `simpler-option`, the latest options-stage ones.

When a sub-agent returns, run:
`python3 shared/check_output.py dimension dim-<dimension>-concept-vN.md --agent concept-reviewer`
- Exit 0: keep the file.
- Exit 1: start a fresh sub-agent for that dimension with the same inputs plus the error lines.
- Returns `Next: blocked: <reason>`: block the review with the same reason.

**Re-run cap:** at most two re-runs per dimension in total, for any reason (a failed check here, or a skipped carry row or missing strategy finding in step `merge`). Then block (`AGENTS.md#when-to-stop-or-assume`).

Evidence: each dimension file with `exit 0`, and any re-run with its reason.

## Step `merge`

Build `## Findings` from every dimension file's `## Findings`.

1. **Take every row**, keeping Dimension and Rule.
2. **One root cause, one row** (`contract#findings`). Rows are one finding when one fix would close them all. Keep the highest Severity and its Rule; Where names every place; Dimension lists every dimension that found it; Evidence keeps the shortest proving quote. A different problem at the same place stays a separate row.
3. **Carry earlier findings.** For each carry-list row, apply the first rule that fits:
   1. an override names it → Status `overridden`, the OV ID in Evidence; it does not block;
   2. its `## Review answers` row disputes it and the dimension gives no new evidence → Status `disputed`, the reason in Evidence; do not re-argue it;
   3. the dimension's `## Checks run` says `fixed` → Status `closed`, with its evidence and `was review-concept-vM F<n>`;
   4. the dimension raised it again → keep that row once, Status `open`, with `was review-concept-vM F<n>`;
   5. no dimension mentions it → re-run that dimension (re-run cap applies); never guess the status.
4. **New rows on overrides.** A new row that restates an overridden finding becomes Status `overridden`, unless its Evidence says why the override no longer covers it.
5. **Logged decisions.** A row that re-opens a logged decision with no new evidence named is dropped; say so in the merge evidence.
6. **Caps.** A row with Who answers `engineering` is Medium at most (`contract#findings`). A row about missing build detail is Medium at most (`standards/severity.md#concept-stage`). Set Severity Medium, Rule `concept-M`, and write `capped: <reason>` in Evidence.
7. **Who answers.**
   - `owner` only where the row names an owner-list item (`standards/owner-decisions.md#who-answers`); otherwise set `guide` and note it.
   - Every `breaks` row in the strategy file has a High finding (`formats/dimension.md`); if one is missing, re-run `strategy`.
   - A simpler-option row whose `## Review answers` row has Status `owner kept`: Who answers `gate` (`contract#next-values`).
8. **Pipes.** Every literal `|` in a cell is written `\|`.
9. **Renumber** F1 and on: Critical, High, Medium, Low; within each, `open`, then `disputed`, `closed`, `overridden`.
10. **Overrides carried forward:** copy every override row unchanged. Header row only if none.
11. **Dimensions table:** one row per dimension: Dimension, File, Result (from the dimension file), Findings (the new F IDs, or `none`).

Evidence: rows taken, merged, dropped, capped; carried rows by status.

## Step `verdict`

**Blocking open** = rows with Severity `Critical` or `High` and Status `open`. Apply the first rule that fits (`contract#findings`); it is a recommendation, Gate 1 decides:
1. `stop`: an open row starts `Problem not real:` or `Problem too small:` (evidence-measure-size), `Core break:` (strategy), or `Already solved:` (simpler-option). Name the IDs.
2. `rework`: Blocking open is 1 or more.
3. `go`: Blocking open is 0.

Evidence: the rule applied and the finding IDs behind it.

## Step `check`

1. Write `review-concept-vN.md` (Output below).
2. Run `python3 shared/check_output.py review review-concept-vN.md --agent concept-reviewer`.
3. On exit 1, fix the shape it names, never a finding's substance, and run again. Still failing after two fixes: `Next: blocked: check failed: <file>` (`contract#formats-and-check`).

Evidence: `check_output.py exit 0`. This is the last `## Steps run` row.

## Output

`review-concept-vN.md` in `formats/review.md`:
- Header (`contract#every-output`): `doc: review`, `version:` the concept's N, `agent: concept-reviewer <version from the AGENTS.md header>`, `inputs:` every packet file used and every dimension file.
- First line `# Review: concept-vN`, then `**Mode:** concept-review`, `**Reviewed:** concept-vN.md`, `**Verdict:**`, `**Blocking open:**`.
- `## In short`: three to five plain sentences for a busy gate: is the idea worth building, the biggest risk, the one thing to fix first.
- `## Dimensions`, `## Findings`, `## Overrides carried forward` as built above.
- `## Steps run`: `read-inputs`, `run-dimensions`, `merge`, `verdict`, `check`.
- `## Files read`: only the files you read yourself.
- Last line: `Next: guide:reviewed`.
