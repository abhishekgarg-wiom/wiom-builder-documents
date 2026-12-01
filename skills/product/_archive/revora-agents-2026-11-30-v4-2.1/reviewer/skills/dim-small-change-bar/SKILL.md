---
name: dim-small-change-bar
description: Re-derive each of the seven small-change bar items from code and data, independently of the Guide, and fail any item that does not clearly hold. Use when the Reviewer starts the small-change-bar dimension sub-agent in change-review.
---

# Dimension: small-change-bar

Runs in: `change-review`. You are one sub-agent with a fresh context. You decide whether this change may stay on the small path (contract 11). Every item must hold, each backed by your own searches. When unsure, the item fails: a failed item makes the verdict `switch-to-full`, which binds the Guide.

## Packet files

- `change-request-vN.md`: read `## Why`, `## Behaviour today and after`, `## Requirements`, `## Acceptance criteria`, `## Rollback`, `## Risk and check metrics` first; read its `## Small-change bar` table only after C7.
- `code-facts-vN.md`: `## Repos` and `## Facts` first; `## Searches` and `## Callers and consumers` only after C7.
- The run state's `## Overrides` table, and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, `skills/product/revora-agents/shared/formats/change-request.md`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Tools

Code repos (read). Metabase and the Wiom Analytics MCP for events, metrics and app versions. If code repos cannot be reached, end `Next: blocked: code repos unavailable` (an unchecked bar item cannot hold).

## Step 1: `read-inputs`

Read the change request sections named above and the code facts' `## Repos` and `## Facts`. List each behaviour that changes and where. Evidence: the list.

## Step 2: `run-checks`

One `## Checks run` row per bar item, Check written `Bar 1` … `Bar 7`, Result `holds` or `fails`, Evidence your own searches and locations. Run each from code yourself.

**C1 = Bar 1. One existing workflow, services it already uses.** Find every service the change touches. More than one workflow, or a service the workflow does not call today → fails.

**C2 = Bar 2. Nothing new.** No new state, entity, data field, table, event, service, integration or screen flow. Read what the requirements and AC need; if any needs one of these to exist, it fails.

**C3 = Bar 3. No money, custody, entitlement, legal meaning or OS-owned rule.** Trace what the touched code decides or writes. Any of these touched, even indirectly (a value that feeds a price, a plan, a refund, device return, a CSP payout, a term the customer agrees to, a rule an OS owns) → fails. You flag "OS-owned rule touched" only as a bar fail; never judge the OS rule itself.

**C4 = Bar 4. Every caller and consumer listed.** Re-derive callers yourself: config read by several services, events, analytics and metrics, reports, old app versions in use (data for version spread). Classify every hit.

**C5 = Bar 5. Behaviour fits in AC with no open question.** Every behaviour change has AC with exact values; no open OI row; no AC needs a product choice not yet made.

**C6 = Bar 6. Named rollback.** The `**Rollback:**` names a config flag, value revert or contained code path, and you find it in code (or confirm the value revert is a single config change).

**C7 = Bar 7. Worth doing.** A three-line why, one line on simpler options, a risk rating that is low or medium, and check metrics with query and baseline are present. Risk high on any area → fails.

Now read the change request's `## Small-change bar` and the code facts' `## Searches` and `## Callers and consumers`.

**C8. Findings.** Each bar item that fails → one finding, Severity **High**, Who answers `guide`, Where `Small-change bar, item <n>`, Evidence your search and location, Question or fix "Move to the full path (verdict switch-to-full)". Each item the change request says `holds` with evidence your search contradicts → name that in the same finding. Each caller you found that the code facts miss → Medium, `guide`.

`**Result:** pass` only when all seven hold and you raised no finding.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-small-change-bar-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-small-change-bar-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: small-change-bar — <doc>-vN`, then `**Dimension:** small-change-bar`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `small-change-bar`. Header row only if none.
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
