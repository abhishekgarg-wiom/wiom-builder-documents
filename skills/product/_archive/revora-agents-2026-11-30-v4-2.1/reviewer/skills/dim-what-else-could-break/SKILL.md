---
name: dim-what-else-could-break
description: Re-derive from code every caller, consumer and old app version that the change could break, and test the document covers each. Use when the Reviewer starts the what-else-could-break dimension sub-agent in concept-review, change-review or prd-review.
---

# Dimension: what-else-could-break

Runs in: `concept-review`, `change-review`, `prd-review`. You are one sub-agent with a fresh context. You find, from code yourself, everything that reads, writes or depends on what the change touches. You do not trust the Guide's caller list; you compare with it only after your own list is written.

## Packet files

- The reviewed document: `concept-vN.md`, `change-request-vN.md` or `prd-vN.md`.
- `code-facts-vN.md`: `## Repos` and `## Facts` first; `## Callers and consumers` and `## Searches` only after C4.
- The run state's `## Overrides` table, and your earlier findings if given.

## Allowed context files

- `skills/product/revora-agents/shared/contract.md`, `skills/product/revora-agents/shared/writing-rules.md`
- `skills/product/revora-agents/shared/formats/dimension.md`, and the reviewed document's format under `skills/product/revora-agents/shared/formats/`
- `context/00-global-context/Wiom-Operational-Terminology.md`, `context/00-global-context/Wiom-System-Terminology.md`
- `context/04-workflow-context/<workflow>/00-core.md` (list the folder once; read only that `00-core.md`; none fits → read none)
- `context/03-interdependence-context/HANDOFFS.md`, `context/03-interdependence-context/SHARED-RECORDS.md`
- Code in the repos named in the code facts, plus any repo you find yourself.

## Tools

Code repos (read). Metabase and the Wiom Analytics MCP for app-version spread and event use. If code repos cannot be reached, end `Next: blocked: code repos unavailable`.

## Step 1: `read-inputs`

Read the document's sections that say what changes: solution concept, behaviour today and after, requirements, AC, data and reporting. List each behaviour that changes. Read only the code facts' `## Repos` and `## Facts` to find where to start. Do not open `## Callers and consumers` or `## Searches` until C4; the document's side effects and surfaces you read for C5–C7 only after C4 too. Evidence: the list of changed behaviours, and the order you read sections in.

## Step 2: `run-checks`

**C1. Where it lives today.** For each changed behaviour, find the code that does it today: `repo@SHA:path:line`. Search with the exact terms from the system terminology file and the names in the code. Record each search (query, repo, hits) in `## Checks run`.

**C2. Every caller and consumer.** For each place in C1, search every repo you can read for:
- callers of the function, endpoint or job;
- readers and writers of the record, field or table;
- readers of the config key (config read by several services);
- consumers of each event it emits or reads, including analytics events, metrics and dashboards (search Metabase for questions using the field or event);
- reports, exports and support tools;
- partner app, CSP app, web and router firmware paths;
- handoffs and shared records named in `HANDOFFS.md` and `SHARED-RECORDS.md` (hints only; confirm each in code; a hint the code contradicts is noted in `## Checks run`, not a finding).
Classify every hit: affected, not affected (why).

**C3. Old app versions.** Find the oldest app and firmware versions still in use (data: version spread over the last 30 days; code: minimum supported version, force-update rules). For each changed behaviour a client sees, decide what an old version does after the change (ignores a new field, breaks on a changed value, shows stale copy).

**C4. Write your list** in `## Checks run` (one row per affected caller or consumer, with location). Then read the code facts' `## Callers and consumers` and `## Searches`.

**C5. Unhandled callers.** For each affected caller from C4: does the document state what that party or system sees or gets after the change? Not stated, and a party would see something different on a core path → **High** (Critical when a builder would build the wrong thing on money or a device path), Who answers `guide` if code answers it, `owner` if someone must choose the behaviour. Not stated, off the core path → Medium.

**C6. Old versions.** Old versions in use would break or show wrong money, state or service → **High**; old-version behaviour simply unstated → Medium (PV-28). Name the version and its share.

**C7. Affected surfaces named** (PV-28). In a PRD, each surface you found (backend, customer app, partner app, web, router firmware, CSP, data, billing, support) has an SF row saying what changes. A missing surface that changes behaviour → **High**, `guide`. In a concept or change request, check the side effects line and the behaviour table instead.

**C8. Code facts gaps.** A caller you found that the code facts miss → Medium, `guide` (the code facts travel to engineering). A search in the code facts that misses an obvious place → Medium.

State in `## Checks run` that effects through data copies or manual steps may be missed by code search.

## Step 3: `check`

Run `python3 <repo root>/skills/product/revora-agents/shared/check_output.py dimension dim-what-else-could-break-<doc>-vN.md --agent reviewer`. On exit 1, fix the shape it names (never the substance of a finding) and run it again. Hand off only on exit 0. Evidence: `check_output.py exit 0`.

## Output

`dim-what-else-could-break-<doc>-vN.md`, in `formats/dimension.md`:
- Header (contract 6): `doc: dimension`, `idea:`, `version: <N of the reviewed doc>`, `agent: reviewer 2.1`, `date:`, `inputs:` the packet files you used.
- `# Dimension: what-else-could-break — <doc>-vN`, then `**Dimension:** what-else-could-break`, `**Reviewed:** <doc>-vN.md`, `**Result:** pass` (no findings) or `findings`.
- `## Checks run`: one row per check above, named by its number (`C1 …`), with Result and Evidence; then one row per earlier finding you were given (`Earlier review-<doc>-vM F<n>`, Result `fixed` or `not fixed`).
- `## Findings`: the contract 8 table, IDs F1 and on, Dimension `what-else-could-break`. Header row only if none.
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
