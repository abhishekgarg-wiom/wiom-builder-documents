---
name: dim-flows-states
description: Test that every flow that needs a Mermaid diagram has one, that each diagram matches the text, and that every state change, timer and path end is named. Use when the Reviewer starts the flows-states dimension sub-agent in prd-review.
---

# Dimension: flows-states

Runs in: `prd-review`. You are one sub-agent with a fresh context. You cover engineering's checks PV-22 to PV-26 against contract 13 (Flows, States).

## Packet files

- `prd-vN.md`.
- `code-facts-vN.md` (states and transitions that exist today).
- The run state's `## Overrides` table, and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, `skills/product/revora-agents/shared/formats/prd.md`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Step 1: `read-inputs`

Read the whole PRD. List every flow the text describes (in requirements, AC, edge cases, solution text), whether or not it has an FL row, and every status the text names. Read the code facts for today's states and the workflow `00-core.md` for how the workflow runs. Evidence: the flow list and status list.

## Step 2: `run-checks`

**C1 = PV-22. Flows that need a diagram have one.** A flow needs a Mermaid diagram when it has 3 or more steps, a branch, more than one actor or system, a status change, a timer or retry, data moving between systems, or rules on combined conditions (contract 13). One `## Checks run` row per flow. Needs one and has none: text unclear and several actors, a status change or money → **High**; text clear → Medium; the core flow not defined at all → **Critical**. `None needed: <reason>` that is wrong by the trigger list → High.

**C2 = PV-23. Diagram matches the text.** Every step, actor, branch, name and number in each diagram matches the requirements, AC, rules and V table, with nothing extra. Contradiction → **High**; only labels differ → Low.

**C2b. Every failure path: diagram against AC.** For each failure, rerun and guard branch, walk the diagram path and the AC that tests it side by side: same guard meaning ("already sent" or "already claimed"), same place the guard is written, same end state. A rerun after a partial failure that the diagram lets through and an AC blocks (or the reverse) → **High**. One `## Checks run` row per failure path.

**C3 = PV-24. Every state change has a trigger; every timer a start and end.** A state the text calls final or closed that an AC or edge case still changes → **High**. In the state diagram and transitions table, each change names what causes it; each timer names when it starts, when it stops and what happens when it runs out. Missing → **High**. A status changes in the text with no state diagram (and the section says `No status changes.`) → High.

**C4 = PV-25. Every path ends in a named end state.** Every path, failures included, ends in a named state in the FL row's End states and the diagram. A money or device path with no end state → **Critical**; any other path → High. "Unknown", "pending" with no exit, or a dead end counts as none.

**C5 = PV-26. Failure paths shown.** Each flow shows timeout, failure, duplicate, offline and partner-down paths where they can happen, with a failure branch at every point a system or data source is read (a list load, a total, a detail, not only the last step) (judge "can happen" from the actors and systems in the flow and from code: a network call can time out, a partner can be down, a button can be tapped twice). A failure path the text covers but the diagram omits → Medium. One nothing covers → **High** on a core path (raise as an edge-case gap), else Medium.

**C6. States match today.** States and names the PRD uses for existing states match the code and the terminology files. A different name for an existing state → Medium (High if a builder could map it to the wrong state). A new state the PRD adds with no trigger in or out → High.

**C7. Mermaid only.** Every diagram is a ```mermaid block that parses (balanced, one diagram type per block). Not Mermaid, or broken syntax → Medium.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-flows-states-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-flows-states-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: flows-states — <doc>-vN`, then `**Dimension:** flows-states`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `flows-states`. Header row only if none.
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
