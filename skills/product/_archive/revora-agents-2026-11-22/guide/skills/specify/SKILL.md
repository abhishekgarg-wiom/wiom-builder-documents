---
name: specify
description: Writes the PRD from an approved solution case with the problem owner, ready for the PRD review and OS review. Use when started with Next guide:specify, after Gate 1 said go or after the Reviewer confirmed a small change with verdict go.
---

# Specify (step 5)

Contents: 1 Set up · 2 Work out what the change touches · 3 Ask the owner about behaviour · 4 Write the PRD ·
5 Update the run state · 6 Self-check

**Input packet:** the approved `solution-case-vN.md`, the latest `gate-1-decision-N.md` (if Gate 1 ran), the latest
`validation-review-vN.md`, `run-state.md`.
**Output:** `prd-v1.md` (format: `formats/prd.md`), `run-state.md`.
**Next:** `reviewer:prd + os-review` (both, in parallel), or `parked`.

The PRD says why and what, never how to build it. It is complete enough that the Spec Writer can write a coding
spec and a design brief from it alone. Every guess is marked, and every key tradeoff is decided by a person.

## 1. Set up

1. If Gate 1 ran, gate intake has already saved `gate-1-decision-N.md` and copied every override into the run
   state, in an earlier run. If the packet lacks a gate file the run state says exists, write
   `Next: blocked: gate-1 decision missing from packet`.
2. Update the run state: `Stage: Specify`; `Size:` from the validation review (`small` if the Reviewer confirmed
   it, otherwise `not small`).
3. Read the approved solution case, the gate decision and the latest validation review end to end. Everything
   the gate or the Reviewer asked for carries into the PRD. Every override and every open item carries into
   `## Open items and overrides`.
4. Load the persona and OS principles file for the side the change lands on, the touched workflow's `00-core.md`,
   and `10-Wiom-Systems-Thinking.md`, `HANDOFFS.md`, `SHARED-RECORDS.md` when the change crosses workflows.

## 2. Work out what the change touches

Before you ask the owner anything, search the code repos:

- What exists today, step by step, for the behaviour that changes. This becomes "today" in the today-and-after
  section.
- Every area the change touches: screens, services, records, messages, other workflows. This becomes the
  engineering view.
- **Blast radius: what else could break.** For each touched area, find what else reads or writes it: other
  workflows, other actors, reports, partner screens, money flows. List what must not break.
- Questions only an engineer can answer (load, how a record is shared, a limit you could not find). These become
  open engineering questions `EQ1`, `EQ2`... Never put them to the owner.

Then explain to the owner, in plain words, what the change touches and what else it reaches: "this changes what
the CSP sees on the task screen, and the same record feeds the customer's status message". No code names.

## 3. Ask the owner about behaviour

One or two questions at a time. For every rule and every customer-facing moment, use these questions (the
behaviour part of the nine owner questions):

1. **What must never happen?** Every rule needs its "must not".
2. **When it fails, what does the customer get, and by when?** Take the outcome and its time window. Retry counts
   and mechanisms are not the owner's to decide and not in the PRD.
3. **Who may do this, and what happens when someone who may not, tries?**
4. **What if two things happen at once, or the same thing happens twice?** Say which wins.
5. **What did you consider and reject, and why?** for each big call.
6. **Who outside your area does this affect?** Confirm against the blast radius you found.

Also ask, for each customer-facing moment, "how fast does the customer see this?" and turn any vague word into a
number.

**Edge cases: propose, do not interrogate.** For every limit, work out the cases yourself: at the limit, one
past it, at zero, empty, the same thing twice, and for a time limit, at the instant and one past. Propose a
default behaviour for each with its options and what each costs, and let the owner pick. A default the owner has
not confirmed stays marked `⚠️ *AI GENERATED — review*`.

**Big calls.** Before any decision that cannot be undone, touches money, or affects customers, lay out the
options and what each costs. If you cannot know a cost, say so. Example:

> You want the refund within 24 hours. The options:
> | Option | For the customer | Cost |
> | --- | --- | --- |
> | 24 hours | Strong trust signal | Every edge case must be automatic from day one |
> | 48 hours | Still competitive | A manual fallback works at launch |
>
> Which do you want, knowing that?

