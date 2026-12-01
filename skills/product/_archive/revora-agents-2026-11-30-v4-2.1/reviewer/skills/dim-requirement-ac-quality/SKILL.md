---
name: dim-requirement-ac-quality
description: Test every requirement and acceptance criterion for one meaning, numbers, outcomes, testability, coverage, rules and limits. Use when the Reviewer starts the requirement-ac-quality dimension sub-agent in change-review or prd-review.
---

# Dimension: requirement-ac-quality

Runs in: `change-review`, `prd-review`. You are one sub-agent with a fresh context. You check each R and AC can be read one way and tested, and that the AC cover every promise, rule, limit and failure. You cover engineering's checks PV-02, PV-05, PV-06, PV-08, PV-09 and PV-11 to PV-21. Check every R and every AC (J3).

## Packet files

- `prd-vN.md` or `change-request-vN.md`.
- `code-facts-vN.md` (to tell a how-to-build line from an outcome, and to know today's behaviour).
- The run state's `## Overrides` table, and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, and `formats/prd.md` or `formats/change-request.md` under `skills/product/revora-agents/shared/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Step 1: `read-inputs`

Read the whole document. List every US, R, AC, business rule (anything that allows, blocks or requires), limit (any number, window, count or threshold), flow branch, failure path and decision. A change request has no user stories; read its `## Why` and `## Behaviour today and after` as the promises. Evidence: counts of each.

## Step 2: `run-checks`

**C1 = PV-02. Unique IDs.** Every US, R and AC has an ID, used once; every cited ID exists. Broken → Low.

**C2 = PV-05. One meaning.** For each R and AC, try to write two readings a builder could act on. If you can, name both → **High**. Test especially: who exactly receives or sees it (defined by its own rule, not by another run that may not happen); "once" against "until dismissed"; ordering, ranking and caps (what is included, how ties break).

**C3 = PV-06. No vague words.** No "fast", "smooth", "easy", "etc.", "as needed", "some", "soon", "quickly", "relevant", "appropriate" without a number; every limit, window and count has a value and unit. Breach → **High**.

**C4 = PV-08. Outcomes, not how to build.** Read the EQ rows too: an EQ that hands engineering something the user sees (which window an entry shows in) is a product gap → High, `owner` or `guide`. Each R and AC says what the customer sees, what the CSP gets, the end state and by when. A line naming code, tables, endpoints, services or screen layout → High if it fixes a design choice, else Low (Who answers `engineering` when only the how is at issue). A line that leaves the outcome to engineering ("tech will decide") → **High**, `owner` or `guide`; it stays a product finding (contract 8).

**C5 = PV-09. Codes defined.** Every code, short form or label is defined in the document (V table) or the terminology files. Missing → Low.

**C6 = PV-11. AC exist.** Every R has at least one AC. No AC at all → **Critical**. An R with none → High.

**C7 = PV-12. Each AC testable.** A starting state (Given), one action (When) and a result the system produces that someone can observe (Then). One missing; a result that cannot be seen or measured; a Then that describes the phone, a person or a process step ("is raised to the lead") instead of the system → **High**.

**C8 = PV-13. Each AC specific.** Exact values, states, messages and times, and for a message or notice, where it shows and for how long. "An error shows", "within a short time", "updates correctly" → **High**.

**C9 = PV-14. Each AC correct.** Compare each AC with its R word by word: same people, same limit and timing ("within 15 minutes" is not "at once"), same scope. It agrees with its R, the rules, the flows, the decisions log and the code facts' today behaviour where the AC claims it. A contradiction makes it wrong, not weak → **Critical** on a core path, else High. Quote both; do not propose wording.

**C10 = PV-15. One behaviour each.** One action and one result. Bundled → Medium; ask to split.

**C11 = PV-16. AC trace.** Each AC names an R that exists. None or wrong → Medium.

**C12 = PV-17. Promises covered.** Each US has an R and each R an AC (in a change request: each behaviour row has an R and an AC). A story or behaviour promise with no AC → **High**. Each item an R lists (each kind, line, role, case) is exercised by some AC; one left out → Medium.

**C12b. Every must, never, only, always, at most has its own AC** (contract 13). Search the whole document, not only R and AC: edge cases, values, flows, design notes, rollout. One `## Checks run` row per such statement with its AC. No AC that tests it → **High**. An AC cited that does not test the statement counts as none.

**C13 = PV-18. Rule held and broken.** Each business rule, guardrail and constraint has an AC of Kind `rule held` and one of Kind `rule broken`. Either missing → **High**. One `## Checks run` row per rule.

**C14 = PV-19. Limits at and past the edge.** Each limit has an `at limit` AC and a `past limit` AC. Missing → High on a core path, Medium otherwise. One `## Checks run` row per limit.

**C15 = PV-20. Failure paths and branches.** Each failure path, each flow branch and each change of state has an AC (`failure` or `branch`). Core path missing → **High**; secondary → Medium.

**C16 = PV-21. No AC beyond the story.** Each AC asks only for behaviour a US or R states; failure behaviour that lives only in AC, with no R stating it, counts. Extra behaviour → Medium; behaviour against a story → treat as a contradiction (C9).

**C17. Kind values.** Kind is one of `normal`, `rule held`, `rule broken`, `at limit`, `past limit`, `failure`, `branch`, and matches what the AC tests (the other case of a rule is `branch`, not `rule broken`). Wrong → Low.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-requirement-ac-quality-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-requirement-ac-quality-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: requirement-ac-quality — <doc>-vN`, then `**Dimension:** requirement-ac-quality`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `requirement-ac-quality`. Header row only if none.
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
