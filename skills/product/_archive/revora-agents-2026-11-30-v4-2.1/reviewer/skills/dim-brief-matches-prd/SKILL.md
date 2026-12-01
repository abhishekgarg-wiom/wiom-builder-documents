---
name: dim-brief-matches-prd
description: Check every design brief item cites real PRD IDs and every user-facing AC, state and message in the PRD has a brief item with matching copy. Use when the Reviewer starts the brief-matches-prd dimension sub-agent in prd-review.
---

# Dimension: brief-matches-prd

Runs in: `prd-review`. You are one sub-agent with a fresh context. You check the design brief and the PRD say the same thing, so design builds what the PRD asks (contract 13, Design brief).

## Packet files

- `design-brief-vN.md` and `prd-vN.md` (same N).
- The approved `concept-vN.md` (side and who the change lands on, for `## Who and when`).
- `code-facts-vN.md` (its `## Repos` names the repos you may read; screens that exist today).
- The run state's `## Overrides` table, and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, `formats/design-brief.md`, `formats/prd.md` under `skills/product/revora-agents/shared/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Step 1: `read-inputs`

Read both files in full. List every PRD item a user sees: each AC whose Then shows something to a customer or CSP, each state in the states section a user sees, each edge case outcome a user sees, each message or copy fixed in a V row or AC. Evidence: the brief's `**PRD:**` line and the count of user-facing PRD items.

## Step 2: `run-checks`

**C1. Same version.** The brief's `**PRD:**` names `prd-vN.md` with the same N. Different → **High**, `guide` (design would work from an old PRD).

**C2. Every brief item cites a real PRD ID.** Each row in `## Screens and moments`, `## Messages and copy` and `## States to design` names at least one R, US, AC, V or edge-case AC ID that exists in the PRD. No ID → Medium; an ID that does not exist → Medium; an ID that exists but says something else → High.

**C3. Every user-facing PRD item has a brief item.** Screens, messages and AC only; states belong to C5, so never raise one gap under both. For each item from step 1, find the brief row that covers it. One `## Checks run` row per item missing. A user-facing AC, state or message with no brief item → **High** (design would miss what the customer or CSP sees), `guide`.

**C4. Copy matches exactly.** Text in `## Messages and copy` that the PRD fixes matches the PRD's V row or AC word for word, with the same values and units. Different → **High**, `guide`. Copy the PRD does not fix carries `[OIn]` for design; missing marker → Low.

**C5. States to design.** Only `## States to design`. Empty, loading, error, first-time, at-limit, offline and old app version each have a row tied to an AC or edge case, wherever the PRD has that case. Missing where the PRD has it → Medium; High when it is on a money or service state screen.

**C6. What, not how.** Brief rows say what each screen or message must do, not how it looks (no colours, layout, components). A row that fixes a visual choice → Low.

**C7. No behaviour the PRD lacks.** A brief row that asks for behaviour no R or AC states → High, `owner` (design would build what the PRD did not approve).

**C8. Must not change.** `## Must not change` names what design must keep, consistent with the PRD's requirements. Contradiction → High.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-brief-matches-prd-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-brief-matches-prd-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: brief-matches-prd — <doc>-vN`, then `**Dimension:** brief-matches-prd`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `brief-matches-prd`. Header row only if none.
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
