---
name: prd-gate-intake
description: Reads gate comments on the Linear issue and records what people decided as a gate file, applying the approval rule and setting the Next line by outcome. Use when a Linear comment arrives while the run waits on Gate 1, Gate 2 or the code owner's sign-off.
---

# Gate intake

People decide at gates. You record what they decided, in their words. You never decide for them.

Output: `gate-<1|2|sign-off>-N.md` (format `formats/gate.md`), last line `Next: none`. Steps: `read-comments`, `record`, `check`. This run writes only the gate file, the run state and, through `prd-post-to-linear`, an `ask-gate` comment if needed and a `reply` telling the owner the outcome. N is one more than the earlier files for that gate.

## Read the comments (`read-comments`)

1. Read every comment since the latest post to this gate (the run state's `Linear posts:`: a concept post is Gate 1, a PRD post Gate 2, a change-request post sign-off), in time order. Earlier comments belong to an earlier round.
2. Use each person's latest comment. A comment that names an older document version does not decide the current one.
3. Who decides: Gate 1 the reviewers group, the product leader breaking ties; Gate 2 the problem owner; sign-off the code owner named in the change request. Anyone else's comment is input, not a decision. If you cannot tell whether a commenter is a decider, do not guess: record the outcome `unclear` and `ask-gate` naming them.
4. A comment that is not a decision (a question, a remark): record it in the run state, answer with a `reply` if it asks something, and end `Next: wait` with no gate file.

Evidence: comment links or IDs.

## Record (`record`)

1. **Outcome**, from the deciders' own words:
   - gate-1: `go`, `rework`, `stop` or `unclear`
   - gate-2: `approved`, `changes asked`, `stop` or `unclear`
   - sign-off: `signed off`, `changes asked`, `switch to full`, `stop` or `unclear`
   Gate 1: members disagree and the product leader has not ruled: `unclear`. Gate 2: only the problem owner decides; a comment from anyone else is recorded, not an outcome. Never guess.
2. **Second Gate 1 rework:** count from every gate file in the packet; if a gate-1 file with outcome `rework` already exists, record this one as `unclear` and ask the gate to choose go or stop (`contract#loops-and-caps`).
3. **Answers to open items:** one row per open item put to this gate (Kind `finding`, and any For this gate or `OS owner`): `accepted as open`, `decided: <answer>` or `not answered`, with who answered. Gate 1 `go` with an OS item still open is still `go`. Only the OS owner named in `shared/os-owners.md` answers an OS item; an answer from anyone else is recorded and the item stays `not answered`. If the OS owner answered B, the part stays, the amendment becomes a dependency, and its open item stays `open` with an Item starting `B agreed <date>:` (`standards/prd-standard.md#pending-os-changes`); if the OS owner gave no answer, the part leaves the first slice: log it in the decisions log and `**Later:**`, and `prd-specify` writes the PRD without it (`standards/prd-standard.md#pending-os-changes`).
4. **Approval rule**, for `approved` and `signed off`: apply `contract#ids-and-open-items` in full (the approval rule, and on the small path the small-path sign-off rule, which needs the OS owner's written sign-off on any `os-parameter` finding). Anything missing: `not answered`, and the outcome is not yet approved.
5. **Overrides:** only in writing with a reason, each the next free `OV<n>`: `| ID | Finding | Overridden by | Reason | Date |`. Copy to the run state. No reason: not an override; keep the finding open and ask for one. An override of an OS finding is refused: record it as not applied and say so to the gate.
6. `## Decision`: quoted word for word, with author and link. `## What happens next`: one line.

Evidence: `## Decision` and `## Answers to open items`.

## Next by outcome

| Outcome | Run state Next |
| --- | --- |
| gate-1 `go` (parts with no OS-owner answer leave the slice) | `guide:specify` |
| gate-1 `rework` (first) | `guide:revise` |
| gate-2 or sign-off `changes asked` | `guide:revise` |
| sign-off `switch to full` | `guide:switch-full` |
| gate-2 `approved`, approval rule met | `approved` |
| sign-off `signed off`, approval rule met | `approved-small` |
| `stop` | `closed` |
| `unclear`, a second rework, or any `not answered` at gate-2 or sign-off | `ask-gate` through `prd-post-to-linear` with the exact question, then `wait` |
| approval with an OS finding waiting on an OS change | `blocked: waiting on OS change: <finding>`; a later Linear comment saying the OS file changed starts `guide:input`, and this skill checks the approval rule again (`contract#next-values`) |

After a decision, tell the owner the outcome in plain words: a `reply` through `prd-post-to-linear`, same run. On `approved` or `approved-small`, the same `reply` moves the issue status to `Todo` (`prd-post-to-linear#status`).

## Close (`check`)

1. Header per `contract#every-output`: `doc: gate`, `agent: guide <version from the AGENTS.md header>`, `inputs:` the issue and comment IDs. `# Gate: <gate> - <idea title>`, then `**Gate:**`, `**Decided on:**` (the `<doc>-vN.md` the post put to the gate), `**Outcome:**`, `**Decided by:**`, `**Linear issue:**`.
2. `## Steps run`, `## Files read`, last line `Next: none`.
3. Run `check_output.py gate <file> --agent guide`. Fix until exit 0, at most two fixes (`contract#formats-and-check`).
4. Run state: Stage `prd` on go, `approved` on approved or signed off, `closed` on stop, else unchanged. Open items the gate decided: `answered` (the answer in the Item) or `accepted as open`. Copy overrides. Update `Waiting on:`. Last line: the Next from `## Next by outcome`.
