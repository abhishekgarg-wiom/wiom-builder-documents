---
name: dim-consistency
description: Check every value, term and unit is the same everywhere in a PRD, no two statements conflict, and every outside decision sits in a requirement. Use when the Reviewer starts the consistency dimension sub-agent in prd-review.
---

# Dimension: consistency

Runs in: `prd-review`. You are one sub-agent with a fresh context. You cover engineering's checks PV-04, PV-07 and PV-10, the pairwise conflict pass, and the values and units table.

## Packet files

- `prd-vN.md`.
- The approved `concept-vN.md` (values and decisions carried from it).
- `code-facts-vN.md` (names, roles and states the code uses; its `## Repos` names the repos you may read).
- `run-state.md` (answered open items and overrides are decisions), the latest gate-1 file.
- Your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, `skills/product/revora-agents/shared/formats/prd.md`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Step 1: `read-inputs`

Read the whole PRD, the approved concept, the run state and the gate-1 file if given. Evidence: files read.

## Step 2: `run-checks`

**C1 = PV-07. Each value, term and unit the same everywhere.** List every role, entity, status, number, threshold, unit, time window and boundary, with every place it appears (US, R, AC, flows, states, edge cases, V table, rollout, data, measures). Put the list's size in `## Checks run`. Any item with two values or meanings ("48 hours" in R3, "2 days" in an edge case; "to the paisa" against rounded display; an example amount outside its V band; one word for two things) → **High**; quote both places.

**C1b. Each V term against each AC use.** For every V row, check every AC that uses the term uses it in exactly the V meaning, no wider and no narrower (V says one state, an AC counts two). Mismatch → **High**.

**C1c. Each R against its ACs' scope.** The AC set for an R covers the same people, items and conditions the R names (R: "every Admin who got today's reminder", AC: "each of its Admins"). Mismatch → **High**.

**C1d. Story promises against requirements.** Each US promise (and the same promise in the size table or the problem section) is kept by its requirements. An R or D that narrows or contradicts a promise → **High**, `owner`: "A: change the story, or B: change the requirement?"

**C1e. Boundaries defined** (contract 13). Every period, window, day or record an item belongs to is defined (which window an entry falls in, by which date); "previous", "current", "today" have one meaning; whether a closed period can still change is stated and matches the states section. Undefined on a core path → **High**.

**C2. Values table complete.** Every value, limit, status and term from C1 has a V row with meaning and unit (contract 13). Missing → Medium; a V row whose value differs from the text → High (covered by C1 if already raised; do not raise twice).

**C3. Exact terms.** Every Wiom term matches the two terminology files, and every role or state name maps to one the code facts name ("Admin" against OWNER or MANAGER). A synonym for an official term, or an official term used in another sense → Medium; High when a builder could map it to the wrong thing (a different state, plan or party). Quote the official term.

**C4 = PV-10. No internal conflicts, pair by pair.** Compare, on purpose, every pair in each group: AC with AC; US with AC; US with US; and each section with each other section (requirements, flows, states, edge cases, values, rollout, data and reporting, non-functional needs, decisions log). Two statements that cannot both be true on a rule, value, limit, role, state or order of steps → **Critical** on a core path, else High. Name both items, what each says, and why both cannot hold. Record in `## Checks run` how many pairs you compared in each group.

**C5 = PV-04. Outside decisions written in.** List every decision found outside the requirements: the decisions log, answered open items in the run state and the PRD, overrides, the gate-1 file, the approved concept's review answers. Each decision that changes behaviour must sit in an R or AC (contract 13). One that sits only outside → finding titled "Decided, not yet in the PRD", keeping the severity the gap would have (High when a builder would build the old behaviour), Who answers `guide`; ask for the PRD update, not the question again.

**C6. Matches the concept's values.** Values carried from the approved concept (baselines, targets, limits, windows) match, or a D row says who changed them and why. Silent change → High.

**C7. Measures and guardrails use the PRD's terms.** M and CM definitions use the same terms and units as the requirements, and each CM has one definition. Mismatch → Medium.

**C8. Rollout against measures.** A rollout step that waits on a CM or M reads it over a window the step allows (a 28-day metric cannot gate after one 15-day window); a split rollout matches what the switches can do. Mismatch → Medium. The title and `idea:` match the approved scope → else Low.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-consistency-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-consistency-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: consistency — <doc>-vN`, then `**Dimension:** consistency`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `consistency`. Header row only if none.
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
