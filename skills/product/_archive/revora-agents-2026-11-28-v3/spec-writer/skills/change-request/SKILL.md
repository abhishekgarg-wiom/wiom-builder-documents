---
name: change-request
description: Writes one change request that sends the PRD gaps blocking the build back to the problem owner through the Guide, with options for each gap, instead of guessing. Use when the PRD is silent, unclear or contradictory on something the build needs and fewer than 2 change requests have been made.
---

# Change request

Format: `formats/change-request.md`. Its machine block is the authority on headings, tables and fields. Use its section names exactly.
Writing: `writing-rules.md`, read from the repo as AGENTS.md says. The Guide reads this file to the owner, who knows the problem but not the code or how requirements are written. Write for the owner.

## When to write one

Only when all of these hold:

- You did the full coding-spec and design-brief pass, so the request holds every blocking gap at once.
- At least one gap is blocking, as `AGENTS.md` defines it.
- The run state shows `change-requests` below 2.

At 2, do not write one: write the specs with the gaps as open items, as `AGENTS.md` says.

A run that writes a change request writes no specs.

## What not to put in

- Technical questions (which system, which data, how to build). They go to the engineering manager as open items, not to the owner.
- Points the PRD already holds as an EQ, an OI or a `[CLARIFY: ...]` with an open item.
- Non-blocking notes. They wait for the specs.
- Your pick. You set out options; you never say which one you prefer, and you never mark one as the default. The owner picks.

## What goes in

One file per run, holding every blocking gap. One file counts as one change request (contracts §11.12). Section names, table columns and bold fields come from `formats/change-request.md`, exactly; add no section it does not list.

| Part | Rule |
| --- | --- |
| Header block and title line | `contracts.md` section 4 and the format file. `doc: change-request`, `version: N` where N is `change-requests` plus 1 |
| `**CR:**` | CR<N>, matching the header version |
| `## Gaps` | One row per gap: Gap, Kind, Where in PRD, Why it blocks. Where in PRD holds the PRD IDs; there is no separate PRD item line (contracts §12.16) |
| `## Options` | Two or three rows per gap: Gap, Option, What happens |
| Any other section the format lists | Fill it from the gaps; for example, what the PRD must say once the owner picks |
| `Next:` line | `Next: guide:change` |

If N is 2, say in Why it blocks of the first gap, or where the format allows, that this is the last change request: any later gap goes to Gate 2 as an open item.

### The Gaps table

- **Gap**: `Gap 1`, `Gap 2`, ... in PRD order. The Options table uses the same labels.
- **Kind**: one of `missing edge or negative case`, `contradiction`, `untestable after scoring (<dimension>)` (name the dimension from `../coding-spec/scoring.md` that fails), `unconfirmed guess or not asked`.
- **Where in PRD**: the PRD IDs (R, US, D) and the PRD words that fall short, quoted exactly; or "the PRD says nothing on this" with the nearest PRD ID. Then one plain sentence on what the PRD does not say, naming the situation the user is in.
- **Why it blocks**: what a builder or tester would have to decide alone, and the spec line that waits on it (the test case or brief row you could not write). Say what happens to the user, not to the code.

### The Options table

Two or three rows per gap, in plain words. **What happens** says what the user would meet and one cost or risk you can see from the PRD; if you cannot see a cost, say "cost not known". Options are real choices the owner can make, drawn from the PRD's own rules where possible. Do not hide a recommendation in the order or the wording.

### Example

`## Gaps`

| Gap | Kind | Where in PRD | Why it blocks |
| --- | --- | --- | --- |
| Gap 1 | missing edge or negative case | R3, US2: "A CSP can cancel a pending request within 10 minutes of creating it." The PRD does not say what happens when a CSP taps cancel twice on the same request. | The tester cannot say whether a second cancel passes or fails, so the test case for a repeated cancel cannot be written. |

`## Options`

| Gap | Option | What happens |
| --- | --- | --- |
| Gap 1 | Refuse the second cancel | The CSP sees a message that the request is already cancelled. Cost: one more message to design. |
| Gap 1 | Hide the cancel option once cancelled | A second cancel cannot happen from the screen. Cost: a CSP on a slow connection may tap twice before the screen changes, and what that second tap does is still not stated. |
| Gap 1 | Ignore the second cancel | Nothing happens and nothing is shown. Cost: the CSP may not know whether the first cancel worked. |

## Self-check

Before the format check, confirm each item. Any "no" means fix it. If you cannot, set `self-check: failed: <reason>` and do not hand off: end with `Next: blocked: <reason>`.

- `change-requests` in the run state is below 2, and N is that number plus 1.
- Every gap is blocking, and none is technical or already an EQ or OI.
- Every gap names its PRD ID and quotes the PRD words, or says "the PRD says nothing on this" with the nearest PRD ID.
- Every gap in Gaps has two or three rows in Options with the same Gap label, and none is marked or worded as preferred.
- The request proposes no answer.
- Plain words throughout; official terms only.
- The last line is `Next: guide:change`.

Then run the format check in `AGENTS.md`.
