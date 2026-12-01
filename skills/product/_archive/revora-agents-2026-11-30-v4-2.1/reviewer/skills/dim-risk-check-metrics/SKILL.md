---
name: dim-risk-check-metrics
description: Test the risk ratings, check metrics, side effects and tradeoffs of a concept, change request or PRD against code and data. Use when the Reviewer starts the risk-check-metrics dimension sub-agent in concept-review, change-review or prd-review.
---

# Dimension: risk-check-metrics

Runs in: `concept-review`, `change-review`, `prd-review`. You are one sub-agent with a fresh context. You check contract 10: risk rated from code on scope, impact area and undo; every check metric with a working query and a true baseline; side effects that match the callers you find yourself.

## Packet files

- The reviewed document: `concept-vN.md`, `change-request-vN.md` or `prd-vN.md`.
- `code-facts-vN.md` (its `## Callers and consumers` only after C4).
- The run state's `## Overrides` table, and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, and the reviewed document's format under `skills/product/revora-agents/shared/formats/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Tools

Code repos (read). Metabase and the Wiom Analytics MCP to run CM queries. If code repos, or both data tools, cannot be reached, end `Next: blocked: <tool> unavailable`.

## Step 1: `read-inputs`

Read the document's risk table (`Scope`, `Impact area`, `Undo`), `**Risk:**`, `### Check metrics`, `**Side effects:**`, `**Tradeoffs:**`, and the sections that say what changes (solution concept, behaviour today and after, requirements, affected surfaces). Read the code facts' `## Repos` and `## Facts`. Evidence: sections read.

## Step 2: `run-checks`

**C1. Scope rating.** From code, list the services, screens, states and data the change touches. Compare with the Scope row. Rated lower than the code shows → **High**, `guide` (a wrong rating can put a risky change on the small path). Reason missing → Medium.

**C2. Impact area rating.** Does the change touch money, device custody, entitlement, legal meaning, or how many users it reaches? Check in code (what the touched code writes or decides) and data (reach). Under-rated → **High**, `guide`.

**C3. Undo rating.** Is there a real config flag, value revert or contained code path? Find it in code. Claimed flag not found, or undo rated easier than the code shows → **High**, `guide`.

**C4. Overall risk.** `**Risk:**` is the highest of the three (contract 10). Lower than the highest → High. In a change request, any area rated high, by you or the document → High, `guide`, and say "high is never small" (the merge reads this for `switch-to-full`).

**C5. Side effects from your own callers.** Derive callers and consumers of what changes yourself: services, jobs, events, metrics, reports, apps (search for every reader and writer of the touched config, record, endpoint or event). Only then read the code facts' `## Callers and consumers`. Each caller whose behaviour or numbers change and that `**Side effects:**` does not name: a party would see something different with no stated outcome → **High**, `guide`; else Medium. Each caller the code facts miss → Medium, `guide`.

**C6. Check metrics exist for what could get worse.** For each side effect and each touched core path, is there a CM row that would show harm? Missing → Medium (a missing guardrail does not make a builder guess), or High when the harm would hit money or service state and no other CM would show it.

**C7. Each CM works.** Each CM row has Metric, Why it could move, Query, Baseline, Alarm level. Run each query yourself. Query does not run → **High**, `guide` (contract 14). Your baseline more than 10% off the stated one → **High**, `guide`, with both values. Query measures something other than the metric name → Medium. Alarm level with no reason, or inside normal movement of your baseline → Medium.

**C8. Tradeoffs.** `**Tradeoffs:**` says what we give up. Empty or "none" while your reading shows a cost (a slower path, a lost option, a cost to a CSP) → Medium.

In `prd-review`, the CM rows are the guardrails under `### Check metrics`; run every check above on them.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-risk-check-metrics-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-risk-check-metrics-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: risk-check-metrics — <doc>-vN`, then `**Dimension:** risk-check-metrics`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `risk-check-metrics`. Header row only if none.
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
