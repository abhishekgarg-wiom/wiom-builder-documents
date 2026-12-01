---
name: dim-scope-bound
description: Check a PRD and its design brief add nothing past the approved concept's first slice and pull nothing from out of scope or later. Use when the Reviewer starts the scope-bound dimension sub-agent in prd-review.
---

# Dimension: scope-bound

Runs in: `prd-review`. You are one sub-agent with a fresh context. You guard contract 9: the PRD cannot add scope past the approved first slice; a needed addition goes back to Gate 1 as a re-submission.

## Packet files

- `prd-vN.md` and `design-brief-vN.md`.
- The approved `concept-vN.md` (the one `**Approved concept:**` names).
- `code-facts-vN.md` (its `## Repos` names the repos you may read).
- `run-state.md` (overrides, answered open items), the latest gate-1 file.
- Your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, `formats/prd.md`, `formats/concept.md`, `formats/design-brief.md` under `skills/product/revora-agents/shared/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Step 1: `read-inputs`

Read the approved concept's `## Scope` (`**First slice:**`, `**Out of scope:**`, `**Later:**`), `## Solution concept` and `**Chosen:**`. Then read the whole PRD and design brief. Evidence: the first slice, out-of-scope and later lists, quoted.

## Step 2: `run-checks`

**C1. The PRD names the same approved concept.** `**Approved concept:**` matches the concept you were given, and the PRD's `**First slice:**`, `**Out of scope:**` and `**Later:**` match the concept's, or a D row records a gate decision that changed them. A silent change → **High**, `guide`.

**Who answers.** Every scope-creep finding (C2–C5) is Who answers `owner`.

**C2. Every item inside the first slice.** For each US, R, AC, flow, SF row, data change and rollout step, decide: inside the first slice, or past it. One `## Checks run` row per item past it. Past the slice with no gate decision → **High**, Who answers `owner`. Question: "A: drop it from this PRD, or B: send it back to Gate 1 as added scope?"

**C3. Nothing from out of scope or later.** Any item that does something the concept lists as out of scope or later → **High**, `owner`, same question.

**C4. Same rung.** The PRD builds the option the concept chose (`**Chosen:**`), not a higher rung. A PRD that grows the solution to a higher rung → High, `owner`.

**C5. The design brief adds nothing.** Each screen, message or state in the brief serves something in the PRD's first slice. A screen or behaviour past it → High, `owner`.

**C6. Scope added after Gate 1 went back.** If the run state or the PRD records scope added after Gate 1, there is a newer concept version and a gate-1 re-submission for it (contract 3). Missing → High, `guide`.

Inside-scope detail that only makes the slice buildable (an error message, an edge case outcome, a rollback) is not added scope.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-scope-bound-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-scope-bound-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: scope-bound — <doc>-vN`, then `**Dimension:** scope-bound`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `scope-bound`. Header row only if none.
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
