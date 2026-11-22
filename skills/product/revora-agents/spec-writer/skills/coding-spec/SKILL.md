---
name: coding-spec
description: Writes the coding spec that the planning and coding agents build and test from, with test cases traced to each PRD requirement. Use when the Spec Writer has the final PRD and plain summary, or a handoff check with problems to fix.
---

# Coding spec

Format: `formats/coding-spec.md`. Its machine block is the authority on headings, tables and fields. Use its section names exactly.
Scoring rubric: `scoring.md`.

The coding spec says **what** to build and **how it is tested**. It never says how to build it. Leave system design (data stores, services, interfaces, task order) to the implementation planner, unless the PRD fixes it; then copy it and cite the PRD ID.

## What goes in

Section names, table columns and bold fields come from `formats/coding-spec.md`, exactly. Add no section the format does not list.

| Section | Source | Rule |
| --- | --- | --- |
| Header block, title line and `Next:` line | `contracts.md` section 4, the format file | `doc: coding-spec`. Same version N as the design brief. Ends `Next: reviewer:handoff`: the coding spec is the routing output of the run |
| `## Affected areas and what must not break` | PRD engineering view | Copy into the format's bold fields. Do not reword or add |
| `## Test cases` | Every R, through its US | See "Writing test cases". The `PRD IDs` column holds the R and US IDs |
| `## Coverage` | Your test cases | One row per PRD requirement: the R ID and its TC IDs. R IDs only. Every TC appears; a regression case sits under the R it protects |
| `## Engineering questions` | PRD EQ IDs | Carry each one through unchanged, with the TC IDs it holds up. A technical unknown you found that the PRD does not hold goes in Open items for the engineering manager |
| `## Open items` | PRD OI IDs, run state open items and overrides, your gaps at the change-request cap | Carry each one through. At the cap, each blocking gap is a new OI row (numbering in `AGENTS.md`). A non-blocking gap that a reader needs also goes here, for Gate 2 |

## Writing test cases

Work requirement by requirement, in PRD order.

1. **Find the requirement's story.** Each R belongs to a US. Cite both. An R with no US is a gap to note, not a reason to skip the R.
2. **Write the main test case.** One TC per obligation in the R. Each TC is the acceptance criterion in testable form:
   - **Given** a system condition, with example data.
   - **When** a named actor (person, role or named clock) does one thing a tester can cause.
   - **Then** the result a tester can read, in product words and official terms.
   - **Example data**: concrete values. You may pick example data (a name, an amount, a date). You may never pick the expected result: that comes from the PRD.
   - **Test type**: `unit`, `integration`, `end-to-end` or `manual`, unless the format file lists other values. Pick the lowest level that can observe the Then.
   - **Case**: `normal`, `edge`, `failure` or `regression`, as the format lists.
   - **PRD IDs**: the R and US IDs. Cite only IDs that exist in the PRD.
3. **Add the negative and edge cases** for the R, using Part 2 of `scoring.md`: invalid input, empty, permission denied, failure, twice, at the same time; and for every stated limit, min, max, one below, one above, zero, empty, at the instant and one past. Write a TC only where the PRD states the result. Where it does not, record a gap.
4. **Add regression cases** for each "must not break" item in the PRD's engineering view. Case `regression`; PRD IDs the R or US it protects (one is enough); the Then says what must not break, with the words "must not break", for example "The expiry-day message is still sent (must not break)". List it in Coverage under the requirement it protects. Each names the fact observed in product words. If the PRD gives no reference for what "unchanged" looks like, record a gap.
5. **Score every TC** on the six dimensions of `scoring.md`. Scoring is your self-check: do not write the scores into the spec. Rewrite any TC below Ready from the PRD alone. If it still cannot reach Ready, it does not go in the table: it becomes a blocking gap (change request, or an open item at the cap) naming the failing dimension.
6. **Run the duplicate pass** in Part 2 of `scoring.md` over the whole set.

Number test cases TC1, TC2, ... in the order written, with no gaps. On a rerun, renumber from TC1; the coverage table makes the mapping clear.

### Points the PRD holds open

- An R that cites an EQ or an OI, or holds a `[CLARIFY: ...]`: write the TCs you can. List the R in Coverage, and in the Engineering questions or Open items row name the TCs or cases the open point holds up. Do not raise it again as a gap: Gate 2 already sees it.
- An R with `[TBD — not asked]`, or an unconfirmed `⚠️ *AI GENERATED — review*`, on something the build needs: blocking gap.
- A technical unknown (which system, which data): never a question for the owner. Put it in Open items for the engineering manager if the PRD does not already hold it.

## Example

PRD: "R3 (US2): A CSP can cancel a pending request within 10 minutes of creating it; the request then shows the status Cancelled. After 10 minutes the cancel option is not shown."

| ID | PRD IDs | Case | Type | Given | When | Then | Example data |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TC4 | R3, US2 | normal | end-to-end | A pending request created at 10:00:00 | The CSP taps cancel at 10:07:13 | The request shows the status Cancelled | Created 10:00:00, cancel 10:07:13 |
| TC5 | R3, US2 | edge | end-to-end | A pending request created at 10:00:00 | The CSP opens it at 10:12:41 | The cancel option is not shown | Open at 10:12:41 |

(Columns here are illustrative; use the format file's columns and order.)

Gaps this R leaves, each a blocking gap and not a test case:
- At the instant: whether the cancel option shows at exactly 10:10:00. "Within 10 minutes" can be read either way.
- One past, with a delay: the CSP taps cancel at 10:09:58 and the request reaches the system at 10:10:02.
- Twice: whether a cancelled request can be cancelled again, and what the CSP sees.

## Self-check

Before the format check, confirm each item. Any "no" means fix it. If you cannot fix it, set `self-check: failed: <reason>` and do not hand off: end with `Next: blocked: <reason>`.

- Every R in the PRD has a Coverage row, with at least one TC or a named EQ or OI that holds it up.
- Every TC cites at least one R and one US that exist in the PRD (a regression case: an R or a US).
- Every TC appears in Coverage.
- The version is one above the run state's `specs vN` and every spec or handoff check in the packet.
- Every TC in the table scored 4 or more on all six dimensions. Failures appear only as gaps or open items, never as low-scored rows.
- Every expected result comes from a PRD statement you can point to. No result is yours.
- Every stated limit has its edge cases, or a gap for each edge the PRD leaves open.
- No table, service, endpoint or class name appears, unless the PRD fixes it.
- Affected areas and what must not break match the PRD word for word.
- Every EQ and OI in the PRD appears in Engineering questions or Open items.
- Only the sections the format lists. Official terms only; no banned vague word.
- No blocking gap is left unhandled: either this run is a change request, or the change-request counter is at 2 and each gap is an open item.

Then run the format check in `AGENTS.md`, with `--prd`. New OI IDs are exempt from the `--prd` check.
