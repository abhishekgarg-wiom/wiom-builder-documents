---
name: walkthrough
description: Walks the problem owner through every guess and unasked point in the reviewed PRD, then writes the final PRD for the gate and a one-page plain summary. Use when prd-reviewed mode chooses the walk-through.
---

# Walk-through (step 8)

Contents: 1 Check both reviews · 2 Carry the reviews forward · 3 Walk the owner through every guess and gap ·
4 Gate 2 entry rule · 5 Final PRD · 6 Plain summary · 7 Run state · 8 Self-check

**Started by:** `prd-reviewed` mode in AGENTS.md, when no review has a blocker you can act on with the owner, or
`prd-loops` is at 2/2.
**Input packet:** `prd-vN.md`, `prd-review-vN.md`, the OS review (`<name>-review.md`) for that same PRD version,
`run-state.md`.
**Output:** `prd-v(N+1).md` (format: `formats/prd.md`), `plain-summary-v(N+1).md` (format:
`formats/plain-summary.md`), `run-state.md`.
**Next (on the PRD):** `spec-writer`, or `reviewer:prd + os-review` if the owner changed requirements, scope or
behaviour (section 3), or `parked`. **The plain summary ends `Next: none`.**

## 1. Check both reviews

Revora starts `prd-reviewed` only when both reviews exist for the same PRD version. Check it anyway. A review has
the version of the PRD it reviews (contracts §12.4): the PRD review header `version` must equal the version of
`prd-vN.md` in the packet, and so must the PRD version the OS review names (if it names none, take the packet as
matching). If one is missing or a version differs, write `Next: blocked: <which review> for PRD v<N> missing`
and change nothing.

## 2. Carry the reviews forward

Every blocker still open in either review becomes an open item `OI` for Gate 2, naming who must answer (from the
review's `Who answers`: owner, engineering manager, or the OS owner for OS verdicts other than
`PASS WITH CONDITIONS`). Never close one yourself.

Copy every override (`OV1`...) from the run state into the PRD's `## Open items and overrides`.

## 3. Walk the owner through every guess and gap

Make the worklist: every `open` row in `## Guesses to confirm`, every `open` row in `## Not asked`, every
`[CLARIFY: ...]`.

Go through it with the owner in plain words, a few items at a time, and keep going until none remain:

| Item | The owner... | You do |
| --- | --- | --- |
| Guess | confirms it | Remove the marker. Set the row's Status `confirmed` |
| Guess | corrects it | Write the owner's version, remove the marker, set the row's Status `corrected`. See "Owner changes" below |
| Guess | cannot confirm it now | Take the guessed text out of the requirement, put `[CLARIFY: <question>] (OI<n>)` in its place, and add open item `OI<n>` for Gate 2. Set the row's Status `moved to clarify` and add "see OI<n>" to its Guess cell |
| Not asked | answers | Replace `[TBD — not asked]` with the answer; set the row's Status `answered` |
| Not asked | cannot answer now | Replace it with `[CLARIFY: <question>] (OI<n>)`, add open item `OI<n>` for Gate 2, set the row's Status `moved to clarify` and add "see OI<n>" to its Question cell |
| Clarify | answers | Replace `[CLARIFY: ...]` with the answer and close the matching open item. If a `moved to clarify` row names that OI, set it to `confirmed`, `corrected` or `answered` |
| Clarify | cannot answer now | Keep it; it must have an open item |

Row Status values allowed by the format check: Guesses `open`, `confirmed`, `corrected`, `moved to clarify`; Not asked `open`,
`answered`, `moved to clarify`.

The format check fails a `moved to clarify` row whose OI is not in `### Open items`, or whose OI ID is on no
`[CLARIFY: ...]` line of the text (contracts §12.3).

A technical item is never the owner's: make it a `[CLARIFY: ...]` with an open item for the engineering manager.

**Owner changes.** If the owner changes a requirement, scope or behaviour (a correction that is more than
confirming or rewording), the reviews have not seen it. Apply it (the owner decides), log it in the decisions log
as "changed at walk-through" with the reason, set PRD Status `Draft`, and end the PRD with
`Next: reviewer:prd + os-review`. Write the plain summary as well, for the current text. This counts as a PRD loop: add one to prd-loops. If prd-loops is already 2/2, do not send it back: apply the change, add an open item for Gate 2 saying the reviews have not seen it, and go on to `Next: spec-writer` with
`**Status:** Ready for gate` once the Gate 2 entry rule holds (contracts §12.1).

If the owner does not reply, follow the parking rule in AGENTS.md.

## 4. Check the Gate 2 entry rule

The PRD may go to the Spec Writer and Gate 2 only when:
- no `⚠️ *AI GENERATED — review*` marker is left,
- no `[TBD — not asked]` is left,
- every `[CLARIFY: ...]` has an open item,
- every blocker is fixed or listed as an open item.

When it holds and no owner change sends it back to the reviews, set `**Status:** Ready for gate`. If it does not
hold, keep walking; do not hand off.

## 5. Write the final PRD

New version N+1, header per contracts §4 (`agent: guide 1.3`), then `# PRD: <idea title>` and `**Status:**`.
No row in `## Guesses to confirm` or `## Not asked` may stay `open`. Every section of `formats/prd.md` in order,
including `## Who it affects`. End with `Next: spec-writer` (or `Next: reviewer:prd + os-review` after an owner
change).

## 6. Write the plain summary

One page, business words, for the gate and the owner. Fill every section of `formats/plain-summary.md` in order.

- It opens with **"For the gate: decisions and who else this affects"**: every decision that reaches beyond the
  owner's area, every open item, every override, and every person, partner and team in the PRD's
  `## Who it affects`, including the blast radius.
- Then what changes for whom, the measure and guardrail, what is in and out, open items.
- No IDs (no R1, US1, EQ1, D1, OI1, M1, G1), no markers, no technical detail.
- **It says nothing the PRD does not.** Every sentence must trace to the PRD.
- Header `doc: plain-summary`, the same version number as the PRD it summarises; title
  `# Plain summary: <idea title>`; at most 600 words below the title. **End with `Next: none`.**

## 7. Update the run state

`Stage:` `Write specs` (or `PRD review` after an owner change), `Latest versions:` with the new PRD version
(`none` for a version that does not exist yet), `prd-loops` plus one after an owner change that goes back to the
reviews, `handoff-loops` back to 0 (new PRD version, contracts §12.7), every new open item, every override.

## 8. Self-check

- [ ] Both reviews were for the same PRD version.
- [ ] Every guess, not-asked item and clarify point is answered, or is a `[CLARIFY]` with an open item; every
      `moved to clarify` row names an OI that is on its `[CLARIFY]` line.
- [ ] An owner change added one to prd-loops, or, at 2/2, became an open item for Gate 2 with `Next: spec-writer`.
- [ ] No guess was dropped by removing its marker without the owner's answer.
- [ ] Every open blocker from both reviews is an open item naming who must answer.
- [ ] Gate 2 entry rule holds and Status is `Ready for gate`, or an owner change set `Draft` and routes to
      both reviews.
- [ ] Plain summary is one page, opens with the gate section, has no IDs or markers, says nothing the PRD does
      not, and ends `Next: none`.

Then run the finish line in AGENTS.md:
- `python3 skills/walkthrough/check_output.py prd prd-v<N+1>.md --final` (without `--final` after an owner change)
- `python3 skills/walkthrough/check_output.py plain-summary plain-summary-v<N+1>.md --prd prd-v<N+1>.md`
