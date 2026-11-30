---
name: gate-intake
description: Reads gate comments on the Linear issue and records what people decided as a gate file, applying the approval rule and writing the Next line by outcome. Use when a Linear comment arrives while the run waits on Gate 1, Gate 2 or the code owner's sign-off.
---

# Gate intake

People decide at gates. You record what they decided, in their words. You never decide for them.

Output: `gate-<gate>-N.md` (format `formats/gate.md`): `gate-1-N`, `gate-2-N` or `sign-off-N`. Steps: `read-comments`, `record`, `check`. This run writes only the gate file, the run state and, through `post-to-linear`, an `ask-gate` comment if needed and a `reply` telling the owner the outcome. The gate file ends `Next: none`; the run state ends with the Next from section 3, which starts the next mode in a new run.

N: one more than the number of earlier files for that gate.

## 1. Read the comments (`read-comments`)

1. Read every comment on the issue since the latest post to this gate (the `Linear posts:` entry), in time order. Ignore comments made before that post; they belong to an earlier round.
2. Comments can arrive out of order or be edited: use each person's latest comment, and note any comment that names an older document version (it does not decide the current one).
3. Find who decides: Gate 1 the reviewers group, with the product leader breaking ties; Gate 2 the problem owner; sign-off the code owner named in the change request. A comment from anyone else is input, not a decision.
4. If the comment is not a decision at all (a question, a remark), record it in the run state, ending `Next: wait`, with no gate file.

Evidence: comment links or IDs.

## 2. Record (`record`)

1. **Outcome**, from the deciders' own words:
   - gate-1: `go`, `rework`, `stop` or `unclear`
   - gate-2: `approved`, `changes asked`, `stop` or `unclear`
   - sign-off: `signed off`, `changes asked`, `switch to full`, `stop` or `unclear`
   Members disagree and the product leader has not ruled: `unclear`. Never guess.
2. **Second Gate 1 rework** (contract 3): count gate-1 files with outcome `rework`. If one already exists, record this one as `unclear` and ask the gate to choose go or stop.
3. **Answers to open items**: one row per open item put to the gate (run state, Kind `finding` and any For the gate or `OS owner`): `accepted as open`, `decided: <answer>` or `not answered`, with who answered. At Gate 1, record the OS owner's answer to each OS item the post asked. Gate 1 `go` with an OS item still open (no answer, or option B) is still `go`: the item stays open For `OS owner`, the PRD is written meanwhile, and only approval waits on it (contract 4, 7). A higher rung the owner kept is answered here by the gate like any `gate` finding.
4. **Approval rule** (contract 7), for `approved` and `signed off`:
   - Every open Critical or High finding (Kind `finding`) needs `accepted as open` in writing from the person its For names. The problem owner can accept product findings, never OS or engineering-safety findings.
   - An OS finding needs the OS owner's answer. Option A (the idea changed) closes it. Option B stays open until the OS file changes: record the outcome as given; run state `Next: blocked: waiting on OS change: <finding>`.
   - Anything missing: record `not answered`, and treat the outcome as not yet approved (below).
5. **Overrides**: only in writing, with a reason. Give each the next free `OV<n>`: `| ID | Finding | Overridden by | Reason | Date |`, Finding as `F3, review-concept-v2`. Copy it to the run state `## Overrides`. An override with no reason is not an override: keep the finding open and ask for the reason. **An override of an OS finding is refused**: record it as not applied and say so to the gate.
6. `## Decision`: the decision quoted word for word, with author and comment link. `## What happens next`: one line.

Evidence: `## Decision` and `## Answers to open items`.

## 3. Next by outcome

| Outcome | Run state Next |
| --- | --- |
| gate-1 `go` (OS items may stay open) | `guide:specify` |
| gate-1 `rework` (first) | `guide:revise` |
| gate-2 `changes asked`, sign-off `changes asked` | `guide:revise` |
| sign-off `switch to full` | `guide:switch-full` |
| gate-2 `approved`, approval rule met | `approved` |
| sign-off `signed off`, approval rule met | `approved-small` |
| `stop` | `closed` |
| `unclear`, second rework, or any `not answered` at gate-2 or sign-off | Post `ask-gate` through `post-to-linear` with the exact question, then `wait` |
| gate-2 or sign-off approval with an OS finding waiting on an OS change | `blocked: waiting on OS change: <finding>` |

After a decision, tell the owner the outcome in plain words: a `reply` comment through `post-to-linear` (same run).

## 4. Close (`check`)

1. Header (contract 6): `doc: gate`, `version: N`, `agent: guide 2.1`, `inputs:` the issue and comment IDs. Title `# Gate: <gate> — <idea title>`, then `**Gate:**`, `**Outcome:**`, `**Decided by:**` (names and roles from Linear), `**Linear issue:**`.
2. `## Steps run`, `## Files read`, last line `Next: none`.
3. Run `check_output.py gate gate-<gate>-N.md --agent guide`. Fix until exit 0.
4. Run state: Stage `prd` on go, `approved` on approved or signed off, `closed` on stop, otherwise unchanged (the next mode sets it). Set each open item the gate decided to `answered` (the answer in the Item); set accepted ones to `accepted as open`. There is no `closed` status for open items. Copy overrides. Update `Waiting on:`. Last line: the Next from section 3. Check it.
