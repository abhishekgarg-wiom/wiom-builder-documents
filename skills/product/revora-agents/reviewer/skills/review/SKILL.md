---
name: review
description: Run a Reviewer mode end to end by starting one sub-agent per dimension, merging their files into one review and setting the verdict. Use when the PRD Reviewer is started with Next value review:concept, review:change or review:prd.
---

# Review: orchestration

Contents: Dimensions per mode · Step read-inputs · Step run-dimensions · Step merge · Step verdict · Step check · Output

Follow `AGENTS.md` for modes, packets, allowed files and findings rules. This skill says how to run each required step.

## Dimensions per mode

From the ```dimensions block of `formats/review.md`. Every dimension runs every time, even when an earlier round found nothing.

| Dimension | concept-review | change-review | prd-review |
| --- | --- | --- | --- |
| evidence-measure-size | yes | yes | |
| strategy | yes | yes | |
| simpler-option | yes | yes | |
| risk-check-metrics | yes | yes | yes |
| what-else-could-break | yes | yes | yes |
| completeness | yes | | yes |
| small-change-bar | | yes | |
| requirement-ac-quality | | yes | yes |
| edge-cases | | yes | yes |
| flows-states | | | yes |
| consistency | | | yes |
| scope-bound | | | yes |
| brief-matches-prd | | | yes |

## 1. Step `read-inputs`

1. Check the packet against `AGENTS.md` section 3. Required file missing → `Next: blocked: missing input: <file>`.
2. Read the reviewed document, the run state, the latest earlier review of the same kind (if any) and the reviewed document's `## Review answers`.
3. Note from the run state: `Side`, the `## Overrides` rows, and open items of Kind `finding`.
4. Build the carry list: every row of the latest earlier review with Status `open`, `disputed` or `overridden`. Group it by Dimension. Note each row's `## Review answers` entry, if any.
5. Do not read OS reviews beyond their file names. Do not read any dimension's extra context files.

Evidence: the packet file names, and the carry list count by dimension.

## 2. Step `run-dimensions`

