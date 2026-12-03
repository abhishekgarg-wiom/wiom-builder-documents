---
name: prd-post-to-linear
description: The only way the Guide writes to Linear. Makes one of the posts or comments the contract allows, creates the issue at the first post, and never posts the same thing twice. Use when a Guide step needs a Gate 1 post, a Gate 2 post, a small-path post, or a Linear comment to the owner or a gate.
---

# Post to Linear

The posts allowed are in `contract#linear`. No other skill, step or tool call writes to Linear. Reading issues and comments is allowed anywhere; creating, posting, commenting, editing or attaching happens only here.

## The allowed posts

Refuse anything not in this table. A refusal is not a reason to post something else: end `Next: blocked: post not allowed: <what was asked>`.

| Kind | When | Content | Issue |
| --- | --- | --- | --- |
| `gate-1` | Full path, no issue yet, concept done with its fix loops or verdict `stop`, Gate 1 post rule met | Concept; concept review; every OS review of that version; the verdict (with the owner's view if `stop`); open items and blocking findings carried to the gate; the OS owner question for any core `CANNOT DETERMINE` or kept conflict | Creates it |
| `gate-2` | PRD passed, or 3 rounds done; Gate 2 entry rule met | PRD; design brief (same N as the PRD posted); latest code facts; every validation round since Gate 1; the OS reviews; open findings; the `## Carry into solutioning` items; the scope cuts from the decisions log; open defaults; `money:` and `rung:` lines that need a yes; if a last cheap-fix version was written, the last validated version and each fix marked `applied, not reviewed` (`contract#loops-and-caps`) | Existing |
| `small-path` | Change request blocking 0, verdict `small-ok`, passes `--final` | Change request; code facts; validation; OS reviews; @-mention of the code owner; if a last cheap-fix version was written, the last validated version and each fix marked `applied, not reviewed` | Creates it |
| `owner-questions` | After the issue exists: owner-list questions and default lists | Within one round's budget (`standards/owner-decisions.md#asking`), plain words, options and what each means; defaults as one list, "I chose these; reply only to change one." | Comment |
| `re-submission` | A new concept after Gate 1 rework, added scope or a switch to full on an existing issue; a revised change request; a PRD after Gate 2 changes asked | The new version and its reviews; what changed, by finding or ask | Comment |
| `ask-gate` | Gate intake found `unclear`, a missing answer or a tie | The exact question, naming the open items or people | Comment |
| `reply` | A short answer to an owner comment, or a gate outcome in plain words | One to three sentences; no files | Comment |

Owner questions before the issue exists go in chat, never to Linear.

## Never twice

1. Read the run state's `Linear posts:` line (entry shape in `contract#run-state`).
2. An entry with the same kind and the same document version exists: do not post. `owner-questions`, `ask-gate` and `reply` count as the same when the same open item IDs were asked and nothing new came since.
3. If `Linear issue:` is set, read the issue's comments for this post too (a run may have failed after posting). If found, record it and do not post again.
4. `gate-1`, `gate-2` and `small-path` happen once per issue. A later round is a `re-submission`.
5. Each file named for this kind exists, matches the version and passed its check (`--final` for the Gate 2 PRD and the small-path change request). A Gate 2 PRD or small-path change request may be the one last cheap-fix version `prd-resolve-findings` allows (`## Last cheap fixes`); then the post also names the last validated version and lists each fix as `applied, not reviewed`. If not: `Next: blocked: <file> not ready for <kind>`.

## Creating the issue

1. Only for `gate-1` or `small-path`, and only when `Linear issue: none`. First search Linear for an issue with the same idea title from this workflow; if one exists, use it and record it.
2. Team: the team the owner named in chat (an `answered` open item, Item `Linear team: <team>`). None yet: ask the owner in chat "Which Linear team should this go to?", list the teams Linear shows, and end `Next: wait`; post when the answer comes. This is a set-up question: it does not count toward `Owner questions asked`. Ask it together with the last chat questions before the post when there are any.
3. Status: `PRD` (see `## Status`).
4. Title: the idea title. Description: a few plain lines (the problem, the chosen option, what the gate must decide), then a collapsible `Agent notes` section listing the attached files.
5. Write the issue ID into `Linear issue:` at once.

## Status

The Guide sets the issue status only here, and only to these two values (exact Linear names):

| Status | When |
| --- | --- |
| `PRD` | Set when the issue is created (`gate-1` or `small-path`) and kept while the concept, PRD or change request is in review or at a gate |
| `Todo` | Set once, with the outcome `reply`, when gate intake records Gate 2 `approved` (PRD and design brief ready to hand off) or sign-off `signed off` (`approved-small`, change request ready for the coding agent) |

If the team has no status with that name, keep the current status, say so in the `reply`, and go on: a missing status never blocks the handoff. Never move the status anywhere else, for example back after `stop`; the gate does that.

## Writing the post

- Plain words (`shared/writing-rules.md`). Lead with what the reader must do.
- Attach exactly the files the table names, nothing more.
- Gate posts list each open item put to the gate (ID, item, For) and each open Critical or High finding, and ask for an answer to each from the person its For names: `accepted as open` or a decision.
- **OS owner at Gate 1:** name the OS owner by name from `shared/os-owners.md`, never a role, and ask the OS question (`standards/owner-decisions.md#os-owners`).
- **Code owner on the small path:** @-mention the change request's `**Code owner:**`; if it says `to be named by the reviewers group`, ask the group to name one.
- **Gate 2:** owner items left open appear only as `money:` or `rung:` lines that need a yes; list every open default; list the stop rule and its cuts if it fired.
- **Small path:** list every open default in the change request; the code owner's sign-off confirms them.

## After posting

1. Add the entry to `Linear posts:`; for a comment, `<doc>-vN` is the latest version of the document it concerns. Set `Waiting on:` (`gate - <gate>` or `owner - <skill>: <OI IDs>`) and Stage (`gate-1`, `gate-2` or `sign-off` for the three posts; unchanged for comments).
2. Write and check the run state; it ends `Next: wait` unless the calling skill sets another Next in the same run (for example `guide:specify` after a Gate 1 `go` reply, or `review:prd` after a default list). Tell the owner (in chat before Gate 1) what was posted where.

Linear cannot be reached: post nothing, change nothing else in the run state, end `Next: blocked: Linear unavailable`.
