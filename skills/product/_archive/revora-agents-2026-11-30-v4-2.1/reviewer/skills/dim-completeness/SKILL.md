---
name: dim-completeness
description: Check a concept or PRD has every required part filled with substance and covers everything the approved concept and decisions hold. Use when the Reviewer starts the completeness dimension sub-agent in concept-review or prd-review.
---

# Dimension: completeness

Runs in: `concept-review`, `prd-review`. You are one sub-agent with a fresh context. You check that nothing required is missing or empty. In `prd-review` you cover engineering's checks PV-01, PV-03, PV-28, PV-29, PV-30, PV-31 and PV-32.

## Packet files

- `concept-review`: `concept-vN.md`, `code-facts-vN.md`, `run-state.md`, the latest gate-1 file if any, the latest earlier concept review (for C3 only).
- `prd-review`: `prd-vN.md`, the approved `concept-vN.md`, `code-facts-vN.md`, `run-state.md`, the latest earlier PRD review (for C3 only), the latest gate-1 file.
- Your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, `formats/concept.md` and `formats/prd.md` under `skills/product/revora-agents/shared/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Tools

Code repos (read), to confirm surfaces and dependencies. If they cannot be reached, end `Next: blocked: code repos unavailable`.

## Step 1: `read-inputs`

Read the whole reviewed document and its format file. In `prd-review` also read the whole approved concept and the run state's open items and overrides. Evidence: files read.

## Step 2: `run-checks`

### In `concept-review`

**C1. Every section has substance.** Each section in `formats/concept.md` exists and says something real (not "TBD", "n/a" with no reason, or a copy of another section). Empty problem, evidence, measures, options or scope → **High** (Gate 1 cannot judge); others → Medium.

**C2. Required lines.** `**Chosen:**`, `**First slice:**`, `**Out of scope:**`, `**Later:**`, `**Side effects:**`, `**Tradeoffs:**` each say something. The first slice is a thing someone could build and see move M1. Missing or vague first slice → High.

**C3. Review answers.** Every blocking finding of the latest earlier review has a row in `## Review answers` (contract 8). Missing → High, `guide`.

**C4. Who it lands on.** `## Who it affects and size` names every party the change lands on (customers, CSPs, Wiom teams such as support or ops), confirmed against the workflow `00-core.md` and code. A party the change touches and the document leaves out → High if they would see different behaviour; else Medium.

**C5. Already exists.** `## Already exists` has CF IDs that exist in the code facts, or says what was searched. Missing CF links → Medium.

**C6. Open items.** Every `[OIn]` has a row; every open row is in the text or is Kind `finding`; Kind, For and Status use contract 7 values. Broken → Low (shape) or Medium when an open question hides a product choice.

### In `prd-review`

**C1 = PV-01. Required sections present and filled.** Every section in `formats/prd.md`, in order, not empty. Story, requirement, AC, flow (or a reasoned `None needed`), states or edge case section empty → **Critical**. Measure or rollout section empty → Medium.

**C2 = PV-03. Matches the approved concept and decisions.** Map every point of the approved concept (problem, each M row, each part of the first slice, each part of the solution concept) to a US or R; one `## Checks run` row per point. A point with no US or R → **High**, `guide`. A requirement that contradicts a logged decision, a gate-1 decision or an answered open item → High. Open blockers from gates sit in open items.

**C3. Review answers.** Every blocking finding of the latest earlier PRD review has a row in `## Review answers`. Missing → High, `guide`.

**C4 = PV-28. Every affected surface named.** From code, list the surfaces the change touches (backend, customer app, partner app, web, router firmware, CSP, data, billing, support). Each has an SF row saying what changes, with old-version behaviour. A surface missing that changes behaviour → **High**, `guide`. Old versions not covered → Medium.

**C5 = PV-29. Non-functional needs.** Rows for scale, response time, security, personal data (and how long it is kept), audit, monitoring, feature flag, rollback, each with a target or `does not apply: <reason>` (contract 13). A need the change affects left silent → Medium. A monitoring alarm that would fire in a normal state (the off switch on, a quiet day) → Medium. A rollout plan saying who gets it first and how it widens; missing → Medium.

**C6 = PV-30. Data and migration.** New data, changes to existing records, events and reports each have a `## Data and reporting` row, or `None.`. The change creates or alters data (check code facts and requirements) and existing records are not covered → Medium.

**C7 = PV-31. Dependencies and owners.** Each team, partner and outside service the change needs (from code and the requirements) has a DP row with an owner. Each open item has a For. Missing → Medium.

**C8 = PV-32. Decide before build.** Items that need a named person's decision before coding (an outside capability nobody has confirmed, an exception to a rule, money owed to customers) are EQ rows with `Decide before build: yes`, a person and a date. Buried in prose or marked `no` → Medium.

**C9. Open items** (contract 7). As concept C6. An `open` row of Kind `guess` or `question` For `owner` → Medium, `guide` (it blocks Gate 2 entry).

**C10. Tap targets and copy.** Every user action (tap, link, button, notification) names what it opens or where it leads (contract 13), including lines with no matching destination today (check in code). Missing on a user-facing path → **High**, `guide` or `owner`. Copy in every language the users need has text or an open item → else Medium.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-completeness-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-completeness-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: completeness — <doc>-vN`, then `**Dimension:** completeness`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `completeness`. Header row only if none.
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
