---
name: fix-findings
description: Answers review findings, gate rework, change requests and Gate 2 comments with the problem owner, and writes the next version of the solution case or PRD. Use when started with Next guide:fix-case or guide:change, or when prd-reviewed mode chooses fix-prd.
---

# Fix findings (steps 3, 7 and the Change step)

Contents: Modes · 1 Before you start · 2 List every finding · 3 Answer each blocker · 4 At the cap ·
5 Change mode · 6 Write the new version · 7 Self-check

Three modes.

| Mode | Started by | Input packet | Output | Next |
| --- | --- | --- | --- | --- |
| case | `guide:fix-case` | `solution-case-vN.md`, `validation-review-vN.md` or the latest `gate-1-decision-N.md` (rework), `run-state.md` | `solution-case-v(N+1).md`, `run-state.md` | `reviewer:validation` |
| prd | `prd-reviewed` mode chose fix-prd (see AGENTS.md) | `prd-vN.md`, `prd-review-vN.md`, the OS review (`<name>-review.md`), `run-state.md` | `prd-v(N+1).md`, `run-state.md` | `reviewer:prd + os-review` |
| change | `guide:change` | `prd-vN.md`, `change-request-N.md` or `gate-2-comments-N.md`, `run-state.md` | `prd-v(N+1).md` (owner confirmed), `run-state.md`, and `plain-summary-v(N+1).md` only when the PRD goes straight to `spec-writer` | PRD: `reviewer:prd + os-review` or `spec-writer` (section 5). Plain summary: `none` |

The routing output is the solution case or the PRD. Any mode can end `Next: parked` instead (parking rule in
AGENTS.md), or `Next: blocked: <reason>` when it cannot run.

Formats: `formats/solution-case.md` (case mode), `formats/prd.md` and `formats/plain-summary.md` (prd and change
modes). Keep every section of the format file, in order.

## 1. Before you start

1. Gate intake, if a gate ran, has already saved the gate file and copied every override into the run state in
   an earlier run. Read the gate file from the packet.
2. **Check that a loop is due.** Only blockers you can act on with the owner start a loop (see AGENTS.md,
   `prd-reviewed` mode). In case mode after a validation review, if it has no such blocker, write
   `Next: blocked: no blocker the owner can act on`.
3. **Check the cap first** (contracts §12.2). A fix runs only if its counter (table below) is below its cap.
   If the counter is already at its cap, do not run the loop: write `Next: blocked: <counter> at cap` and change
   no file. The other agents and gate intake route around a spent cap, so this means a routing error.
4. **Then bump the counter** for this run, once:

   | Mode and trigger | Counter |
   | --- | --- |
   | case, after a validation review | `validation-loops` |
   | case, after Gate 1 rework | `gate-1-rework` |
   | prd | `prd-loops` |
   | change, from a change request | `change-requests` |
   | change, from Gate 2 comments | `gate-2-rounds` |

## 2. List every finding

Make a list of every finding in the input. Leave none out.

- From a review: every `F` finding, with its level (`blocker` or `suggestion`), section, evidence, fix and
  `Who answers` (`owner`, `engineering manager`, `OS owner`, `gate`).
- From an OS review: every part's verdict and finding.
- From a gate: every comment or request in the gate file.
- From a change request: every gap in its `## Gaps` table, and the options in `## Options`. One file counts as
  one change request.

Only blockers need an answer. Read suggestions and apply the ones the owner agrees with; say which you applied.

## 3. Answer each blocker

For each blocker, one of these:

| Answer | When | What you write |
| --- | --- | --- |
| **Fixed** | You and the owner fixed it | What changed and where. It stays open until the next review confirms it |
| **Owner disagrees** | The owner holds their position with a reason | The owner's reason, in their words, and an `OI` row for the next gate holding that reason (contracts §6, §12.15). It stays open until a gate decides |
| **Open item** | It is not the owner's to answer (`Who answers` is not `owner`), or the loop is at its cap | An `OI` row naming who must answer |

A blocker with two parts (for example, the owner can fix the limit, but where it is counted is technical): split
it and answer each part. Write `F3 (part 1)` and `F3 (part 2)`.

Rules:

- **Never close a blocker yourself.** "Fixed" means "fixed, waiting for the review to confirm".
- **Never drop one silently.** Every blocker has a row in your answer.
- Work with the owner as in validate and specify: plain words, one or two questions at a time, options with
  costs, the owner picks. Explain each blocker to the owner in plain words: what the Reviewer found and why it
  matters. Never pass a technical blocker to the owner.
- **Technical blockers** (code, data, systems) become open items for the engineering manager at Gate 2.
- **OS review verdicts:**
  - `PASS WITH CONDITIONS`: a blocker you fix with the owner.
  - `NEEDS AMENDMENT`, `CONFLICT`, `CANNOT DETERMINE`, and any low-confidence finding: an open item for Gate 2,
    naming the OS owner.
- A fix that needs a fact: fetch it (code or Wiom Analytics MCP) and tag it `from data`, or tag the owner's
  answer `from the owner, not checked`, or `not checked: tool unavailable` if you could not reach the tool.
