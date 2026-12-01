---
name: dim-simpler-option
description: Build an independent options ladder from code and data, then test whether the document chose the lowest workable rung and missed nothing that already exists. Use when the Reviewer starts the simpler-option dimension sub-agent in concept-review or change-review.
---

# Dimension: simpler-option

Runs in: `concept-review`, `change-review`. You are one sub-agent with a fresh context. The rule you guard (contract 9): make the minimal change that drives the most impact first. You build your own ladder **before** you read the Guide's, so the Guide's choice cannot steer you.

## Packet files

- The reviewed document: `concept-vN.md` or `change-request-vN.md`, read in two stages (step 1).
- `code-facts-vN.md`, read in two stages (step 1).
- The run state's `## Overrides` table, and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, and `formats/concept.md` or `formats/change-request.md` under `skills/product/revora-agents/shared/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list `context/04-workflow-context/` once to pick the folder; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

Context files are hints; confirm every claim in code.

## Tools

Code repos (read; branches and open pull requests where the repo tool shows them). Metabase and the Wiom Analytics MCP for error rates, funnel drops and failed jobs. If the code repos cannot be reached, end `Next: blocked: code repos unavailable`.

## Step 1: `read-inputs`

Stage A, before the ladder. Read only: the document's problem section (`## Problem and why now` or `## Why`), `## Evidence`, the size section, `## Measures`; and the code facts' `## Repos` and `## Facts`. Do **not** read the document's `## Already exists`, `## Options considered`, `**Chosen:**`, solution, behaviour or requirement sections, or the code facts' `## Suspected bugs` and `## Callers and consumers`.

Stage B, after C1–C4 are written. Read the rest of both files.

Evidence: which sections were read in stage A and which in stage B, in that order.

## Step 2: `run-checks`

**C1. Bugs that may cause the problem (rung O0).** Search the code on the path the problem names: error handling that swallows failures, wrong conditions, stale config reads, jobs that fail or skip, missing retries. Check data: error rates, funnel drops between steps, failed or stuck jobs, for the window the evidence covers. Record each search (query, repo, hits) in `## Checks run`. Each suspect: what, `repo@SHA:path:line` or query, and why it could cause the problem.

**C2. What already exists (rung O1).** Search for: a config value or flag that already controls this; copy that could change; an existing feature or screen that does this or part of it; an ops change (a process, a team, a report) that would move M1. Include work in flight: open branches or pull requests touching the same code. Record each search and hit.

**C3. Small change in one workflow (rung O2).** From code, the smallest change inside one existing workflow, in services it already uses, that would move M1.

**C4. Write `## Own ladder`.** One row per rung O0, O1, O2, O3: Option, Expected effect on M1 (with the number or reasoning), Evidence (`repo@SHA:path:line`, query, or `searched: <queries>, found none`). Mark the lowest rung you judge likely to move M1 most.

Now do stage B of step 1.

**C5. Lower workable rung.** Compare your lowest workable rung with the document's `**Chosen:**`. Yours is lower and your evidence says it would move M1 → **High**, Who answers `guide`. Question: "A: choose <your rung option>, or B: show with evidence why it will not move M1?"

If the document's `## Review answers` shows the owner kept the higher rung and gives a reason, keep the finding with Who answers `gate` (contract 3; no further fix loop).

**C6. Higher rung reasons.** For each rung below the chosen one, the document gives a reason with evidence why it will not work (contract 9). A reason with no evidence → High, `guide`. "Searched: …, found none" with searches that miss an obvious place you found → High.

**C7. Already exists, missed.** Something you found in C1–C2 that the document's `## Already exists` (or ladder) does not name: does the same thing → **High**, `guide`; does part of it → Medium. A suspected bug the code facts' `## Suspected bugs` misses → High if it could cause the problem, else Medium.

**C8. Owner's solution placed.** The owner's own solution sits on the ladder as one option (contract 9). Missing → Medium, `guide`.

**C9. Ladder rows complete.** Each rung has Expected effect on M1, Risk and Why or why not. A rung with no option says "searched: …, found none". Missing → Medium.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-simpler-option-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-simpler-option-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: simpler-option — <doc>-vN`, then `**Dimension:** simpler-option`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `simpler-option`. Header row only if none.
- `## Own ladder`, after `## Findings`: `| Rung | Option | Expected effect on M1 | Evidence |`, one row each for O0, O1, O2, O3, written in C4 before you read the Guide's ladder.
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
