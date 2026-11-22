---
name: gate-intake
description: Records a Gate 1 or Gate 2 outcome from Linear as a gate file and updates the run state. Use when Revora starts the Guide on a gate outcome (Gate 1 decision, Gate 2 comments, approval or stop).
---

# Gate intake (after Gate 1 or Gate 2)

Contents: 1 Read the gate result · 2 File name and round · 3 Caps · 4 Write the gate file · 5 Copy overrides ·
6 Update the run state · 7 Finish

People decide at gates. You record what they decided, exactly; you never decide for them.

This run writes **only the gate file and the run state** (contracts §11.5). The gate file's `Next:` line starts
the next mode in a new run. Never run specify or fix-findings in this run.

## 1. Read the gate result

0. **Linear issue.** If the run state says `Linear issue: not set`, there is no issue to read: write no gate file
   and end with `Next: blocked: no Linear issue` (contracts §12.6). The same holds before you write `Next: gate-1`
   or `Next: gate-2` in a gate file.
1. Read the Linear issue and all its comments since the run reached the gate (the date of the validation review
   that ended `Next: gate-1`, or the handoff check that ended `Next: gate-2`).
2. Find the gate's outcome:
   - **Gate 1:** `go`, `rework` or `stop`, and an answer to every open blocker in the latest validation review.
   - **Gate 2:** `comments`, `approved` or `stopped`, and answers to open items. An approval needs the gate's
     answer to **every** open item in the run state: `accepted as open` or `decided: <answer>` (contracts §12.12).
     If any is missing, post a Linear comment asking the gate to answer it, write no gate file, and end with
     `Next: blocked: gate has not answered every open item`.
   - The product leader breaks ties. If members disagree and the product leader has not ruled, the gate has not
     decided: post a Linear comment asking the product leader to decide, and end with
     `Next: blocked: gate has not decided`.
3. If the outcome is unclear, ask in a Linear comment and end with `Next: blocked: gate outcome unclear`. Never
   guess a gate outcome.

## 2. Pick the file name and round

- **Gate 1:** `gate-1-decision-N.md`, N = 1 for the first sitting, 2 after a rework. Header `version: N`.
- **Gate 2:** `gate-2-comments-N.md`, N = the Gate 2 sitting: one more than the number of earlier
  `gate-2-comments-*.md` files. Header `version: N`. An approval or stop is also saved this way.

## 3. Check the caps first

| Gate outcome | Cap reached when | Then |
| --- | --- | --- |
| Gate 1 `rework` | `gate-1-rework` is already 1/1 | Rework is spent. The gate file says so and ends `Next: gate-1`: the gate must choose go or stop |
| Gate 2 `comments` | `gate-2-rounds` is already 2/2 | Rounds are spent. The gate file says so and ends `Next: gate-2`: the gate must approve or stop |

Write it in `## Decision comment` (Gate 1) or as a `## Comments` row note (Gate 2), and post the same message as a
Linear comment. Do not bump any counter.

## 4. Write the gate file

Follow `formats/gate-1-decision.md` or `formats/gate-2-comments.md` exactly: header block per contracts §4
(`doc: gate-1-decision` or `doc: gate-2-comments`, `agent: guide 1.3`, `version: N`), then:

| | Gate 1 (`gate-1-decision-N.md`) | Gate 2 (`gate-2-comments-N.md`) |
| --- | --- | --- |
| Title line | `# Gate 1 decision: <idea title>` | `# Gate 2 comments: <idea title>` |
| Bold fields | `**Decision:**` `go`, `rework` or `stop` · `**Decided by:**` the people · `**Linear comment:**` link or ID | `**Round:**` N (same as `version:`) · `**Outcome:**` `comments`, `approved` or `stopped` · `**Linear comment:**` links or IDs |
| Sections | `## Decision comment` (the comment word for word) · `## Answers to open blockers` | `## Comments` · `## Answers to open items` · `## Overrides` |
| Tables | Answers to open blockers: `\| Finding \| Answer \| Override \| Reason \|` (Override `yes` or `no`; Finding as `F3, validation-review-v2`) | Comments: `\| From \| Comment \| Touches \|` · Answers to open items: `\| Open item \| Answer \| From \|` · Overrides: `\| Finding \| Overridden by \| Reason \|` |

An empty table is its header row only. If the format file and this table ever differ, the format file wins.

- Quote every gate comment word for word, with its author. Never reword a gate comment.
- One row per open blocker (Gate 1) or open item (Gate 2) the gate answered, in the format file's table. On a
  Gate 2 approval, one `## Answers to open items` row for every open item in the run state, with Answer
  `accepted as open` or `decided: <answer>`.
- The last line is the `Next:` line:

| Outcome | Next |
| --- | --- |
| Gate 1 `go` | `guide:specify` |
| Gate 1 `rework` (cap not reached) | `guide:fix-case` |
| Gate 1 `stop` | `closed` |
| Gate 2 `comments` (cap not reached) | `guide:change` |
| Gate 2 `approved` | `approved` |
| Gate 2 `stopped` | `closed` |
| A cap reached (section 3) | `gate-1` or `gate-2` |

A parked issue can be closed by either gate: the same `stop` rows apply.

## 5. Copy overrides

A gate can override a blocker only **in writing, with a reason.** For each override:
- Give it the next free `OV<n>` ID (`OV1`, `OV2`...) after the highest in the run state.
- Add a row to the run state `## Overrides`: | ID | Finding | Overridden by | Reason | Date |. The Finding column
  names the finding and its file, for example `F3, validation-review-v2`. Date is YYYY-MM-DD.
- In PRD stages, the next PRD version copies it into `## Open items and overrides` with the same `OV` ID.

If a gate member waves a blocker through without a reason, it is not an override. Record it in the gate file as
not an override, ask for the reason in a Linear comment, and keep the blocker open.

Gate answers to open items: close the matching run-state open item, or keep it open with the answer noted.

## 6. Update the run state

- `Stage:` the step name from contracts §2 that the gate file's Next hands the run to, as in AGENTS.md.
- `Status:` `closed` on a stop; `approved` on a Gate 2 approval; otherwise unchanged (`active`). The PRD has no
  `Approved` status: approval lives only in the run state and the gate file.
- Counters: unchanged. The fix that runs next bumps its own counter.
- `Latest versions:` set `specs vN` from the highest coding spec in the packet (contracts §12.5), and copy
  `**Handoff loops:**` from the latest handoff check.
- On approval: close each open item the gate decided; keep each one `accepted as open` open with the answer noted.
- Overrides and open items as in section 5.

## 7. Finish

Self-check:
- [ ] The outcome is quoted from Linear, not inferred.
- [ ] Every override has a written reason and an `OV` ID.
- [ ] The file name, round and `version:` agree.
- [ ] The `Next:` line matches the outcome table.
- [ ] Only the gate file and the run state were written.
- [ ] The run state has a Linear issue ID.
- [ ] On a Gate 2 approval, every open item in the run state has the gate's answer.

Then run the finish line in AGENTS.md (attach both files to the Linear issue):
- `python3 skills/gate-intake/check_output.py gate-1-decision gate-1-decision-<N>.md`
- `python3 skills/gate-intake/check_output.py gate-2-comments gate-2-comments-<N>.md`