- A fix you propose that the owner has not confirmed carries `⚠️ *AI GENERATED — review*` and a row in
  `## Guesses to confirm` (Status `open`). When the owner confirms or corrects an existing guess, remove the
  marker and set the row's Status to `confirmed` or `corrected`. The number of markers must equal the number of
  `open` rows.
- Apply every fix everywhere it reaches, including `M1` and `G1` when an official-term fix touches them. Never
  patch one section and leave another that now disagrees.

Where to write the answers:
- **Case mode:** the solution case's `## Review answers` table (Finding | Answer | Status), replaced each run with
  the blockers of the latest validation review or gate file. One row per blocker (or part); Finding as
  `F2, validation-review-v1`; Status `fixed`, `owner disagrees` or `open item`. Open items also go in
  `## Open questions` with their OI ID.
- **PRD and change modes:** every fixed blocker gets a decisions-log row (`D` ID: what changed, who decided, why,
  which finding). Open items and owner disagreements go in `## Open items and overrides`.

## 4. At the cap

When the counter you bumped is now at its cap, this is the last loop. After this run, any blocker the next
review still finds goes to the gate as an open item, not back to you. So in this run:

- Turn every blocker that is not fixed (owner disagrees, or not the owner's) into an open item now.
- Write the reason on each: "loop cap reached".

Open items live in the run state `## Open items` and in the document (`## Open questions` in the solution case,
`## Open items and overrides` in the PRD), with the same IDs.

## 5. Change mode

A change after the walk-through follows one rule: **any change to the PRD goes back to the owner before it moves
on.**

1. Read the change request or the Gate 2 comments. A change request names gaps; it may list options but proposes
   no answer, and neither may you without the owner.
2. Put each change to the owner in plain words, with options and costs where there is a choice. The owner decides.
3. Update the PRD everywhere the change reaches, including `## Who it affects`. Log each change in the decisions
   log: what changed, who asked for it (change request `CR1`, or the Gate 2 commenter by name), who decided,
   and why.
4. Ask the owner to confirm the updated text. Record the confirmation in the decisions-log row. Do not hand off
   without it; if the owner does not reply, follow the parking rule.
5. **Decide Next** and write the reason in the same decisions-log row:
   - If the change touches requirements, scope or behaviour: `Next: reviewer:prd + os-review`.
   - Otherwise (wording, a typo, a fact restated with no change in meaning): `Next: spec-writer`.
   - When unsure, rerun both reviews: `Next: reviewer:prd + os-review`.
6. **PRD Status:** `Draft` if the reviews rerun. If it goes straight to the Spec Writer, keep `Ready for gate`
   only when the Gate 2 entry rule still holds (no unconfirmed marker, no `[TBD — not asked]`, every
   `[CLARIFY]` has an open item, every blocker fixed or an open item); otherwise send it to the reviews.
7. **Plain summary** (contracts §11.10). Only when the PRD goes straight to the Spec Writer, write
   `plain-summary-v(N+1).md`, the same version as the new PRD, as in `skills/walkthrough/SKILL.md` section 6. It
   says nothing the new PRD does not. It ends `Next: none`. When the PRD goes to the reviews, write none: the
   walk-through writes the next one.

## 6. Write the new version

- New file at version N+1. Header per contracts §4 (`agent: guide 1.3`), with every input file named.
- Keep every ID stable. New items take the next free number; never reuse a removed ID. A new OI takes the next
  number after the highest in the document and the run state.
- Run state: the bumped counter, `Latest versions` (`none` for a version that does not exist yet), new open items,
  `Stage:` the step you hand to (`Validation review`, `PRD review` or `Write specs`). On a new PRD version, set
  `handoff-loops` back to 0 (contracts §12.7). Set `specs vN` from the highest coding spec in the packet, if any
  (contracts §12.5).
- End the routing output with the one `Next:` line from the table above.

## 7. Self-check

- [ ] Every blocker in the input has an answer for each part: fixed, owner disagrees with reason (and an open
      item for the next gate), or open item.
- [ ] No blocker marked closed by you.
- [ ] The counter was below its cap before this run, went up by exactly one, and no counter passed its cap.
- [ ] At the cap, every unfixed blocker is an open item.
- [ ] OS verdicts and technical blockers routed as section 3 says.
- [ ] Case mode: every answer is in `## Review answers`.
- [ ] Change mode: the owner confirmed the change; the decisions log says who asked, who decided, and why these
      reviews rerun (or why none); a new plain summary matches the new PRD when it goes straight to the Spec
      Writer, and none was written when it goes to the reviews.
- [ ] Every new guess marked and listed; never two markers in one cell.

Then run the finish line in AGENTS.md:
- case: `python3 skills/fix-findings/check_output.py solution-case solution-case-v<N+1>.md`
- prd and change: `python3 skills/fix-findings/check_output.py prd prd-v<N+1>.md`
  (add `--final` in change mode when you hand straight to the Spec Writer)
- change, straight to the Spec Writer: `python3 skills/fix-findings/check_output.py plain-summary plain-summary-v<N+1>.md --prd prd-v<N+1>.md`
