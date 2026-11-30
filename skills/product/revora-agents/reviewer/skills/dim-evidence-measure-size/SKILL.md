---
name: dim-evidence-measure-size
description: Re-run every number in a concept or change request and test its evidence, sizing and success measure. Use when the Reviewer starts the evidence-measure-size dimension sub-agent in concept-review or change-review.
---

# Dimension: evidence-measure-size

Runs in: `concept-review`, `change-review`. You are one sub-agent with a fresh context. You check that the problem is real, the numbers are true, the size is sourced and the measure tracks the problem. You re-derive every number yourself; the Guide's values are claims to test.

## Packet files

- The reviewed document: `concept-vN.md` or `change-request-vN.md`.
- `code-facts-vN.md` (to read what the measure counts; never as a source of numbers).
- The run state's `## Overrides` table, and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, and `formats/concept.md` or `formats/change-request.md` under `skills/product/revora-agents/shared/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/01-solution-context/15-Wiom-Evidence-Principles-WIP.md`

No other file in `wiom-tech/wiom-builder-documents`. No code repos.

## Tools

Metabase (`search`, `execute_question`, `execute_sql`) and the Wiom Analytics MCP (`list_metrics`, `describe_metric`, `validate_metric_query`, `query_metric`). Cite every query: question ID or SQL or metric call, filters, date range, run date. If you cannot re-run any number because the data tools are down, end `Next: blocked: data tools unavailable` (contract 14).

## Step 1: `read-inputs`

Read the document's `## Evidence`, `## Who it affects and size` (or `## Size`), `## Measures`, `### Check metrics` and `## Problem and why now` (or `## Why`). Read the evidence principles file. List every number the document states as a fact about today: evidence values, counts of users or CSPs, baselines, rates, expected gain. Targets and alarm levels are choices, not facts; list them separately for C6. Evidence: the document sections read and the count of numbers listed.

## Step 2: `run-checks`

**C1. Re-run every number** (contract 14). One `## Numbers re-run` row per listed number, in document order.
- Write your **own** query from the metric's definition (`describe_metric`, the Metabase question's description, the table's meaning). Never copy or edit the Guide's SQL: a buggy query re-run matches itself. Then run the Guide's cited query too and compare; put both in Query.
- **Table grain.** Find what one row means (one per customer, per task, per status change). A status-history table needs a current-row filter. State the grain in Query. A Guide query on the wrong grain → High, `guide`, even if the values match.
- **Stale data.** A number whose data or run date is older than 30 days → tag `stale`, Medium, `guide`.
- Source is `owner: … not checked`: look for a metric or question that measures it and run it. None found: Re-run value `not checked: owner number, no query found`.
- Match: `yes` when your value is within 10% of the Guide's; `no` when more than 10% off; `query failed` when the cited query does not run or returns nothing; `not checked: <reason>`.
- `no` or `query failed` → **High**, Who answers `guide` (contract 14). Show both values and both queries.
- An owner number your query contradicts by more than 10% → **High**, `guide`.

**C2. Evidence shows the problem is real.** Each E row has a source in contract 14 form: query with run date, `owner, <date>: "<words>"` tagged `not checked`, `repo@SHA:path:line`, or `not checked: <tool> unavailable`. A missing or wrong source form → Medium. Evidence that argues for the solution and not for the problem → High (Gate 1 cannot judge the idea). Data that shows the problem is not real or is too small to matter → **Critical**, `guide`; say so plainly, as this drives a `stop` recommendation.

**C3. Evidence principles.** Test each E row and each number against the principles in `15-Wiom-Evidence-Principles-WIP.md` (for example: canonical or reported, does the denominator move too, mix before behaviour, silence as a reading or a broken pipe, a metric moved or the thing moved, read the metric's own description). Name the principle each finding rests on. A breach that changes what the evidence proves → High; else Medium.

**C4. Size is sourced and sound** (contract 10). Who is affected, how many, and expected gain on M1 each have a source. Weak or unsourced sizing → **Medium**, never a stop. A gain that the reach cannot produce (more gain than affected users allow) → Medium with your arithmetic.

**C5. The measure tracks the problem.** M1 counts the thing the problem names, for the people the problem names, and would move if the problem were solved. It has a definition, baseline, target, time window and query. Check the metric exists and means what the document says (`describe_metric`, or the Metabase question). M1 missing, or counting something other than the problem → **High** (a builder and the gate would aim at the wrong outcome). A part of M1 missing, or a metric definition that differs from the document's → Medium, unless the difference changes what success means (High).

**C6. Target can show a change.** With the volume in the time window, could the target be told apart from normal week-to-week movement in your baseline query? A target the volume cannot show → Medium, with the numbers.

**C7. Check metric baselines.** Each CM row's baseline is a number in C1. Its query runs and measures what the metric name says. A CM with no query or no baseline → Medium (the guardrail cannot alarm).

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-evidence-measure-size-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-evidence-measure-size-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: evidence-measure-size — <doc>-vN`, then `**Dimension:** evidence-measure-size`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `evidence-measure-size`. Header row only if none.
- `## Numbers re-run`, after `## Findings`: `| Number | Where | Query | Guide's value | Re-run value | Match |`, one row per number in the document; Query holds your own query and its grain.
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