For each dimension in the mode's list, start one sub-agent with a fresh context. Start them in parallel. Give each one exactly:
1. its brief, `skills/dim-<dimension>/SKILL.md` (and nothing from other dimensions' skills);
2. the mode, the reviewed document name and N, and the output file name `dim-<dimension>-<doc>-vN.md`;
3. the packet files its skill lists under "Packet files", and no others;
4. permission to read only the context files `AGENTS.md` section 5 lists for that dimension;
5. the run state's `## Overrides` table;
6. its own rows from the carry list, with their `## Review answers` entries, marked "read only after your own checks".

A sub-agent never sees another dimension's file, reasoning or results, the OS reviews, or your notes. The Guide's conversation with the owner does not exist for it.

When a sub-agent returns, run the check on its file:
`python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-<dimension>-<doc>-vN.md --agent reviewer`
- Exit 0: keep it.
- Exit 1: start a fresh sub-agent for that dimension with the same inputs plus the check's error lines. At most two re-runs; still failing → `Next: blocked: dim-<dimension>-<doc>-vN.md fails the check: <first error>`.
- A sub-agent that ends `Next: blocked: <reason>` blocks the whole review with the same reason.

Evidence: each dimension file name with `exit 0`.

## 3. Step `merge`

Build `## Findings` from every dimension file.

1. **Take every row** from every dimension file's `## Findings`, keeping its Dimension.
2. **One row per root cause** (contract 8). Rows are the same finding when one fix would close them all, even if they point at different IDs (a term defined one way in V and used wider in three AC is one root cause). Keep one row: the highest severity, Where naming every place, Dimension listing every dimension that found it (`consistency, requirement-ac-quality`), Evidence the shortest quote that proves it plus the dimensions, never the joined evidences. A different problem at the same place stays separate.
3. **Carry earlier findings.** For each row on the carry list:
   - the dimension's `## Checks run` says it re-checked the row and the fix holds → one row with Status `closed`, the dimension's evidence, and `was review-<doc>-vM F<n>` in Evidence;
   - the dimension raised it again → keep the dimension's row once, Status `open`, with `was review-<doc>-vM F<n>` in Evidence;
   - the `## Review answers` entry is `disputed` and the fix is not confirmed → Status `disputed`, the owner's reason in Evidence; do not re-argue it;
   - an override names it → Status `overridden`, the OV ID in Evidence;
   - no dimension mentions it (the dimension skipped it) → this is a dimension failure: re-run that dimension (step 2 rules), do not guess the status.
4. **Respect overrides.** Drop any new row that raises an overridden finding in any wording. If the document changed so that the override no longer covers the problem, keep the row and say why in Evidence.
5. **Severity caps.** A row with Who answers `engineering` is at most Medium (`capped: engineering question`). A Critical row where a builder would not build the wrong thing on a core path (money, service state, the CSP, a device, what the customer sees) becomes High (`capped: not a core-path wrong build`). Strategy H1 and H3 breaks stay Critical.
6. **Who answers.** Every strategy `breaks` row has a finding with Who answers `gate` (High; Critical for H1, H3); if one is missing, re-run the dimension. Every scope-creep finding (from `scope-bound`, or any row about scope past the first slice) is Who answers `owner`. A simpler-option finding the owner kept a higher rung on, with a reason in `## Review answers`, is Who answers `gate`.
6b. **Pipes.** Every literal `|` inside a cell is written `\|`.
7. **Renumber** F1 and on: Critical, then High, then Medium, then Low; within each, open before disputed, closed and overridden.
8. **Overrides carried forward:** copy every row of the run state's `## Overrides` unchanged. Header row only if none.
9. **Dimensions table:** one row per dimension in the mode's list: Dimension, File (`dim-<dimension>-<doc>-vN.md`), Result (`pass` or `findings`, from the dimension file), Findings (the new F IDs, or `none`).

Evidence: `## Findings`, with the count of rows from dimension files, duplicates merged, carried rows by status.

## 4. Step `verdict`

**Blocking open** = number of rows with Severity `Critical` or `High` and Status `open`. Write it in `**Blocking open:**`.

`go`, `small-ok` and `ready` need `**Blocking open:** 0`. Apply the first rule that fits.

`concept-review` (contract 8 review verdicts; a recommendation to Gate 1, people decide; a `stop` sends the concept to Gate 1 with no fix loop):
1. `stop`: the evidence shows the problem is not real or too small to matter (a Critical finding from `evidence-measure-size` saying so), or a strategy `breaks` row sits at the core of the idea so that no change to the idea keeps it, or the idea fully exists already (simpler-option shows an O0 or O1 that solves the whole problem with nothing new to build). Name the finding IDs.
2. `rework`: one or more blocking findings.
3. `go`: zero blocking findings.

`change-review`:
1. `switch-to-full`: any small-change bar item fails in `dim-small-change-bar-*` (its `## Checks run` rows for bar items 1–7), or the change's risk rates high on any area. This verdict is binding: the Guide must write `Next: guide:switch-full`. It wins over `rework`.
2. `rework`: one or more blocking findings, with the bar holding.
3. `small-ok`: zero blocking findings and all seven bar items hold.

`prd-review`:
1. `rework`: one or more blocking findings.
2. `ready`: zero blocking findings.

Evidence: the rule number applied and the finding IDs behind it.

## 5. Step `check`

1. Re-run the check on every dimension file (they may not change after step 2; if one fails now, go back to step 2 for that dimension).
2. Write the review, then run:
`python3 <repo root>/skills/product/revora-agents/shared/check_output.py review review-<doc>-vN.md --agent reviewer`
3. On exit 1, fix what it names (shape only; never change a finding's substance to pass) and run again. Hand off only on exit 0.

Evidence: `check_output.py exit 0` for the review and for each dimension file.

## Output

`review-<doc>-vN.md`, in `formats/review.md`:
- Header (contract 6): `doc: review`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` every packet file used and every dimension file.
- `# Review: <doc>-vN`, then `**Mode:**`, `**Reviewed:** <doc>-vN.md`, `**Verdict:**`, `**Blocking open:**`.
- `## In short`: three to five plain sentences: is the idea or document sound, the biggest risk, the one thing to fix first. Plain words for a busy owner or gate (writing rules).
- `## Dimensions`, `## Findings`, `## Overrides carried forward` as built above.
- `## Steps run`: `read-inputs`, `run-dimensions`, `merge`, `verdict`, `check`, each `yes` with evidence.
- `## Files read`: only the files you read yourself (contract, writing rules, formats, terminology files).
- Last line: `Next: guide:reviewed`.
