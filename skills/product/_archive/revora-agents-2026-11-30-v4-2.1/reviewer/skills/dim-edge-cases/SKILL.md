---
name: dim-edge-cases
description: Test each requirement against the full edge-case list, including old app versions, and check every case that can happen has a stated outcome and an AC. Use when the Reviewer starts the edge-cases dimension sub-agent in change-review or prd-review.
---

# Dimension: edge-cases

Runs in: `change-review`, `prd-review`. You are one sub-agent with a fresh context. You cover engineering's check PV-27 with the full contract 13 list, old app versions included. You decide from code which cases can happen; a case that cannot happen needs no line.

## Packet files

- `prd-vN.md` or `change-request-vN.md`.
- `code-facts-vN.md`.
- The run state's `## Overrides` table, and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, and `formats/prd.md` or `formats/change-request.md` under `skills/product/revora-agents/shared/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Tools

Code repos (read). Metabase and the Wiom Analytics MCP for old app-version spread and how often a case happens today. If code repos cannot be reached, end `Next: blocked: code repos unavailable`.

## Step 1: `read-inputs`

Read the whole document and the code facts. List every R (in a change request, every R and every behaviour row). Evidence: the R count.

## Step 2: `run-checks`

**C1. Which cases can happen.** For each R, go through the list below. Decide from code and data whether the case can happen (a network call can time out; an app can be offline; a button can be tapped twice; a partner service can be down; a payment can fail). Record in `## Checks run` one row per R: the cases that can happen and why, and for each case that cannot, the evidence (`repo@SHA:path:line` or a document quote) that shows it cannot. "Not applicable" with no evidence counts as not checked. Never rule out partner outage or a dependency being down without naming every outside service and data source the R needs.

The list (contract 13, PV-27):
1. errors
2. retries, and reruns after a partial failure (check in code what a rerun does: what was already sent or written, and whether a guard blocks or repeats it)
3. timeouts
4. offline, fresh (nothing saved) and with saved data (a screen opened before: cached values or an error?)
5. two actions at once
6. the same action twice
7. payment failure and refund
8. partner outage
9. a service or data source this depends on being down or slow (each one, at each point it is read: list, total, detail)
10. empty state (zero items, a period with no entries, a count of 0)
11. first-time state
12. at-limit state
13. one person holding two roles (an owner who is also the Technician, an Admin who is also a customer): check in code whether one user can hold both, then what they get
14. who may not do it, and what happens when they try
15. old app versions (and old firmware) still in use
16. what must never happen

**C2 = PV-27. Each case that can happen has an outcome.** Search the whole document (edge cases table, AC, flows, requirements) for each case (J2). The outcome must say what the customer or CSP sees, the end state and by when. No stated outcome → **Critical** on a money or device path, **High** on another core path, Medium otherwise. Quote the closest text.

**C3. Each edge case row has an AC.** Each row in `## Edge cases and failure behaviour` (or `## Edge cases`) names an AC that exists and tests that outcome. Missing or wrong AC → High on a core path, else Medium.

**C4. Old app versions.** From data, the versions in use over the last 30 days and their share; from code, what each would do after the change. An old version that would show wrong money, state or service, with no stated outcome → **High**; old-version behaviour unstated but harmless → Medium. Name the version and share.

**C5. Must never happen.** For money, device custody, entitlement and what the customer is told, the document states what must never happen (double charge, service cut while paid, device marked returned when not). Missing on a core path → High.

**C6. Outcomes agree.** An edge outcome that contradicts an R, an AC or a flow → High (Critical on money or device); quote both.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-edge-cases-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-edge-cases-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: edge-cases — <doc>-vN`, then `**Dimension:** edge-cases`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `edge-cases`. Header row only if none.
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