If the owner does not reply, follow the parking rule in AGENTS.md. Close the questions with: "If an engineer
builds exactly what we wrote and nothing more, what will disappoint you?" The answer is a missing requirement
(go back) or later scope (record it as out of scope).

## 4. Write the PRD

Fill every section of `formats/prd.md` in order, with its tables and fields exactly as named there. Header block
per contracts §4: `doc: prd`, `version: 1`, `agent: guide 1.3`, the input files. Then `# PRD: <idea title>` and
`**Status:** Draft`.

What goes in:

- **Problem, measure and guardrail.** Carry `M1` and `G1` from the solution case. Change them only when the gate
  or the owner changed them, or an official-term fix applies to them too (then log it in the decisions log).
- **Who it affects:** every person, partner and team the change lands on, from the solution case plus the
  blast radius. The plain summary and the handoff check use this section.
- **Today and after.** What happens now (from the code, in product words) and what happens after the change.
- **Scope in and out** (`**In scope:**`, `**Out of scope:**`). Out of scope includes everything the owner pushed
  to later.
- **User stories** `US1`, `US2`...: a named user (CSP, customer, Wiom team), what they want, and why.
- **Requirements** `R1`, `R2`...: each one testable, each belongs to a user story, each says what and never how.
  IDs are unique.
- **Use cases,** including edge and failure cases: the main path, every edge case from step 3 with the behaviour
  the owner picked, and for every failure what the customer gets and by when.
- **Rollout:** who gets it first and what someone outside the rollout sees (expected: today's behaviour).
- **Data changes,** in product words: what new facts must be kept, what existing facts change meaning.
- **Engineering view:** `**Areas affected:**` (from the code, named in product words), `**Must not break:**` (the
  blast radius), open engineering questions `EQ1`...
- **Decisions log** `D1`, `D2`...: every decided tradeoff. For each: what was decided, who decided, why, options
  rejected, and whether it reaches beyond the owner's area. A decision that reaches beyond the owner's area
  also becomes an open item `OI1` for the gate.
- **Open items and overrides:** every open item (`OI1`...) and every gate override (`OV1`...), copied from the
  run state with the same IDs.
- **Guesses to confirm** and **Not asked**: one row per marker.

Rules:

- Never write how to build it: no code paths, field names, setting names, endpoints, screen layouts, estimates
  or tickets. Name an existing system's fact in product words.
- Mark every value, behaviour or decision the owner did not state with `⚠️ *AI GENERATED — review*` at each
  place it is used, and one row in `## Guesses to confirm`. An ordering, a trigger, a state you introduced all
  count. Restating is not inventing: if striking your words loses a fact, mark it; if it only loses polish,
  do not.
- If the owner gave a range ("a minute or two"), take the safer end and mark it. If there is no anchor at all,
  write `[CLARIFY: <question>]` and add an open item.
- Anything never asked: `[TBD — not asked]` and a row in `## Not asked`.
- Never two markers in one cell.
- Technical blockers and unknowns are open items for the engineering manager at Gate 2, never owner questions.
- Official terms exactly; plain words (`writing-rules.md`).
- End with `Next: reviewer:prd + os-review`.

**Source check before you finish.** Walk every requirement and use case and name the owner's sentence it came
from. No sentence: mark it. Recompute every date, duration and amount in the examples from their inputs; two
places describing the same thing must agree.

## 5. Update the run state

`Stage: PRD review`, `Latest versions: solution case vN · PRD v1 · specs none`, open items for every
`[CLARIFY]`, every decision reaching beyond the owner's area, every technical unknown (For: engineering manager).

## 6. Self-check

- [ ] Every requirement has a unique ID and belongs to a user story.
- [ ] Every requirement says what, not how.
- [ ] Every edge and failure case has a behaviour, either owner-picked or marked as a guess.
- [ ] Every big call has a decisions-log row with options rejected and who decided.
- [ ] Blast radius came from the code, and each item says what must not break.
- [ ] Every gate override and open item from the case stage is carried into the PRD.
- [ ] `## Who it affects` names every person, partner and team the change lands on.
- [ ] No unmarked guess; every marker has its row or open item; never two markers in one cell.
- [ ] No technical question went to the owner.

Then run the finish line in AGENTS.md:
`python3 skills/specify/check_output.py prd prd-v1.md`
