---
name: design-brief
description: Writes the design brief that design agents work from, covering what the user sees change and the messages it must carry, traced to the PRD and the persona. Use when the Spec Writer has the final PRD and plain summary, or a handoff check with problems to fix.
---

# Design brief

Format: `formats/design-brief.md`. Its machine block is the authority on headings, tables and fields. Use its section names exactly.
Writing: `writing-rules.md`, read from the repo as AGENTS.md says. The brief is for people and design agents; write it plainly.

The brief says **what the user meets and what each moment must do**. It never decides layout, visual style, components or final copy. Where the PRD fixes one of these, copy it and cite the PRD ID. Otherwise it is the design agents' choice, not a gap.

Write it after the coding spec, from the same PRD reading. The two specs must agree: a state in the brief has a test case in the coding spec, and a test case with a visible result has its moment in the brief.

## Context

Read the persona file for the side the PRD changes: `context/01-solution-context/13-CSP-Persona.md` for a CSP-facing change, `context/01-solution-context/14-Customer-Persona.md` for a customer-facing one, both if the PRD changes both. Only the persona file's binding section is a rule; the rest is background for "who it is for". Never let the persona file add behaviour.

## What goes in

Section names, table columns and bold fields come from `formats/design-brief.md`, exactly. Add no section the format does not list.

| Section | Source | Rule |
| --- | --- | --- |
| Header block, title line and `Next:` line | `contracts.md` section 4, the format file | `doc: design-brief`. Same version N as the coding spec. Ends `Next: none`: only the coding spec routes (contracts §11.2) |
| `## Problem` | PRD problem | Two or three plain sentences |
| `## Solution in brief` | PRD today and after, scope | What changes for the user, in two or three plain sentences |
| `## Who it is for` | PRD users and US IDs, persona file | The user by official term, which persona shape, and the binding persona rules that apply |
| `## What changes` | PRD US and R IDs | One row per screen or flow. See below |
| `## Rules the design must respect` | PRD R and D IDs | One row per rule that limits what a screen may show or allow: who may act, limits, what must never happen. Each row cites an R or US |
| `## Metrics` | PRD M and G IDs | What the design affects, and what must not get worse |
| `## Out of scope` | PRD scope out | Copy it |
| `## Open questions for design` | Your reading, persona fit | Questions only design can answer. `None.` if none |
| `## Open items` | PRD EQ and OI IDs that touch design; your design gaps at the change-request cap | Same OI IDs as the coding spec. Never a new ID the coding spec lacks |

## What changes

For each US, walk the user through it in order. One row per screen or flow the user meets:

- **Screen or flow**: the place the user is, named in official terms, or "new" if the PRD adds it.
- **Today**: what the user meets now, as the PRD states it. If the PRD does not say, write "Not stated in the PRD."; this is not a gap unless the change depends on it.
- **After**: what the user meets after the change, with every state the PRD gives for it (normal, empty, waiting, failure, not allowed, done), and what each message must tell the user (see "Messages"). List only states the PRD states or that follow directly from a stated rule. A state the user can clearly reach whose outcome the PRD does not give (for example, the failure case of R5) is a gap: sort it as `AGENTS.md` says.
- **PRD IDs**: the R or US IDs, at least one, that exist in the PRD.

Do not add moments the PRD does not imply: no welcome screens, confirmations or tips of your own.

## Messages

Inside the After cell, say what each message must tell the user, citing the R. Example: "Tells the CSP the request is cancelled and the amount returned (R3, R6)." Do not write the final words. If the PRD gives exact words, copy them in quotes.

If the PRD needs a message to carry a fact (an amount, a time, a reason) but does not say which fact, that is a gap.

## Persona fit

For each row, check the binding persona rules: what the person already knows, how they read, the order in which they ask questions. Where a moment as the PRD states it seems to clash with a binding rule, do not change the behaviour. Write it in Open questions for design, citing the PRD ID and the persona rule. If the clash means the PRD behaviour cannot work for this person, it is a blocking gap for the owner.

## Self-check

Before the format check, confirm each item. Any "no" means fix it. If you cannot, set `self-check: failed: <reason>` and do not hand off: end with `Next: blocked: <reason>`.

- Every US with something the user sees has at least one What changes row.
- Every What changes and Rules row cites an R or US that exists in the PRD.
- Every state listed comes from a PRD statement you can point to.
- No layout, visual style, component or final copy, unless the PRD fixes it.
- Each failure or not-allowed state in the brief has a matching test case in the coding spec, and the reverse.
- Persona rules quoted come from the binding section of the persona file.
- Only the sections the format lists. Official terms only, and the writing rules are followed.
- Open items match the coding spec's OI IDs.
- The last line is `Next: none`.
- Says nothing the PRD or the plain summary contradicts.

Then run the format check in `AGENTS.md`.
